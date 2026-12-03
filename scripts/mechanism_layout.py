"""Shared ESSM-style taxonomy and pillar layout for FCA and network tariffs.
Built from editable pillar YAML. Taxonomy figures are descriptive, not normative.
"""
from pathlib import Path
from bs4 import BeautifulSoup as B
from html import escape as E
import yaml, textwrap, re, copy

def read(p): return B(p.read_text(encoding='utf-8'),'html.parser')
def write(s,p): p.write_text(str(s),encoding='utf-8')
def node(html): return B(html,'html.parser').find()
def put(el,value):
    if el is not None: el.clear(); el.append(str(value))
def clone(el): return copy.deepcopy(el)
def feature_names(d): return [r['dim'] for r in d['rows']]
def esc(x):return E(str(x),quote=True)
COMMON_PALETTE=('#0b5fa5','#eaf7ff','#bfdced','#f6fbff')
PALETTES={'fca':COMMON_PALETTE,'tariff':COMMON_PALETTE}
ICONS=['<path d="M13 18h38v28H13zM20 27h24M20 36h17"/><path d="M23 18v-6h18v6"/>','<path d="M16 12h24l10 10v30H16zM40 12v10h10M23 31h20M23 39h20"/>','<circle cx="32" cy="32" r="20"/><path d="M32 19v14l11 6M8 32h5M51 32h5"/>','<path d="M9 49h46M16 44V32h8v12M28 44V23h8v21M40 44V15h8v29"/>']
def icon(i): return '<span class="pillar-icon"><svg viewBox="0 0 64 64" aria-hidden="true">'+ICONS[i]+'</svg></span>'
def svg_for(d,scope,path):
    dark,soft,border,pale=PALETTES[scope]; title=d['title']; features=feature_names(d)
    W=780; h=max(330,76+len(features)*63); cy=h/2; rootx=24; rw=245; bx=335; bw=420
    arr=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(title)} feature map"><title>{esc(title)} — feature map</title><rect x="3" y="3" width="774" height="{h-6}" rx="25" fill="{pale}" stroke="{border}" stroke-width="2"/>']
    lines=textwrap.wrap(title,21); rh=max(100,38+len(lines)*27); ry=cy-rh/2
    arr.append(f'<rect x="{rootx}" y="{ry}" width="{rw}" height="{rh}" rx="19" fill="{dark}"/>')
    arr.append(f'<text x="{rootx+rw/2}" y="{ry+27}" text-anchor="middle" fill="#fff" font-family="Arial,sans-serif" font-size="14" font-weight="bold">PILLAR {int(d["num"])}</text>')
    for k,line in enumerate(lines):arr.append(f'<text x="{rootx+rw/2}" y="{ry+54+k*26}" text-anchor="middle" fill="#fff" font-family="Arial,sans-serif" font-size="20" font-weight="bold">{esc(line)}</text>')
    start=(h-len(features)*63)/2; ys=[start+i*63+26 for i in range(len(features))]
    arr.append(f'<path d="M{rootx+rw} {cy} H302 M302 {ys[0]} V{ys[-1]}" stroke="{dark}" stroke-width="2.5" fill="none"/>')
    for i,(f,y) in enumerate(zip(features,ys)):
        arr.append(f'<path d="M302 {y} H{bx}" stroke="{dark}" stroke-width="2.5" fill="none"/><circle cx="302" cy="{y}" r="3" fill="{dark}"/><rect x="{bx}" y="{y-25}" width="{bw}" height="50" rx="12" fill="#fff" stroke="{border}" stroke-width="1.5"/>')
        ls=textwrap.wrap(f,39); arr.append(f'<text x="{bx+15}" y="{y-(len(ls)-1)*9+5}" font-family="Arial,sans-serif" font-size="16" font-weight="600" fill="#263645">'+''.join(f'<tspan x="{bx+15}" dy="{0 if j==0 else 18}">{esc(l)}</tspan>' for j,l in enumerate(ls))+'</text>')
    arr.append('</svg>'); path.write_text(''.join(arr),encoding='utf-8')
def fig_path(d,scope):return f'../docs/source/images/{scope.upper()}_{d["num"]}_Features.svg'
def figure_filename(d):return d['file'].replace('.html','-figure.html')
def back_target(d,overview):return overview+'#'+d['anchor']+'-section'
def progress(s,scope):
    for el in s.select('.feedback-progress'):el.decompose()
    name='Flexible Connection Agreements' if scope=='fca' else 'Network Tariffs'
    s.body.insert(0,node(f'<div aria-label="Review progress" class="feedback-progress" data-progress-scope="{scope}" role="progressbar"><span class="progress-scope-label">{name} review</span><div class="progress-track"><div id="progress-fill"></div><strong id="progress-percent">0%</strong></div></div>'))
