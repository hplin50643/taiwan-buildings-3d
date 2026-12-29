#!/usr/bin/env python3
"""Check every building/landmark main README: H1, first-section gallery, local image targets.
Run from a checkout: python tools/validate_readme_galleries.py --root .
For an exact remote-tree audit, supply --tree tree.json and ordered --overlay paths.
QA, source, batch and archived nested READMEs are not building landing pages.
"""
import argparse,json,re,posixpath,urllib.parse
from html import unescape
from pathlib import Path
from readme_table_layout import TABLE_BLOCK, fenced_regions, table_rows

MODEL=re.compile(r'(?:.*/buildings/[^/]+|臺灣地標/[^/]+)/README(?:\.[^/]+)?\.md$')
HTML_CELL = re.compile(r'<t[hd]\b[^>]*>', re.I)
PERCENT_WIDTH = re.compile(r'''\swidth\s*=\s*(['"])\s*(\d+(?:\.\d+)?)%\s*\1''', re.I)


def image_urls(text):
    markdown = re.findall(r'!\[[^\]]*\]\(([^\n]+?)\)', text)
    html = re.findall(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', text, re.I)
    return markdown + [unescape(src) for src in html]


def table_errors(block):
    html = block.lstrip().lower().startswith('<table')
    if table_rows(block) is None:
        return ['invalid HTML gallery table' if html else 'invalid Markdown table separator']
    if not html:
        return []
    width_matches = [PERCENT_WIDTH.search(tag) for tag in HTML_CELL.findall(block)]
    widths = {float(match[2]) for match in width_matches if match}
    if len(widths) != 1 or not all(width_matches) or not all(0 < width <= 100 for width in widths):
        return ['HTML gallery cells must have equal percentage widths']
    return []


def inspect(path, text, known):
    errors = []
    first_heading = re.search(r'^#{1,2} [^\n]+', text, re.M)
    if not first_heading or not first_heading[0].startswith('# '):
        errors.append('missing initial H1')
    sections = list(re.finditer(r'^## ([^\n]+)', text, re.M))
    fences = tuple(fenced_regions(text))
    tables = [
        match for match in TABLE_BLOCK.finditer(text)
        if image_urls(match[0]) and not any(start <= match.start() < end for start, end in fences)
    ]
    first_gallery = None
    if not sections:
        errors.append('missing first section')
    else:
        first = sections[0]
        end = sections[1].start() if len(sections) > 1 else len(text)
        if first[1] != '模型預覽':
            errors.append('first section is not 模型預覽')
        first_gallery = next((match for match in tables if first.end() <= match.start() < end), None)
    if not first_gallery:
        errors.append('first section lacks image table')

    for match in tables:
        if match is first_gallery or match[0].lstrip().lower().startswith('<table'):
            for error in table_errors(match[0]):
                if error not in errors:
                    errors.append(error)

    urls = image_urls(text)
    if not urls:
        errors.append('no embedded image')
    for url in urls:
        url = url.strip('<>').split(' "')[0]
        if re.match(r'https?://|data:', url):
            continue
        asset = urllib.parse.unquote(url.split('#')[0].split('?')[0])
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), asset))
        if target not in known:
            errors.append('missing image: ' + url)
    return errors
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('.'));p.add_argument('--tree',type=Path);p.add_argument('--overlay',type=Path,action='append',default=[]);p.add_argument('--report',type=Path);a=p.parse_args()
 known={x['path']for x in json.loads(a.tree.read_text(encoding='utf-8'))['tree']}if a.tree else {x.relative_to(a.root).as_posix()for x in a.root.rglob('*')if x.is_file()}
 rows=[]
 for rel in sorted(x for x in known if MODEL.fullmatch(x)):
  candidates=[d/rel for d in a.overlay]+[a.root/rel];source=next((p for p in candidates if p.exists()),None)
  errors=inspect(rel,source.read_text(encoding='utf-8'),known)if source else ['README unavailable']
  rows.append({'path':rel,'errors':errors})
 report={'pages':len(rows),'model_directories':len({x['path'].rsplit('/',1)[0]for x in rows}),'failures':[x for x in rows if x['errors']]}
 if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n', encoding='utf-8')
 print(json.dumps(report,ensure_ascii=False,indent=2));return bool(report['failures'])
if __name__=='__main__':raise SystemExit(main())
