# v31 — terminology and editorial refinement

Based on v29, not the visually simplified v30. The original visual design, image assets, zoomable diagrams, navigation and review interactions are preserved. No new technical mechanism is proposed: the framework is a descriptive common vocabulary for existing arrangements, subject to expert review.

- Revised headlines, scope, actors, applications and review instructions; consolidated repetitive prose and removed unconfigured public feedback/upload links.
- Added concise regulatory context with official EUR-Lex links: Directive (EU) 2019/944 Articles 2(24c), 6a and 32; Regulation (EU) 2019/943 Articles 13 and 18. These provisions are context, not legal endorsement of the taxonomy. The links use the indicated consolidated versions (2025 and 2024).
- Preserved the 55 technical feature rows, source references, supplied worksheets, existing expert questions and Giscus identifiers; corrected market-summary feature labels to match the taxonomy.
- Existing CSS, interactive JavaScript and feedback configuration are byte-identical to v29. The generated root pages and dist pages are synchronized. Source templates are processed by scripts/build.py with editable YAML and the editorial pass scripts/refine_editorial.py.
- Validation and browser layout checks of representative sections passed using locally embedded assets. Browser file navigation was restricted, so end-to-end live navigation, authentication and feedback submission were not tested.

Open the root index.html for local preview, or publish the root files / built dist through the existing deployment setup. Do not publish site_src directly.
