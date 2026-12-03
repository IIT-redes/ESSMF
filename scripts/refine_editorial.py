"""Presentation-only editorial pass. Retains diagrams, interactions, tables and discussion keys."""
from bs4 import BeautifulSoup
import re

DIR='https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02019L0944-20251012'
REG='https://eur-lex.europa.eu/eli/reg/2019/943/2024-07-16/eng'

def put(el,value):
    if el is not None: el.clear();el.append(value)
def rep(s,sel,value):put(s.select_one(sel),value)
def paragraphs(s,sel,values):
    host=s.select_one(sel)
    if not host:return
    ps=[p for p in host.find_all('p',recursive=False) if 'eyebrow' not in p.get('class',[])]
    for i,val in enumerate(values):
        if i<len(ps):put(ps[i],val)
        else:
            p=s.new_tag('p');p.string=val;host.append(p)
    for p in ps[len(values):]:p.decompose()
def source(s,host,label,url):
    if not host:return
    for p in host.select('.editorial-reg-reference'):p.decompose()
    p=s.new_tag('p',attrs={'class':'editorial-reg-reference'});a=s.new_tag('a',href=url,target='_blank',rel='noopener');a.string=label;p.append(a);host.append(p)
def rename(s,sel,mapping):
    for e in s.select(sel):
        v=e.get_text(' ',strip=True)
        if v in mapping:put(e,mapping[v])
def remove(s,sel):
    for el in s.select(sel):el.decompose()

