"""Inspect an editable PPTX without changing it. Requires only Python 3.9+."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import posixpath
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
RID = "{%s}id" % NS["r"]
EMBED = "{%s}embed" % NS["r"]


def rels(archive, owner):
    folder, filename = posixpath.split(owner)
    path = posixpath.join(folder, "_rels", filename + ".rels")
    if path not in archive.namelist():
        return {}
    out = {}
    for rel in ET.fromstring(archive.read(path)):
        if rel.get("TargetMode") != "External":
            out[rel.get("Id")] = posixpath.normpath(
                posixpath.join(folder, rel.get("Target"))).lstrip("/")
    return out


def check(archive):
    main = "ppt/presentation.xml"
    deck = ET.fromstring(archive.read(main))
    targets = rels(archive, main)
    files = [targets[item.get(RID)] for item in deck.findall("p:sldIdLst/p:sldId", NS)]
    cited = defaultdict(set)
    refs, grouped = Counter(), []
    same = defaultdict(list)
    no_fields, concerns = [], []
    field_total = 0
    print("页序\t文本对象\t图片\t自动页码\t链接项\t上标组数")
    for page, filename in enumerate(files, 1):
        slide = ET.fromstring(archive.read(filename))
        local = rels(archive, filename)
        text, pictures = [], []
        fields = sum(f.get("type", "").lower() == "slidenum"
                     for f in slide.findall(".//a:fld", NS))
        field_total += fields
        if fields != 1:
            no_fields.append(page)
        links = len(slide.findall(".//a:hlinkClick", NS))
        mentions, current = 0, None
        for shape in slide.findall(".//p:sp", NS):
            info = shape.find("p:nvSpPr/p:cNvPr", NS)
            name = info.get("name", "") if info is not None else ""
            if any(f.get("type", "").lower() == "slidenum"
                   for f in shape.findall(".//a:fld", NS)):
                continue
            content = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if not content:
                continue
            text.append(content)
            if name.startswith("引文上标"):
                mentions += 1
                for n in re.findall(r"\d+", content):
                    cited[int(n)].add(page)
            elif re.fullmatch(r"分组\d+页码", name):
                current = set(map(int, re.findall(r"\d+", content)))
            elif re.fullmatch(r"文献\d+编号", name):
                match = re.fullmatch(r"\[(\d+)\]", content)
                if match:
                    number = int(match[1])
                    refs[number] += 1
                    if current:
                        grouped.append((page, number, current))
        for pic in slide.findall(".//p:pic", NS):
            blip = pic.find(".//a:blip", NS)
            target = local.get(blip.get(EMBED)) if blip is not None else None
            if target and target in archive.namelist():
                img = archive.getinfo(target)
                pictures.append((img.CRC, img.file_size))
            else:
                concerns.append(f"第 {page} 页有外链或未解析的图片，需确认离线可见。")
        if text or pictures:
            same[(tuple(text), tuple(pictures))].append(page)
        if not text and pictures:
            concerns.append(f"第 {page} 页只有图片或没有独立文本框。")
        print(page, len(text), len(pictures), fields, links, mentions, sep="\t")
    print(f"共 {len(files)} 页，检测到 {field_total} 个直接放在幻灯片上的自动页码。")
    if no_fields:
        concerns.append(f"第 {no_fields} 页未检测到唯一的本页自动页码，检查母版或例外页。")
    for group in same.values():
        if len(group) > 1:
            concerns.append(f"第 {group} 页的文字与嵌入图片相同，请比较版式、链接与备注。")
    if refs or cited:
        print(f"识别到 {len(cited)} 个被引编号、{len(refs)} 个文献编号。")
        if refs and cited:
            for n in sorted(set(cited) - set(refs)):
                concerns.append(f"上标 [{n}] 未找到对应文献。")
            for n in sorted(set(refs) - set(cited)):
                concerns.append(f"文献 [{n}] 未识别到正文上标。")
            for page, n, group in grouped:
                if n in cited and not group.intersection(cited[n]):
                    concerns.append(f"第 {page} 页文献 [{n}] 标注正文页 {sorted(group)}，"
                                    f"实际识别到的引用页为 {sorted(cited[n])}。")
            for n, count in sorted(refs.items()):
                if count > 1:
                    concerns.append(f"文献编号 [{n}] 有 {count} 条，检查是否为跨页重复。")
        else:
            concerns.append("只识别到上标或文献编号中的一种，未检查对应关系。")
    else:
        print("未识别到约定的引文对象名，跳过引文核对。")
    for item in concerns:
        print("复核：", item)
    return concerns


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    args = parser.parse_args()
    with ZipFile(args.pptx) as package:
        check(package)
