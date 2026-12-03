# v29 - self-contained conceptual framework diagram

The screenshot reported by the reviewer showed the new HTML with no diagram-specific CSS. The v28 packaged stylesheet renders the diagram correctly in Chromium when loaded; a stale or incompletely replaced stylesheet is a plausible cause, but the user's local browser was not inspected.

The complete diagram stylesheet is now embedded in the homepage by the build script, using `site_src/assets/framework-v29.css` as its source. It is included in the repository-root, generated and source homepages. Existing content, links, Giscus configuration and progress scripts are preserved. Reinforcement ends alongside the acquisition mechanism area rather than the third-party resource row.

Verified using Chromium with the current shared stylesheet, the older v25 stylesheet (desktop and mobile), and no shared stylesheet. All scenarios displayed the framework grid and arrows without diagram overflow; the three mechanism title links retained their correct destinations. Normal file navigation was blocked in the test environment, so the browser tests used the packaged HTML and stylesheet contents via set_content. The live site has not been deployed or tested.