def navigation(s,scope,overview,ds,is_overview=False):
    name='Flexible Connection Agreements' if scope=='fca' else 'Network Tariffs'; other='tariff-design.html' if scope=='fca' else 'flexibility-connection-agreement.html'; other_label='Network Tariffs' if scope=='fca' else 'Flexible Connection Agreements'
    base='' if is_overview else overview
    parts=[('overview','Overview'),('idea','Purpose'),('why','Regulatory context'),('who','Roles and responsibilities'),('where','Applicability'),('framework','Four pillars')]
    links=''.join(f'<a href="{base}#{a}">{l}</a>' for a,l in parts)
    feedback=''.join(f'<a href="{esc(d["file"])}#pillar-feedback">Pillar {int(d["num"])}: {esc(d["title"])}</a>' for d in ds)
    nav=node(f'<nav aria-label="Main site navigation" class="primary-site-menu"><div class="primary-menu-shell"><a class="primary-menu-link icon-link" href="../index.html"><span aria-hidden="true">⌂</span><span>Home</span></a><div class="primary-menu-item"><button aria-expanded="false" class="primary-menu-link menu-toggle" data-menu-group="proposal" type="button">Framework</button><div class="primary-submenu wide" data-menu-subgroup="proposal">{links}</div></div><div class="primary-menu-item"><button aria-expanded="false" class="primary-menu-link menu-toggle" data-menu-group="feedback" type="button">Feedback</button><div class="primary-submenu extra-wide" data-menu-subgroup="feedback"><a href="{base}#feedback">Expert review</a>{feedback}<a href="{base}#final-feedback">General comments</a></div></div><div class="primary-menu-item"><button aria-expanded="false" class="primary-menu-link menu-toggle" data-menu-group="other-mechanisms" type="button">Other mechanisms</button><div class="primary-submenu wide" data-menu-subgroup="other-mechanisms"><a href="{other}">{other_label}</a><a href="theoretical-market-framework.html">Electricity System Services Market</a></div></div><a class="primary-menu-link" href="{base}#resources">References and tools</a></div></nav>')
    old=s.select_one('nav.primary-site-menu'); old.replace_with(nav) if old else s.body.insert(0,nav)
def toolbar(id,raw=None):return f'<div class="zoom-toolbar small"><button data-zoom-action="out" data-zoom-target="{id}" type="button" aria-label="Zoom out">−</button><button data-zoom-action="reset" data-zoom-target="{id}" type="button">Reset</button><button data-zoom-action="in" data-zoom-target="{id}" type="button" aria-label="Zoom in">+</button>'+ (f'<a href="{raw}" target="_blank" rel="noopener">Open SVG</a>' if raw else '')+'</div>'
def overview_section(d,scope,overview,next_d):
    id=d['anchor']+'-section'; image=fig_path(d,scope); imgid=id+'-img'; features=''.join(f'<li>{esc(x)}</li>' for x in feature_names(d)); desc=d.get('summary',d['philosophy']);
    if scope=='fca': desc=['Network conditions, eligible users, benefits, customer differentiation and access regime.','Duration, contracted capacity firmness, curtailment provisions and charges.','Events triggering curtailment, notification and activation mode.','Compensation, non-compliance, imbalance responsibility and value stacking.'][int(d['num'])-1]
    nextlink=f'#{next_d["anchor"]}-section' if next_d else '#final-feedback'; nextlabel='Next pillar' if next_d else 'General comments'
    return node(f'<section class="pillar-section mechanism-pillar-section" id="{id}" data-section-key="{esc(d["key"])}"><div class="pillar-text reveal"><p class="eyebrow">Pillar {int(d["num"])}</p><h2><a href="{d["file"]}">{esc(d["title"])}</a></h2><p>{esc(desc)}</p><ul>{features}</ul></div><figure class="zoom-figure hover-lift reveal">{toolbar(imgid,image)}<div class="zoom-viewport figure-viewport"><a href="{figure_filename(d)}" title="Open full-size pillar figure"><img id="{imgid}" alt="{esc(d["title"])} feature map" class="zoomable" src="{image}"/></a></div></figure><div class="pillar-review-question reveal"><strong>Pillar review</strong><p>{esc(d["subtitle"])}</p><a class="button primary pillar-feedback-gateway" href="{d["file"]}#pillar-feedback">Leave feedback</a></div><div class="next-pillar-invite"><span>{nextlabel}</span><a class="button ghost" href="{nextlink}">{nextlabel} →</a></div></section>')
