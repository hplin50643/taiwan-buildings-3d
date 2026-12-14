"""Validate five named preview pairs in model and gallery, and school/campus card roles."""
from pathlib import Path
import json, re, sys
sys.dont_write_bytecode=True
from check_preview_rebuild import VIEWS,verify_current,require,sha

R=Path(__file__).resolve().parent
G=R/'previews/display-webp'
LINKED=re.compile(r"\[!\[([^\]\n]+)\]\(([^)\n]+)\)\]\(([^)\n]+)\)<br>")
def validate_tables(root=R):
    g=root/'previews/display-webp'
    full=verify_current(root)
    short=json.loads((g/'preview-proof.json').read_text())['views']
    require(set(short)==set(VIEWS),'Incomplete source thumbnail proof')
    rows=[]
    for name,path in [('model',root/'README.md'),('gallery',g/'README.md')]:
        src=path.read_text()
        if name=='model':src=src.split('## 模型預覽',1)[1].split('## 建物與時間範圍',1)[0]
        table=[l for l in src.splitlines() if l.startswith('|')]
        require(len(table)==4 and all(l.count('|')==4 for l in table),f'{name}: expected one three-column model table')
        for row,names in zip(table[2:],(VIEWS[:3],VIEWS[3:])):
            raw=row.strip()[1:-1].split('|')
            require(len(raw)==3,f'{name}: wrong number of columns')
            for i,cell in enumerate(raw):
                s=cell.strip()
                if i>=len(names):
                    require(not s,f'{name}: unexpected item in unused table cell')
                    continue
                view=names[i];m=LINKED.match(s)
                require(m and len(LINKED.findall(s))==1,f'{name}: no unique thumbnail + full link at {view}')
                alt,img,target=m.groups();thumb=g/f'{view}-640.webp'
                formal=full['views'][view]; original=root/formal['webp']
                expect_source=(f'previews/display-webp/{view}-640.webp' if name=='model' else f'{view}-640.webp')
                expect_target=(f'previews/{view}.webp?raw=true' if name=='model' else f'../{view}.webp?raw=true')
                require(img==expect_source and target==expect_target,f'{name}: swapped or wrong link at {view}')
                require(sha(thumb)==short[view]['webp_sha256'] and short[view]['source_sha256']==formal['archive_png_sha256'],f'{name}: original thumbnail proof differs at {view}')
                rows.append({'page':name,'view':view,'alt':alt,'webp':img,'original':target,'webp_sha256':sha(thumb),'original_sha256':sha(original)})
    for p in (root.parents[1],root.parents[2]):
        rel=root.relative_to(p).as_posix()
        front=rel+'/previews/display-webp/front-640.webp'
        gallery=rel+'/previews/display-webp/README.md'
        main=rel+'/README.md'
        link=re.compile(r'\[!\[[^\]]+\]\('+re.escape(front)+r'\)\]\('+re.escape(gallery)+r'\)<br>\*\*\[圖書資訊綜合大樓\]\('+re.escape(main)+r'\)\*\*')
        require(len(link.findall((p/'README.md').read_text()))==1 and (p/gallery).is_file() and (p/main).is_file(),str(p))
        rows.append({'readme':str((p/'README.md').relative_to(root.parents[2])),'cover':front,'cover_destination':gallery,'details':main})
    require(sum('view' in x for x in rows)==10,'Ten same-angle expansion roles required')
    return {'passed':True,'checks':{'both_image_first_three_column_tables':True,'five_locked_views_in_each':True,'school_and_campus_card_destinations_preserved':True},'rows':rows}
if __name__=='__main__':
    (R/'readme-view-check.json').write_text(json.dumps(validate_tables(),ensure_ascii=False,indent=2)+'\n')
    print('PASS ten verified same-angle full-size WebP links and two parent cover roles')
