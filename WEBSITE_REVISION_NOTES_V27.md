# ESSMF v27 - site-wide editorial consistency

Based on the original `20262224_revision_of_landing-page.xlsx`, extending v26 beyond the homepage.

## Shared changes
- Rows 5-14: revised navigation labels throughout the site, including supporting pages and figure pages. Research team, Research and projects, Network Tariffs, Flexible Connection Agreements, Electricity System Services Market, References and tools. Existing intra-mechanism navigation remains functional.
- Rows 16, 72-73, 82-83 and 90-91: mechanism overview titles and introductory summaries use the revised wording from the register. Detailed technical explanations, definitions, pillars, worksheets, and review questions remain available.
- Rows 131-132: common attribution and GitHub repository link on all substantive pages, retaining local back links. Legacy redirect pages have updated titles but remain redirects.
- Shared navigation vocabulary is applied by scripts/shared_editorial.py on every build, as well as being updated in static source templates and relevant CMS content/configuration. Feedback progress labels are harmonised without changing their calculations.
- Homepage taxonomy: one shared BRIDGE Annual Report 2021 Annex IV p. 77 link beneath the figure, explicitly covering the four definitions. The distinct 2024-2025 Figure 4.4 attribution remains. The references directory retains its own source links.

## Scope
The workbook was originally a homepage revision register. Its removal instructions for redundant homepage cards/lists were not interpreted as instructions to delete technical pillar pages, mechanism-specific references, or expert-review functionality. The previous homepage revisions remain in place. The spelling of spreadsheet-specified replacement text is retained.

## Verification
- All 29 HTML files (homepage plus 28 pages, including three legacy redirects) scanned in repository root, source and generated output.
- No old exact navigation labels remain. Research and projects page's browser title, eyebrow and aria-label are updated.
- Exactly one 2021 report link and one 2024-2025 report link within the homepage diagram; no per-card source links.
- All 25 substantive subpages carry the revised attribution and repository link.
- Giscus terms, category settings, Q&A and poll settings, progress keys and scopes remain unchanged.
- All definition table and worksheet counts remain unchanged; all downloadable PDF/DOCX documents are byte-identical to v26.
- Generated output and root HTML synchronized. Build, internal-link validation, and JS syntax check passed.
- Isolated taxonomy rendered with the actual CSS at 1440px and 390px without horizontal overflow. Full browser navigation was blocked by the local environment, so live GitHub deployment and authentication were not tested.