def framework(ds,scope):
    name='Flexible Connection Agreements' if scope=='fca' else 'Network Tariffs'; cid=f'{scope}-framework-canvas'; dark,_,_,_=PALETTES[scope]; cards=[]
    for i,d in enumerate(ds):
        branches=''.join(f'<span>{esc(f)}</span>' for f in feature_names(d));cards.append(f'<a class="pillar-card mechanism-taxonomy-card" href="#{d["anchor"]}-section" id="{d["anchor"]}" style="--accent:{dark}"><div class="pillar-head">{icon(i)}<span>{esc(d["title"])}</span></div><div class="branch-list">{branches}</div></a>')
    return node(f'<section class="framework-section mechanism-framework-section" id="framework"><div class="section-heading reveal"><p class="eyebrow">Taxonomy</p><h2>Four pillars of {name}</h2><p>Select a pillar to review its features and definitions.</p></div><div class="zoom-toolbar reveal"><button data-zoom-action="out" data-zoom-target="{cid}" type="button">− Zoom out</button><button data-zoom-action="reset" data-zoom-target="{cid}" type="button">Reset view</button><button data-zoom-action="in" data-zoom-target="{cid}" type="button">+ Zoom in</button></div><div class="framework-shell mechanism-framework-shell reveal"><div class="mechanism-boundary-label">{name} · taxonomy</div><div class="framework-canvas zoomable mechanism-framework-canvas" id="{cid}">{"".join(cards)}</div></div></section>')
def add_library(s,ds):
    old=s.select_one('#resources'); old and old.decompose()
    cards=[('Joint ISGAN WG9 / BRIDGE — Flexibility acquisition mechanism designs','Design features and options for network tariffs.','../docs/materials/tariff/isgan-flexibility-acquisition-mechanism-designs.pdf'),('Ormeño-Mejía et al. (2024)','Flexibility acquisition mechanisms and their interactions.','../docs/materials/tariff/ormeno-mejia-2024-flexibility-mechanism-interactions.pdf'),('ACER — Electricity network tariff practices (2025)','Voltage-level and access-firmness treatment.','https://www.acer.europa.eu/sites/default/files/documents/Reports/2025-ACER-Electricity-Network-Tariff-Practices.pdf'),('Regulation (EU) 2019/943 — Article 18','Principles for network charges.','https://eur-lex.europa.eu/eli/reg/2019/943/2024-07-16/eng')]
    html=''.join(f'<a class="pdf-card hover-lift" href="{esc(url)}" target="_blank" rel="noopener"><span class="pdf-icon">{"PDF" if ".pdf" in url else "EU"}</span><strong>{esc(t)}</strong><em>{esc(p)}</em><small>Open reference →</small></a>' for t,p,url in cards)
    s.main.append(node(f'<section id="resources" class="section-pad resource-section"><div class="section-heading reveal"><h2>References and tools</h2><p>Sources cited in the four tariff pillar tables.</p></div><div class="resource-grid reveal">{html}</div></section>'))