def refine(s,path,feedback):
    name=path.name
    if s.select_one('meta[http-equiv="refresh"]'):return
    # Do not touch source-authored definition tables, SVGs, questionnaires or identifiers.
    rename(s,'nav a, nav button',{'Our proposal':'Framework','Core idea':'Purpose','What is the proposal?':'Purpose','What is the mechanism?':'Purpose','What is the agreement?':'Purpose','Why does it matter?':'Regulatory context','Why it matters':'Regulatory context','Who is affected?':'Roles and responsibilities','Who is affected':'Roles and responsibilities','Where is it applicable?':'Applicability','General comments and material upload':'General comments','How to review':'Expert review','Review dimensions':'Design dimensions','Framework map':'Taxonomy','Contribute feedback':'Expert review','Resources':'References and tools'})
    if name=='theoretical-market-framework.html':
        rep(s,'#journey .section-heading h2','Scope and application')
        # Keep the clickable image cards and the existing visual sequence; avoid a duplicate prose introduction.
        for el,v in zip(s.select('#journey .question-visual span'),['Purpose','Regulatory context','Market roles and actors','Application']):put(el,v)
        for card,(t,p) in zip(s.select('#journey .journey-card'),[('Purpose','Common description of market arrangements.'),('Regulatory context','Flexibility services and market-based procurement.'),('Roles and actors','System operators and other market participants.'),('Application','Mapping existing market designs.')]):
            put(card.find('span'),t);put(card.find('p'),p)
        paragraphs(s,'#idea .text-block',['The five pillars describe market architecture, sub-market coordination, market optimisation, market operation and network representation. Different national arrangements may be described using the same features and options.','The taxonomy is a descriptive proposal for review; it does not prescribe a market model.'])
        rep(s,'#idea .image-panel span','Market architecture')
        paragraphs(s,'#why .text-block',['Article 32 of Directive (EU) 2019/944 addresses DSO procurement of flexibility services, including congestion management, through transparent, non-discriminatory and market-based procedures, subject to the specified regulatory exceptions.','Article 13 of Regulation (EU) 2019/943 addresses redispatching. Record the applicable legal and market arrangements separately from the descriptive taxonomy.'])
        source(s,s.select_one('#why .text-block'),'Directive (EU) 2019/944 · Article 32',DIR)
        p=s.new_tag('p',attrs={'class':'editorial-reg-reference'});a=s.new_tag('a',href=REG,target='_blank',rel='noopener');a.string='Regulation (EU) 2019/943 · Article 13';p.append(a);s.select_one('#why .text-block').append(p)
        rep(s,'#why .image-panel span','Network representation')
        paragraphs(s,'#where .text-block',['Use the taxonomy to describe existing markets and their interactions. Record the jurisdiction, service, network level and applicable arrangements; retain national terms alongside the common features.'])
        for el,v in zip(s.select('#where .gallery-tile span'),['Sub-market coordination','Market optimisation','Market operation']):put(el,v)
        # Use the actual feature headings rather than invented extra dimensions in summary lists.
        groups={
            'market-architecture':['Sub-markets: number, timing and type','Service(s) and product(s)','Location','Market roles and actors'],
            'sub-market-coordination':['Allocation principle of flexibility','System operator order, TSO access and commitment','Forwarding of bids','Timeframe for coordination'],
            'market-optimization':['Market optimisation methodology','Sub-market optimisation strategy','Sub-market clearing objective'],
            'market-operation':['Remuneration scheme and remunerated product attribute','Market clearing type','Procurement frequency','Bid properties'],
            'network-representation':['Representation of network constraints','Timing of inclusion of network constraints']}
        for slug,vals in groups.items():
            for host in s.select(f'.pillar-card[href="#{slug}"] .branch-list, #{slug} .pillar-text ul'):
                tag='span' if 'branch-list' in host.get('class',[]) else 'li';host.clear()
                for val in vals: el=s.new_tag(tag);el.string=val;host.append(el)
        rep(s,'.optimization-card .pillar-head span:last-child','Market optimisation')
        paragraphs(s,'#review .review-copy',['Review the features, definitions and options against existing market arrangements. Identify missing or ambiguous terms and provide references where available.'])
        for card,(title,p) in zip(s.select('#review .review-step'),[('Select a pillar','Open the pillar corresponding to your expertise.'),('Review the features','Use the figure, definitions and mapping worksheet.'),('Provide comments','Open the discussion or select No further feedback. Each pillar is counted once.')]):put(card.find('h3'),title);put(card.find('p'),p)
        for sec in s.select('.pillar-review-question'):
            put(sec.find('strong'),'Pillar review');put(sec.find('p'),'Review the definitions and options on the pillar page.')
        for el in s.select('.next-pillar-invite'):
            # Keep next-pillar navigation, remove the repeated thank-you paragraph.
            for p in el.select('p'):p.decompose()
            for e in el.select('strong'):put(e,'Next pillar' if 'final-invite' not in el.get('class',[]) else 'General comments')
        rep(s,'#final-feedback .action-card h3','General comments')
        rep(s,'#final-feedback .action-card p','Share cross-pillar comments or references in the discussion.')
        rep(s,'#resources .section-heading p','Supporting references for the framework and its application.')
        # Hide configuration-only content and unconfigured channels from reviewers.
        if feedback['general'].get('poll_url','#')=='#' and feedback['general'].get('upload_url','#')=='#':remove(s,'#poll-upload')
        if feedback['general'].get('upload_url','#')=='#':
            for card in s.select('#final-feedback .action-card'):
                if card.select_one('.upload-link'):card.decompose()
        if not s.select('a[href="#feedback-guide"]'):remove(s,'#feedback-guide')
    elif name in ['tariff-design.html','flexibility-connection-agreement.html']:
        is_tariff=name=='tariff-design.html'
        # The split panels use nested content. Keep those panels and their imagery, edit the actual prose.
        for section,text in [('idea', 'Record the four pillars of the applicable tariff arrangement, including the national terms and charging methodology.' if is_tariff else 'Record the four pillars and the corresponding national terminology.'),('who','Identify the network operator, regulatory authority and affected system users. Record supplier and aggregator roles where relevant.' if is_tariff else 'Identify the system operator, system user, competent authority and, where applicable, the supplier, aggregator or balance responsible party.')]:
            host=s.select_one('#'+section+' .split-layout > div')
            if host: paragraphs(s,'#'+section+' .split-layout > div:first-child',[text])
        remove(s,'.mechanism-extra-explanation')
        for h in s.select('#idea h3'):
            if h.get_text(' ',strip=True).lower() in ('headline question','the headline question'):
                put(h,'Review question');p=h.find_next_sibling('p');put(p,'Do the proposed dimensions describe the relevant tariff arrangements across jurisdictions?' if is_tariff else 'Do the four pillars describe the relevant connection arrangements across jurisdictions?')
        rep(s,'#where .eyebrow','Application')
        source(s,s.select_one('#why .section-heading') or s.select_one('#why'),'Regulation (EU) 2019/943 · Article 18' if is_tariff else 'Directive (EU) 2019/944 · Article 6a',REG if is_tariff else DIR)
        if not is_tariff:
            # The legal definition is already in scope; retain the compact glossary cards, including their source links.
            rep(s,'.fca-key-terms h3','Additional terminology')
            source(s,s.select_one('#overview .section-heading'),'Directive (EU) 2019/944 · Article 2(24c)',DIR)
            rep(s,'#resources .section-heading p','Supporting references for the taxonomy and definitions.')
        else:
            rep(s,'#feedback .review-copy p:not(.eyebrow)','Review the four pillars, or comment on the tariff framework as a whole.')
            # Use existing mechanism discussion instead of the unset general feedback URL.
            for card in s.select('#final-feedback .action-card'):
                if card.select_one('.general-feedback-link') and feedback['general'].get('general_feedback_url','#')=='#':
                    link=card.select_one('.general-feedback-link');link['href']='#feedback';link['class']=['button','primary'];put(link,'Open framework discussion')
                if card.select_one('.upload-link') and feedback['general'].get('upload_url','#')=='#':card.decompose()
    elif name.startswith('tariff-'):
        rename(s,'h2',{'Choices that must be made explicitly':'Design features and options','The same design choice creates different responsibilities and risks':'Roles and responsibilities','What remains open?':'Review questions','What should support the decision?':'Relevant evidence'})
        rename(s,'h3',{'Review principle':'Mapping note'})
        rename(s,'.eyebrow',{'Practical example':'Example','Stakeholder implications':'Actors','Evidence expected':'References and evidence'})
        # No numerical claims from hypothetical examples; keep illustrative content distinct.
        rep(s,'.dimension-detail-hero .button.primary','View definition')
        source(s,s.select_one('#meaning .section-heading') or s.select_one('#meaning'),'Regulation (EU) 2019/943 · Article 18 (regulatory context)',REG)
    elif name in ['market-architecture.html','sub-market-coordination.html','market-optimization.html','market-operation.html','network-representation.html','connection-access-right-design.html','connection-contract-evolution.html','connection-operational-interface.html','connection-curtailment-compensation.html']:
        rename(s,'h2',{'How to think about this pillar':'Scope','Read the pillar as a design procedure':'Mapping guidance','Read the pillar as a design sequence':'Mapping guidance','Terms to keep consistent':'Additional terminology','Evaluate this pillar':'Expert feedback'})
        rename(s,'.eyebrow',{'Source-grounded tutorial':'Scope','Pillar philosophy':'Scope','Market-design intelligence':'Mapping guidance','Design tutorial':'Mapping guidance','Key language':'Terminology'})
        rep(s,'.detail-hero .button.primary','Expert feedback')
        if name=='market-optimization.html':rep(s,'h1','Market optimisation')
    elif name=='our-work.html':
        rep(s,'.work-source-note','Project records: European Commission CORDIS.')
        for p in s.select('.project-people'):put(p,p.get_text(' ',strip=True).replace('Team experience: ','Team members: '))
    # Remove unavailable form links only; actual discussion and progress controls are unchanged.
    forms={x['key']:x.get('form_url','#') for x in feedback.get('dimension_pages',[])+feedback.get('mechanisms',[])}
    for a in s.select('a.feedback-form-link'):
        key=a.get('data-feedback-page') or a.get('data-mechanism')
        if key and forms.get(key,'#')=='#':a.decompose()
    # Standardise the remaining visible heading spelling; do not rewrite definitions or discussion titles.
    for tag in s.select('title,h1,h2,.pillar-head span,nav a'):
        if tag.find(['a','svg','img','button']):continue
        t=tag.get_text(' ',strip=True)
        if 'Market optimization' in t or 'market optimization' in t:
            put(tag,t.replace('Market optimization','Market optimisation').replace('market optimization','market optimisation'))
    # Avoid duplicated eyebrow/heading text; retain meaningful pillar and section labels.
    for el in s.select('.eyebrow'):
        h=el.find_next_sibling(['h1','h2','h3'])
        if h and el.get_text(' ',strip=True).casefold()==h.get_text(' ',strip=True).casefold():
            el.decompose()
    # Styling is intentionally limited to the small legal source line; existing visual CSS is untouched.
    if s.select_one('.editorial-reg-reference'):
        if not s.select_one('#editorial-v31-style'):
            style=s.new_tag('style',id='editorial-v31-style');style.string='.editorial-reg-reference{font-size:.88rem;margin:.75rem 0 0;line-height:1.45}.editorial-reg-reference a{color:inherit;text-decoration:underline;text-underline-offset:3px}';s.head.append(style)
