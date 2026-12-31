# Maintaining the research website

[Live site](https://yemaodiaoling-max.github.io/product-coincidence/) · [Chinese maintenance guide](README.zh-CN.md) · [Release workflow](../RELEASING.md)

The root always serves English. The language switch goes to the matching page under `zh/` and back. Both editions work without a language cookie or redirect. Only the component explorer needs JavaScript for interaction.

## Keep the archive and website aligned

- Current collection metadata comes from the root CITATION.cff. Its two citations must agree. The classification and dual note retain the edition in edition.json until those four PDFs are reissued. Do not advance that pin for a collection-only update.
- For the standalone coordinates article, update paper/coordinates.bib, the DOI in the source and guide, and both PDFs together. Reserve the article version DOI before typesetting. Upload both PDFs to the same Zenodo record, link the collection as parent and compare the archived files with the local files. Record their SHA-256 values and the verified article metadata in archive.json. Never refresh hashes simply to clear a failed build. This is an offline comparison with the last checked archive, not a live Zenodo query.
- Edit [problems.json](problems.json) once for both indexes and both detail pages. Keep IDs stable when revising or resolving a question. Review the question status, cited sections and reading guide at each release.
- After deployment verify the DOI landing page, citation download, PDFs, translations and sitemap. The workflow does not publish to Zenodo or create new DOIs.

During a release, update the three root README files and CITING.md in the same commit as the citation files. The builder checks the collection DOI, article record, article DOI label and BibTeX path, plus the localized article and problems links on each overview. A failed check prevents deployment.

## Preview an edit

Use Python 3.11 or newer at the repository root.

```sh
python -m pip install -r website/requirements.txt
python -B website/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory build/pages
```

Open [the preview](http://127.0.0.1:8000/) and check both editions. To work offline with a complete local copy of the pinned GitHub Release assets, replace the build command with `python -B website/build.py --pdf-dir PATH_TO_ASSETS`. The builder replaces the generated directory only after checks pass. Never edit or commit that directory.

- Edit article titles, abstracts, summaries and examples in [papers.json](papers.json). Match each PDF's title, byline and date. Keep the existing slugs stable so external citations still work.
- For another separately archived preprint, copy the shifts entry. Choose a unique slug, supply both labels and translations and set `article` to the folder name under `paper/`. Provide `CITATION.bib` in the existing format and `<article>-en.pdf` and `<article>-zh.pdf` there. Set `guide` to the shared relative path under both language documentation trees at the pinned tag. Check author order, DOI and links. The paper pages, home list, citation downloads and sitemap are generated together.
- Layout, navigation and note text live in [templates](templates/). Styles are in [site.css](site.css). Update [count.js](count.js) only when the mathematical rule changes. Check the complete orders 3 and 4 and both single-deletion cases.
- Standalone publications use their own metadata. The classification belongs to the working paper. Only independent preprints carry their own article DOIs in citation metadata.

## Advance the published edition

After the GitHub Release and the Zenodo version DOI have been verified and the two DOI fields in `CITATION.cff` agree, run the following with the release PDFs and `SHA256SUMS.txt`.

```sh
python -B website/pin.py PATH_TO_ASSETS
python -B website/build.py --pdf-dir PATH_TO_ASSETS
```

Review [edition.json](edition.json), both abstracts, the numerical examples, the briefs and links to the tagged source. Commit the pin with all related edits. Until then the core PDFs and proofs stay on the last verified release.

## Publish and verify

The [Pages workflow](../.github/workflows/pages.yml) builds selected changes on `main` or runs on demand. In GitHub Actions check **Academic site** for the exact commit. After deployment run `python -B website/check_live.py` against a fresh build of that commit. This compares the public files, PDF types and indexing headers. A stale CDN response can take time to refresh. To roll back, revert the site changes in a new commit and verify again.

Keep the URL-prefix property matching the [root](https://yemaodiaoling-max.github.io/product-coincidence/) in [Search Console](https://search.google.com/search-console/). For HTML-tag verification store only the public verification meta tag's content in `website/google-verification.txt` and leave it in place. Never store account credentials. Submit the [sitemap](https://yemaodiaoling-max.github.io/product-coincidence/sitemap.xml) and inspect each article URL listed in the sitemap. Preserve the full visible abstracts, one article per URL, citation tags and direct local PDF links described in the [Scholar inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html). Site checks cannot establish indexing.