def apply_overview(s,scope,ds,overview,review_template):
    navigation(s,scope,overview,ds,True); progress(s,scope)
    old=s.select_one('#framework'); old.replace_with(framework(ds,scope))
    # Replace summaries as a unit, retain overview images and regulatory context.
    for el in s.select('main > .fca-main-pillar, main > .mechanism-pillar-section'):el.decompose()
    # Retain relevant galleries only; the two redundant tariff illustrations were retired.
    gallery=old.select_one('.evidence-gallery')
    if gallery and scope!='tariff': s.select_one('#framework').append(clone(gallery))
    review=s.select_one('#feedback'); standard=clone(review_template); standard['id']='feedback'
    put(standard.select_one('.review-copy p:not(.eyebrow)'), 'Review the features, definitions and options against existing arrangements. Provide references or national examples where available.')
    links=standard.select('.review-shortcuts a'); links[0]['href']='#'+ds[0]['anchor']+'-section'; links[1]['href']='#framework'; put(links[1],'Return to framework')
    review.replace_with(standard)
    cursor=s.select_one('#feedback')
    for i,d in enumerate(ds):
        sec=overview_section(d,scope,overview,ds[i+1] if i+1<len(ds) else None);cursor.insert_after(sec);cursor=sec
    if scope=='tariff':
        for el in s.select('main > .interaction-zone'):el.decompose()
        put(s.select_one('#idea .split-layout > div:first-child > p:not(.eyebrow)'), 'Record the cost basis and charge structure, granularity of the price signal, price updating and metering, and customer treatment.')
        put(s.select_one('#idea .mechanism-priority p'),'Do the four pillars describe the relevant network tariff arrangements across jurisdictions?')
        put(s.select_one('header .lead'),'Four pillars describing existing network tariff arrangements.')
        primary=s.select_one('header .button.primary');primary['href']='#framework';put(primary,'View the four pillars')
        final=s.select_one('#final-feedback');final.replace_with(node('<section class="section-pad final-feedback-section" id="final-feedback"><div class="section-heading reveal"><p class="eyebrow">Cross-pillar review</p><h2>General comments</h2><p>Comment on terminology or interactions across the four pillars.</p></div><div class="final-feedback-grid reveal"><div class="action-card"><h3>General discussion</h3><button class="button primary load-comments" data-giscus-term="flex-tariff-design" aria-expanded="false" type="button">Open general discussion</button></div></div><div aria-live="polite" class="comments-box general-comments-box" id="comments-general-tariff"></div></section>'))
        add_library(s,ds)
    else:
        # The previous source placed resources before comments. Follow ESSM order.
        resources=s.select_one('#resources'); final=s.select_one('#final-feedback'); final.insert_after(resources.extract())
    return s

def detail_figure(d,scope):
    raw=fig_path(d,scope); return node(f'<figure class="detail-figure hover-lift reveal"><a href="{figure_filename(d)}" title="Open full-size figure"><img alt="{esc(d["title"])} feature map" src="{raw}"/></a><figcaption class="pillar-flow-caption">{esc(d["title"])}: features used to describe existing arrangements.</figcaption></figure>')
def detail_common(s,d,scope,overview,ds):
    name='Flexible Connection Agreements' if scope=='fca' else 'Network Tariffs'; s.body['class']=['connection-pillar-page' if scope=='fca' else 'tariff-pillar-page','mechanism-detail-page'];s.body['data-review-scope']=scope
    s.title.string=d['title']+' | '+name; navigation(s,scope,overview,ds);progress(s,scope)
    old=s.select_one('.floating-home');new=node(f'<a aria-label="Back to pillar on the framework page" class="floating-home" href="{back_target(d,overview)}" title="Back to pillar"><span aria-hidden="true" class="floating-home-icon">↩</span><span class="floating-home-text">Back to pillar</span></a>');old.replace_with(new) if old else s.body.insert(1,new)
    header=s.select_one('.detail-hero');header['style']='--topic-color:var(--theme-accent-dark);';put(header.select_one('.eyebrow'),f'{name} · Pillar {int(d["num"])}');put(header.find('h1'),d['title']);put(header.select_one('.detail-hero-content > p:not(.eyebrow)'),d['subtitle'])
    # Same detail hero navigation as market pillar pages.
    if not header.select_one('.detail-topbar'):
        header.insert(0,node(f'<nav class="topbar detail-topbar"><a class="site-home-link hover-lift" href="../index.html">Home</a><div class="nav-links"><a href="{overview}#framework">Framework</a><a href="{overview}#feedback">Feedback</a><a href="{overview}#resources">References and tools</a></div></nav>'))
    for a in header.select('.detail-topbar a'):
        if 'theoretical-market-framework.html' in a.get('href',''):a['href']=a['href'].replace('theoretical-market-framework.html',overview).replace('#framework-view','#framework').replace('#review','#feedback')
    main=s.main;main['class']=['detail-main','pillar-tutorial-page','mechanism-detail-main']
    ov=main.select_one('.pillar-overview-layout');old=ov.select_one('.fca-pillar-tree,.detail-figure');fig=detail_figure(d,scope);old.replace_with(fig) if old else ov.append(fig)
    # Keep only one scope statement and avoid repeating the main question in a second box.
    for box in ov.select('.fca-main-question'):box.decompose()
    foot=s.select_one('footer.footer a');
    if foot:foot['href']=back_target(d,overview);put(foot,'Back to pillar')
    fb=main.select_one('#pillar-feedback');fb['data-section-key']=d['key'];fb['data-giscus-term']=d['giscus'];
    for b in fb.select('.load-comments,.looks-fine-button'):b['data-progress-key']=d['key']
    fb.select_one('.load-comments')['data-giscus-term']=d['giscus'];fb.select_one('.comments-box')['id']='comments-'+d['key'];put(fb.select_one('.giscus-helper'),'Open the discussion to comment through GitHub Q&A. Opening the discussion or selecting “No further feedback” records this pillar once in the review progress.')
    # Provide consistent next-pillar navigation on detail pages.
    for x in main.select('.detail-next-pillar'):x.decompose()
    i=ds.index(d); nxt=ds[i+1] if i+1<len(ds) else None
    main.append(node(f'<div class="next-pillar-invite detail-next-pillar"><a class="button ghost" href="{back_target(d,overview)}">↩ Back to pillar</a><a class="button primary" href="{nxt["file"] if nxt else overview+"#final-feedback"}">{"Next pillar: "+esc(nxt["title"]) if nxt else "General comments"} →</a></div>'))
    return s

