# Shivangi & Shaan

A static family preview of the wedding website. The page, styles, scripts, and images are all in this repository.

## Edit the site

- Edit the timeline and guest information in `index.html`.
- Update the design in `styles.css`.
- Edit the timeline scroll and Jaipur map behavior in `site.js`.
- Replace artwork or photography in `assets/`. Keep file paths relative so they work on a GitHub Pages project URL.

Use a pull request to review changes before merging to `main`.

## Design previews

Open [the comparison page](previews/index.html) through the site or a local HTTP server. Run `python3 tools/build-design-previews.py` after updating the main page’s wedding details to refresh the three previews. Their visual styles live in `previews/designs.css`.

## Guest contact

The hair and makeup link and the footer both open WhatsApp. If the wedding contact changes, update both links in `index.html`.

## GitHub Pages

In **Settings → Pages**, select **Deploy from a branch**, then **main** and **/ (root)**. GitHub Pages publishes the merged `main` branch. The `.nojekyll` file tells Pages to serve the static files directly.

The site has a `noindex` directive. Anyone can open the published page and read the public repository.
