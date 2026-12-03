from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]; C=ROOT/'content'
def read(p):return yaml.safe_load((C/p).read_text())
def write(p,d): (C/p).write_text(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=120),encoding='utf-8')
# Preserve approved feature/option tables, references, questionnaires, IDs and images.
p='home.yml';d=read(p)
d['hero']['invitation']='A proposed common vocabulary for describing and comparing flexibility acquisition mechanisms across countries. Expert review is invited.'
d['focus_intro']={'title':'Purpose and scope','text':'The taxonomy describes existing arrangements using common features and options, irrespective of national terminology. It is a proposal for expert review, not a prescribed mechanism or a regulatory standard.'}
d['mechanisms_intro']={'title':'Flexibility acquisition mechanisms','text':'Review the taxonomy, definitions and mapping materials for each mechanism.'}
for x,t,txt in zip(d['mechanism_cards'],['Network Tariffs','Flexible Connection Agreements','Electricity System Services Market'],['Design dimensions of network charges and incentives for network use.','Four pillars describing eligibility, contractual conditions, activation and economic arrangements.','Five pillars describing market architecture, coordination, optimisation, operation and network representation.']):
 x.update(title=t,summary=txt,link_label='Open taxonomy →')
d['expert_invitation'].update(title='Expert review',text='Review the definitions and options against existing arrangements. Identify equivalent national terms, missing features and ambiguities; provide references where available.',steps=['Select a mechanism','Review the features','Identify differences','Provide comments'],button='Review a mechanism')
d['footer']['attribution']=d['footer']['attribution'].replace('Reasearch','Research')
# Keep BRIDGE source definitions and original framework arrangement; clarify source attribution separately.
write(p,d)
p='mechanisms/tmf.yml';d=read(p)
d['hero'].update(title='Electricity System Services Market',statement='Theoretical Market Framework',lead='A proposed common vocabulary for describing and comparing markets for electricity system services.',primary_button='View the five pillars',secondary_button='Expert review')
updates={
'journey':('Framework scope','Scope and application',''),
'idea':('Purpose','Common market description',''),
'why':('Regulatory context','Procurement of flexibility services',''),
'affected':('Actors','Market roles and actors',''),
'where':('Application','Mapping existing market arrangements',''),
'case-example':('Illustrative case','Illustrative market mapping','The example illustrates how the five completed tables can be represented in a market architecture.'),
'framework-view':('Taxonomy','Five pillars of the Theoretical Market Framework','Select a pillar to view its features and definitions.'),
'review':('Review procedure','Expert review','Review whether the features and options describe existing arrangements consistently.'),
'final-feedback':('Cross-pillar review','General comments','Comment on terminology, missing features and interactions across pillars.')}
for k,(e,t,x) in updates.items(): d['sections'][k].update(eyebrow=e,title=t,text=x)
for i,x in enumerate(d['pillars'],1):x['eyebrow']=f'Pillar {i}'
d['pillars'][2]['title']='Market optimisation'
d['case_example'].update(explanation_title='Mapping procedure',explanation_intro='Use consistent market identifiers across the five tables. Record applicable options and unknown values separately.',explanation_points=['Identify sub-markets, timing, services, products, locations and roles in Pillar 1.','Use the same identifiers in Pillars 2–5 to describe coordination, optimisation, operation and network representation.','Use the completed entries to position market blocks and represent documented interactions.'],downloads_title='Case materials',mapping_title='Relationship between table entries and figure')
write(p,d)
p='mechanisms/connection.yml';d=read(p)
d['hero'].update(eyebrow='Explicit mechanism',title='Flexible Connection Agreements',philosophy='Connection conditions for flexible injection and withdrawal',lead='A proposed taxonomy for describing and comparing flexible connection agreements.',primary_button='View the four pillars',secondary_button='Expert review')
for k,e,t,x in [
 ('overview','Scope','Flexible connection agreements','Under Directive (EU) 2019/944, Article 2(24c), a flexible connection agreement sets agreed conditions for connecting electrical capacity, including limits and control of injection and withdrawal. The taxonomy describes these arrangements; it does not prescribe contractual terms.'),
 ('idea','Purpose','Common description of connection arrangements','The four pillars describe rationale and eligibility, contractual conditions, activation and operation, and economic arrangements. Record the national terms alongside the common features.'),
 ('why','Regulatory context','Conditions for flexible connections','Article 6a provides for frameworks for new connections in areas with limited or no network capacity. As a general rule, flexible connections must not delay reinforcement; conversion to firm access is to be ensured under established criteria once the network is developed. Permanent agreements may be relevant where network development is not the most efficient solution, as determined by the competent authority.'),
 ('who','Actors','Roles and responsibilities','System operators and system users agree connection conditions within the applicable regulatory framework. Where relevant, record the roles of the regulatory or other competent authority, supplier, aggregator and balance responsible party.'),
 ('framework','Taxonomy','Four pillars','Select a pillar to review its features, definitions and mapping worksheet.')]:d['sections'][k].update(eyebrow=e,title=t,text=x)