def tariff_detail(template,d,scope,overview,ds):
    s=clone(template); main=s.main; ov=main.select_one('.pillar-overview-layout'); put(ov.select_one('.pillar-philosophy-text'),d['philosophy']);
    # Build exactly the five source columns; no invented data-type column.
    for sec in list(main.select('.tutorial-rich-section,.pillar-feature-map-section,.pillar-worksheet-preview,.fca-key-language-section,.pillar-feedback-section')):sec.decompose()
    guide=''.join(f'<article class="tutorial-step-card reveal"><h3>{esc(r["dim"])}</h3><p>{esc(r["read"])}</p></article>' for r in d['rows'])
    main.append(node(f'<section class="tutorial-rich-section"><div class="section-heading"><h2>Mapping guidance</h2><p class="tutorial-intro">Use consistent tariff identifiers across the four pillars. Record the applicable options and describe other arrangements where indicated.</p></div><div class="tutorial-grid">{guide}</div></section>'))
    rows=[]
    for r in d['rows']:
        refs=''
        for ref in r['sources']:
            dl=f'<a href="{esc(ref["download"])}" '+('target="_blank" rel="noopener">Open PDF' if ref.get('external_pdf') else 'download>Download PDF')+'</a>'
            # External PDFs are opened normally, not falsely advertised as forced downloads.
            if ref.get('external_pdf'): dl=''
            refs+=f'<div class="definition-reference"><span class="definition-reference-label">{esc(ref["label"])}</span><span class="definition-reference-actions"><a href="{esc(ref["open"])}" target="_blank" rel="noopener">Open source</a>{dl}</span></div>'
        rows.append('<tr>'+''.join(f'<td>{esc(r[k])}</td>' for k in ('dim','definition','options','read'))+f'<td class="definition-source-cell">{refs}</td></tr>')
    main.append(node('<section class="pillar-feature-map-section"><div class="section-heading"><p class="eyebrow">Taxonomy</p><h2>Feature definitions and options</h2><p class="feature-matrix-intro">Definitions and options from the proposed network tariff taxonomy. Source references are included in the final column.</p></div><div class="feature-matrix-wrap"><table class="feature-matrix-table tariff-feature-table"><thead><tr><th>Feature</th><th>Definition</th><th>Options</th><th>How to read the choice</th><th>Definition source</th></tr></thead><tbody class="feature-matrix-body">'+''.join(rows)+'</tbody></table></div></section>'))
    main.append(node(f'<article class="pillar-worksheet-preview reveal"><div class="pillar-worksheet-copy"><h3>Mapping worksheet</h3><p>Record the applicable options for Tariff 1–4 using the same identifiers across all four worksheets.</p><div class="worksheet-preview-links"><a class="button primary" href="../{d["download_file"]}" download>Download editable Word table</a></div></div><figure class="pillar-worksheet-figure"><a href="../{d["preview_image"]}" target="_blank" rel="noopener"><img alt="Original Pillar {int(d["num"])} mapping worksheet" src="../{d["preview_image"]}"/></a><figcaption>Preview of the original worksheet. Download the unchanged Word file to complete it.</figcaption></figure></article>'))
    qs=''.join(f'<li>{esc(q)}</li>' for q in d['prompts']); main.append(node(f'<section class="pillar-feedback-section pillar-section reveal" id="pillar-feedback"><div class="section-heading"><h2>Expert feedback</h2><p>Review the proposed terminology and options against existing tariff arrangements.</p></div><ol class="pillar-review-prompts">{qs}</ol><div class="feedback-actions"><button class="button ghost load-comments" data-feedback-action="qna" aria-expanded="false" type="button"><span>Open discussion</span></button><button class="button feedback-action-button looks-fine-button" type="button"><span>No further feedback</span></button></div><p class="giscus-helper"></p><div class="comments-box" aria-live="polite"></div></section>'))
    return detail_common(s,d,scope,overview,ds)
