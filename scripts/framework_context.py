"""Build source-linked mechanism context panels and simplify pillar navigation."""
from pathlib import Path
from bs4 import BeautifulSoup as B
import yaml
from html import escape

def node(html): return B(html,'html.parser').find()
def make_panel(d):
    links=''.join(f'<a href="{escape(x["url"],quote=True)}" target="_blank" rel="noopener">{escape(x["label"])}</a>' for x in d.get('references',[]))
    return node(f'<article class="framework-context-card reveal"><div class="framework-context-label">{escape(d["eyebrow"])}</div><div class="framework-context-copy"><h2>{escape(d["title"])}</h2><p class="framework-context-text">{escape(d["text"])}</p>{("<div class=\"framework-context-sources\"><span>References</span>"+links+"</div>") if links else ""}</div></article>')

def apply(root,dist):
    for key in ('tariff','connection'):
        d=yaml.safe_load((root/'content/mechanisms'/f'{key}.yml').read_text(encoding='utf-8'));p=dist/'pages'/d['file'];s=B(p.read_text(encoding='utf-8'),'html.parser');data=d['sections']
        who=data['who']; where={'eyebrow':'Applicability','title':who['where_title'],'text':who['where_text'],'references':who['where_references']}
        # Preserve overview visual cards and terminology, but avoid duplicated prose.
        ov=s.select_one('#overview'); old=ov.select_one('.section-heading'); old.replace_with(make_panel(data['overview']))
        ov['class']=['framework-context-section','framework-context-overview'];
        for id in ('idea','why','who'):
            sec=s.select_one('#'+id);sec.clear();sec['class']=['framework-context-section'];sec.append(make_panel(data[id]))
        after=s.select_one('#who');where_sec=node('<section class="framework-context-section" id="where"></section>');where_sec.append(make_panel(where));after.insert_after(where_sec)
        mapping=node('<section class="framework-context-section" id="mapping"></section>');mapping.append(make_panel(data['mapping']));where_sec.insert_after(mapping)
        fw=s.select_one('#framework');fw.select_one('.section-heading').replace_with(make_panel(data['framework']));fw['class']=list(fw.get('class',[]))+['framework-context-taxonomy']
        # Same logical menu sequence as the market framework, without prescribing a design.
        nav=s.select_one('[data-menu-subgroup="proposal"]');nav.clear()
        for id,label in [('overview','Overview'),('idea','What is being described?'),('why','Regulatory context'),('who','Roles and responsibilities'),('where','Where can it be applied?'),('mapping','Mapping existing arrangements'),('framework','Taxonomy')]:
            nav.append(node(f'<a href="#{id}">{label}</a>'))
        p.write_text(str(s),encoding='utf-8')
    # Remove navigation rows on pillar and figure pages only. Keep back-to-pillar,
    # next-pillar and expert-feedback controls, progress indicators and figure tools.
    for p in (dist/'pages').glob('*.html'):
        s=B(p.read_text(encoding='utf-8'),'html.parser')
        if not s.select_one('.pillar-tutorial-page,.figure-full-page'):continue
        for nav in s.select('nav.primary-site-menu, nav.detail-topbar'):nav.decompose()
        s.body['class']=list(s.body.get('class',[]))+['pillar-navigation-free']
        p.write_text(str(s),encoding='utf-8')
