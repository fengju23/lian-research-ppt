"""Inspect an editable PPTX without changing it. Requires only Python 3.9+."""
import argparse
from collections import defaultdict
from pathlib import Path
import posixpath
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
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
                posixpath.join(folder, unquote(rel.get("Target")))).lstrip("/")
    return out


def check(archive):
    main = "ppt/presentation.xml"
    deck = ET.fromstring(archive.read(main))
    targets = rels(archive, main)
    files = [targets[item.get(RID)] for item in deck.findall("p:sldIdLst/p:sldId", NS)]
    same = defaultdict(list)
    no_fields, concerns = [], []
    field_total = 0
    print("页序\t文本对象\t图片\t图表\t表格\t自动页码\t链接项\t时间轴\t切换")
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
        charts = slide.findall(".//c:chart", NS)
        tables = slide.findall(".//a:tbl", NS)
        timing = slide.find(".//p:timing", NS) is not None
        transition = slide.find(".//p:transition", NS) is not None
        data = []
        if timing or transition:
            concerns.append(f"第 {page} 页有时间轴或切换设置，请检查对象动画、自动换页及媒体播放。")
        for chart in charts:
            target = local.get(chart.get(RID))
            if target and target in archive.namelist():
                data.append((target, archive.getinfo(target).CRC))
            else:
                concerns.append(f"第 {page} 页有未解析的图表，请核对数据和嵌入关系。")
        for table in tables:
            data.append(tuple(t.text or "" for t in table.findall(".//a:t", NS)))
        for shape in slide.findall(".//p:sp", NS):
            if any(f.get("type", "").lower() == "slidenum"
                   for f in shape.findall(".//a:fld", NS)):
                continue
            content = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if not content:
                continue
            text.append(content)
        for pic in slide.findall(".//p:pic", NS):
            blip = pic.find(".//a:blip", NS)
            target = local.get(blip.get(EMBED)) if blip is not None else None
            if target and target in archive.namelist():
                img = archive.getinfo(target)
                pictures.append((img.CRC, img.file_size))
            else:
                concerns.append(f"第 {page} 页有外链或未解析的图片，需确认离线可见。")
        if text or pictures:
            same[(tuple(text), tuple(pictures), tuple(data))].append(page)
        if not text and pictures and not charts and not tables:
            concerns.append(f"第 {page} 页只有图片或没有独立文本框。")
        print(page, len(text), len(pictures), len(charts), len(tables), fields, links,
              int(timing), int(transition), sep="\t")
    print(f"共 {len(files)} 页，检测到 {field_total} 个直接放在幻灯片上的自动页码。")
    if no_fields:
        concerns.append(f"第 {no_fields} 页未检测到唯一的本页自动页码，检查母版或例外页。")
    for group in same.values():
        if len(group) > 1:
            concerns.append(f"第 {group} 页的文字与嵌入图片相同，请比较版式、链接与备注。")
    for item in concerns:
        print("复核：", item)
    return concerns


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    args = parser.parse_args()
    with ZipFile(args.pptx) as package:
        check(package)
