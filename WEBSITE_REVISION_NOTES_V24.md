# Website revision v24

- Fixed malformed CSS appended in v23: escaped newline sequences were literal CSS text rather than line breaks. The FCA library now uses readable dark translucent cards, and the four overview cards form a centered 2 x 2 grid (one column on mobile).
- Expanded FCA philosophy and added 15 concise source-linked terms across the overview and pillar pages, retaining the existing four pillar questionnaires and removing the country/framework-fit questionnaire from public pages.
- Independent session review states for FCA (4 pillars), Electricity System Services Market (5 pillars) and Tariff Design (6 dimensions). The relevant fixed bar remains visible on main and detailed review pages, including market diagram viewers. General discussion does not increment a pillar/dimension. Repeated actions count once. Completion animation triggers only on reaching 100%.
- Existing GitHub/Giscus configuration and discussion identifiers preserved. Progress measures review actions, not verification of submitted GitHub comments.
- Validated built output, JS syntax, and browser layout and progress logic with inline assets and simulated session storage. Direct browser navigation was blocked by the local environment, so live GitHub deployment and Giscus authentication were not tested.
- Root-ready HTML/assets/documents synchronized with dist. Existing GitHub Pages deployment settings need not be changed.
