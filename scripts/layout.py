"""Read measured page, zone and object geometry. Requires Python 3.9+, no third-party packages."""
import argparse
import json
from pathlib import Path


def main():
    base = Path(__file__).resolve().parent.parent / 'references'
    spec = json.loads((base / 'geometry.json').read_text(encoding='utf-8'))
    pages = spec['pages']
    cli = argparse.ArgumentParser(description='查阅实测版心、阅读顺序和可复用对象。坐标为左上角 x、y、宽、高。')
    cli.add_argument('page', nargs='?', choices=pages)
    cli.add_argument('--ids', nargs='+', type=int, help='只取指定的页内对象 ID')
    cli.add_argument('--kind', choices=['text', 'image', 'shape', 'connector'])
    cli.add_argument('--find', help='在对象名称中检索')
    cli.add_argument('--all', action='store_true', help='返回全部对象')
    cli.add_argument('--json', action='store_true', help='仅输出机器可读 JSON')
    args = cli.parse_args()
    if not args.page:
        data = {k: v['title'] for k, v in pages.items()}
        print(json.dumps(data, ensure_ascii=False) if args.json else '\n'.join(k+'  '+v for k,v in data.items()))
        return
    item = pages[args.page].copy()
    items = item.pop('objects')
    item.update(canvas=[spec['width'],spec['height']], unit=spec['unit'], preview=args.page+'.png')
    if args.all or args.ids or args.kind or args.find:
        selected = [o for o in items if (not args.ids or o['id'] in args.ids)
                    and (not args.kind or args.kind == o['kind'])
                    and (not args.find or args.find.casefold() in o['name'].casefold())]
        missing = set(args.ids or []) - {o['id'] for o in selected}
        if missing or not selected:
            cli.error('未匹配对象 '+str(sorted(missing))+'，请核对页型、编号或筛选条件。')
        item['objects'] = selected
    if args.json:
        print(json.dumps(item, ensure_ascii=False))
    else:
        print(item['title'], '·', item['logic'])
        print('参看',base/item['preview'])
        for name, path in item['refs']:
            print(name, base/path)
        for title,x,y,w,h,why in item['zones']:
            print(f'{title}  ({x},{y},{w},{h})  {why}')
        for o in item.get('objects',[]):
            print(json.dumps(o, ensure_ascii=False))


if __name__ == '__main__':
    main()