def standalone(template,d,scope,overview,ds):
    s=clone(template);name='Flexible Connection Agreements' if scope=='fca' else 'Network Tariffs';s.title.string=d['title']+' figure | '+name;s.body['class']=['figure-page-body','mechanism-figure-page'];s.body['data-review-scope']=scope; navigation(s,scope,overview,ds);progress(s,scope)
    back=back_target(d,overview); floating=s.select_one('.floating-home'); floating.replace_with(node(f'<a aria-label="Back to pillar" class="floating-home" href="{back}" title="Back to pillar"><span aria-hidden="true">↩</span><span>Back to pillar</span></a>'))
    raw=fig_path(d,scope);s.main.clear();s.main.append(node(f'<div class="figure-full-toolbar"><a class="button ghost" href="{back}">Back to pillar</a><a class="button ghost" href="{d["file"]}">Pillar definitions</a><a class="button primary" href="{raw}" target="_blank" rel="noopener">Open raw SVG</a></div>'));s.main.append(node(f'<img alt="{esc(d["title"])} feature map" src="{raw}"/>'));return s

def apply(root,dist):
    pages=dist/'pages'; fca=sorted([yaml.safe_load(p.read_text(encoding='utf-8')) for p in (root/'content/connection_pillars').glob('*.yml')],key=lambda d:int(d['num'])); nt=sorted([yaml.safe_load(p.read_text(encoding='utf-8')) for p in (root/'content/tariff_pillars').glob('*.yml')],key=lambda d:int(d['num'])); assert len(fca)==len(nt)==4
    fca_template=read(pages/fca[0]['file']); fig_template=read(pages/'market-architecture-figure.html'); review_template=read(pages/'theoretical-market-framework.html').select_one('#review')
    for scope,ds,overview in [('fca',fca,'flexibility-connection-agreement.html'),('tariff',nt,'tariff-design.html')]:
        for d in ds:
            svg_for(d,scope,pages/fig_path(d,scope))
        write(apply_overview(read(pages/overview),scope,ds,overview,review_template),pages/overview)
        for d in ds:
            s=detail_common(read(pages/d['file']),d,scope,overview,ds) if scope=='fca' else tariff_detail(fca_template,d,scope,overview,ds)
            write(s,pages/d['file']);write(standalone(fig_template,d,scope,overview,ds),pages/figure_filename(d))
    # Preserve old public bookmarks without presenting the retired six-dimension taxonomy.
    legacy={'tariff-network-cost-driver':'tariff-cost-basis.html','tariff-temporal-locational-resolution':'tariff-price-granularity.html','tariff-response-capability':'tariff-design.html#framework','tariff-fairness-protection':'tariff-customer-treatment.html','tariff-coordination-signals':'tariff-design.html#framework','tariff-evidence-performance':'tariff-design.html#framework'}
    for old,dest in legacy.items():
        (pages/(old+'.html')).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={dest}"><title>Network Tariffs | Updated taxonomy</title></head><body><p>The Network Tariffs taxonomy has been updated. <a href="{dest}">Open the current framework or pillar.</a></p></body></html>',encoding='utf-8')
    # Correct missing zoom IDs on original market pillar images, and exact figure return links.
    market=read(pages/'theoretical-market-framework.html')
    for fig in market.select('.zoom-figure'):
        b=fig.select_one('[data-zoom-target]');img=fig.select_one('img.zoomable')
        if b and img:img['id']=b['data-zoom-target']
    write(market,pages/'theoretical-market-framework.html')
    for p in pages.glob('*-figure.html'):
        s=read(p)
        if s.body.get('data-review-scope')=='tmf':
            a=s.select_one('.figure-full-toolbar a');f=s.select_one('.floating-home')
            if a and f:f['href']=a['href'];f['title']='Back to pillar';f['aria-label']='Back to pillar';f.clear();f.append('↩ Back to pillar');write(s,p)
