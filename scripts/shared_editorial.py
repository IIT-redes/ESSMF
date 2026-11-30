"""Shared editorial language for every public page, including figure and legacy pages.
Only presentation text is changed; discussion identifiers, URLs and technical data are preserved.
"""
from bs4 import BeautifulSoup
import re


def harmonise(soup, path, home):
    n=home['navigation']; f=home['footer']; cards=home['mechanism_cards']
    filename=path.name
    labels={'who we are':n['team'],'our work':n['work'],'library':n['resources'],
            'reference library':n['resources'],'mechanisms':n['mechanisms'],
            'tariff design':n['submenus'][0]['title'],
            'flexible connection agreement':n['submenus'][1]['title'],
            'preventive network-use price signals':n['submenus'][0]['description'],
            'conditional and non-firm access rights':n['submenus'][1]['description'],
            'explicit market-based procurement':n['submenus'][2]['description']}
    # All navigation links and labels, without rewriting nested controls or hrefs.
    for tag in soup.select('nav a, nav button, nav strong, nav small'):
        val=tag.get_text(' ',strip=True)
        if val.casefold() in labels:
            tag.clear(); tag.append(labels[val.casefold()])
    if filename=='index.html':
        return
    # The same names apply to supporting-page headings, browser titles and labels.
    for tag in soup.select('title, h1, h2, h3, .eyebrow, .progress-scope-label'):
        val=tag.get_text(' ',strip=True)
        if val.casefold() in ('who we are','our work','library','reference library'):
            tag.clear(); tag.append(labels[val.casefold()]); continue
        if tag.name=='title' or 'eyebrow' in (tag.get('class') or []) or 'progress-scope-label' in (tag.get('class') or []):
            revised=re.sub(r'^Who we are(?=\s*(?:\||$))',n['team'],val,flags=re.I)
            revised=re.sub(r'^Our work(?=\s*(?:\||$))',n['work'],revised,flags=re.I)
            revised=re.sub(r'^Tariff design(?=\s*(?:[·|]|$|review\b))',n['submenus'][0]['title'],revised,flags=re.I)
            revised=re.sub(r'^Flexible connection agreement(?=\s*(?:[·|]|$|review\b|library\b))',n['submenus'][1]['title'],revised,flags=re.I)
            revised=re.sub(r'\| Tariff design\s*$', '| '+n['submenus'][0]['title'],revised,flags=re.I)
            revised=re.sub(r'\| Flexible connection agreement\s*$', '| '+n['submenus'][1]['title'],revised,flags=re.I)
            if revised!=val: tag.clear();tag.append(revised)
    # The mechanism overview titles/introductions match the three revised cards.
    overviews={'tariff-design.html':0,'flexibility-connection-agreement.html':1,'theoretical-market-framework.html':2}
    if filename in overviews:
        card=cards[overviews[filename]]
        h=soup.select_one('header h1')
        if h: h.clear();h.append(card['title'])
        if soup.title: soup.title.string=card['title']+' | '+home['hero']['browser_title']
        lead=soup.select_one('header .lead')
        if lead: lead.clear();lead.append(card['summary'])
    # Dedicated mechanism reference collections remain accessible and are not deleted.
    for section in soup.select('section#resources'):
        head=section.select_one('.section-heading') or section
        h=head.find('h2')
        if h: h.clear();h.append(n['resources'])
        eyebrow=head.select_one('.eyebrow')
        if eyebrow: eyebrow.decompose()
    # Keep useful back navigation while applying the spreadsheet attribution everywhere.
    if soup.body and not soup.select_one('meta[http-equiv="refresh"]'):
        foot=soup.select_one('footer.footer')
        if foot is None:
            foot=soup.new_tag('footer',attrs={'class':'footer shared-editorial-footer'}); soup.body.append(foot)
        for old in foot.select('.site-attribution, .site-repository'): old.decompose()
        for a in foot.select('a[href]'):
            if a['href'].rstrip('/')==f['repository_url'].rstrip('/'):
                a.decompose()
        for p in list(foot.find_all('p',recursive=False)):
            if not p.get_text(' ',strip=True): p.decompose()
        a=soup.new_tag('p',attrs={'class':'site-attribution'});a.string=f['attribution'];foot.append(a)
        p=soup.new_tag('p',attrs={'class':'site-repository'}); a=soup.new_tag('a',href=f['repository_url']);a.string=f['repository_label'];p.append(a);foot.append(p)
    # Replace old supporting-page metadata, preserving the actual project and team content.
    for tag in soup.find_all(True):
        for attr in ('aria-label','title','alt'):
            v=tag.get(attr)
            if not isinstance(v,str):continue
            v=re.sub(r'\bOur work\b',n['work'],v,flags=re.I)
            v=re.sub(r'\bWho we are\b',n['team'],v,flags=re.I)
            if v.casefold() in labels:v=labels[v.casefold()]
            tag[attr]=v
