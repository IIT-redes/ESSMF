# link to the website:

https://iit-redes.github.io/ESSMF/

# Flexibility Acquisition Mechanisms — common framework (v35)

A descriptive taxonomy of Electricity System Services Market arrangements, Flexible Connection Agreements and Network Tariffs, with expert review.

## Preview and deployment

- Open root `index.html` for a local preview. For embedded Giscus comments, serve the website over HTTP(S) or deploy to GitHub Pages.
- For a source build, install `requirements.txt` and run `python scripts/build.py`, followed by `python scripts/validate.py`. The generated site is `dist/`.
- The package also contains the generated site at the repository root for branch/root deployment. The restored GitHub Actions workflow builds and publishes `dist/`. Use GitHub Actions as the Pages source when using the workflow.
- Editable content lives in `content/`. `site_src/` contains the design templates and assets. `.pages.yml` configures Pages CMS.
- Network Tariffs review: see `NT_GITHUB_DISCUSSION_SETUP.md`.