d['sections']['who'].update(where_title='Applicability',where_text='Describe the jurisdiction, network level, eligible system users and whether the arrangement applies to a new connection or an increase in capacity. Distinguish the applicable national rules from the options in this taxonomy.')
for x in d['dimensions']: x['link_label']='Open pillar →'
d['feedback'].update(eyebrow='Review procedure',title='Expert review',text='Review the four pillars against documented connection arrangements. Comment on definitions, options and missing features.')
d['final_feedback'].update(eyebrow='Cross-pillar review',title='General comments',text='Comment on features or terminology that affect more than one pillar.')
write(p,d)
p='mechanisms/tariff.yml';d=read(p)
d['hero'].update(eyebrow='Implicit mechanism',title='Network Tariffs',philosophy='Network charges and incentives for network use',lead='Proposed dimensions for describing and comparing network tariff arrangements.',primary_button='View design dimensions',secondary_button='Expert review')
for k,e,t,x in [
 ('overview','Scope','Network tariffs','Network charges recover eligible network costs and may provide incentives for system users to adjust their network use. The implicit flexibility mechanism is a response to price signals rather than procurement of a specified activation.'),
 ('idea','Purpose','Common description of network tariff arrangements','The six review dimensions describe the cost driver, temporal and locational resolution, response capability, fairness and protection, coordination with other signals, and evidence and performance.'),
 ('why','Regulatory context','Principles for network charges','Article 18 of Regulation (EU) 2019/943 establishes principles for network charges, including cost-reflectivity, transparency and non-discrimination, taking account of network security and flexibility. Distribution tariffs may reflect consumption or generation profiles; time differentiation is considered under the conditions specified in Article 18(7).'),
 ('who','Actors','Roles and responsibilities','Identify the network operator, regulatory authority and affected system users. Record the role of suppliers and aggregators where the tariff is reflected in their services or contracts.'),
 ('framework','Taxonomy','Design dimensions','Select a dimension to review the design options and questions.')]:d['sections'][k].update(eyebrow=e,title=t,text=x)
d['sections']['who'].update(where_title='Applicability',where_text='Record the jurisdiction, network level, customer categories, charging variables and any time or locational differentiation. Distinguish national tariff arrangements from the illustrative review options.')
for x in d['dimensions']: x['link_label']='Open dimension →'
# Retain photographs and expandable stakeholder cards; make content a review aid rather than advocacy.
for x,t,txt in zip(d['visual_cards'],['Charging arrangements','System users and resources','Network conditions','Cost allocation','Response to price signals'],['Charging variables and billing periods.','Generation, demand and storage connected to the network.','Network constraints and cost drivers.','Distribution of network charges across user categories.','Available response methods and constraints.']):x.update(title=t,text=txt)
d['feedback'].update(eyebrow='Review procedure',title='Expert review',text='Review the six dimensions and identify differences between existing tariff arrangements.')
d['challenge_intro'].update(eyebrow='Cross-cutting review',title='Questions by actor',text='Optional questions on responsibilities and interactions across dimensions.')
for x,t,q in zip(d['challenges'],['Distribution system operator','Regulatory authority','Aggregator and supplier','System user / flexibility service provider'],['How are the network cost drivers identified and measured?','How are tariff principles and impacts assessed under the applicable regulatory framework?','How do network charges interact with energy prices and explicit procurement?','What information and means of response are available to the system user?']):x.update(title=t,question=q)
d['final_feedback'].update(eyebrow='Cross-dimension review',title='General comments',text='Comment on terminology or interactions across the six dimensions.')
write(p,d)
# Existing market taxonomy is taken from the linked project material. Keep all data rows exactly.
for i,slug in enumerate(['market-architecture','sub-market-coordination','market-optimization','market-operation','network-representation'],1):
 p=f'pillars/{slug}.yml';d=read(p);d['eyebrow']=f'Electricity System Services Market · Pillar {i}'
 if i==3:d['title']='Market optimisation'
 d['tutorial_intro']='Use the same sub-market identifiers when recording applicable features and options.'
 # Mapping instructions are descriptive, not prescriptions for design.
 for x in d['tutorial_sections']:
  x['title']=x['title'].replace('Choose the','Record the').replace('Set access order','Record access order').replace('Check interoperability','Record coordination considerations').replace('Check feasibility and burden','Record representation assumptions')
 d['worksheet_title']='Mapping worksheet';d['worksheet_text']='Record the corresponding features for each sub-market using the same market identifiers across the five pillars.'
 write(p,d)
# FCA main-question and table wording are user-supplied. Keep them intact.
for p in sorted((C/'connection_pillars').glob('*.yml')):
 d=read(p.relative_to(C));d['worksheet_title']='Mapping worksheet';d['worksheet_text']='Record the options for each agreement using consistent agreement identifiers across the four pillars.';write(p.relative_to(C),d)
for p in sorted((C/'dimensions').glob('tariff*.yml')):
 d=read(p.relative_to(C));d['definition_title']='Definition and scope';d['example_title']='Illustrative application';d['feedback_title']='Expert feedback';d['feedback_text']='Identify unclear terms, missing options or differences in existing arrangements. Include a reference or national example where available.'
 d['review_principle']='Record the design option and the applicable methodology or regulatory provision. The example is illustrative, not an assessment of compliance.'
 # Remove assertion-heavy second paragraphs; existing choice definitions and questions retained.
 d['definition_paragraphs']=d['definition_paragraphs'][:1]+['Record the applicable national arrangement, including the selected options and any exceptions.']
 if 'evidence-performance' in p.name:d['example_text']='An assessment of a time-differentiated tariff may compare network use before and after implementation, accounting for weather, energy prices and changes in customer equipment.'
 write(p.relative_to(C),d)
p='team.yml';d=read(p);d.update(title='Research team',intro='Institute for Research in Technology (IIT), Comillas Pontifical University.');
for x in d['members']:x['bio']=x['bio'].replace('Research leadership in','Research on').replace('Research and leadership across','Research on').replace(', computational frameworks, and interactive expert-review platforms',', and computational frameworks')
write(p,d)
p='work.yml';d=read(p);d.update(title='Research and projects',intro='Selected European research projects involving members of the team.');write(p,d)
