# Maintaining the research website

[Live site](https://yemaodiaoling-max.github.io/product-coincidence/) · [Chinese maintenance guide](README.zh-CN.md) · [Release workflow](../RELEASING.md)

The root always serves English. The language switch goes to the matching page under `zh/` and back. Both editions work without a language cookie or redirect. Only the component explorer needs JavaScript for interaction.

## Keep the archive and website aligned

The independently archived articles in papers.json have independent DOIs. CITATION.cff identifies the collection. The dual note and historical guides use edition.json. Do not change the collection DOI when only an article changes.

1. Start a new version of the existing Zenodo article and reserve its version DOI. Verify author, titles, date, languages and relation to the source collection.
2. Update its paper/ BibTeX, guide and typesetting sources. Build both PDFs. Keep the classification, embeddings, strata and powers archives named SLUG-source-VERSION.zip. Review the abstracts and titles in papers.json.
3. Compare the deposited files, record the version, date, DOI and SHA-256 values in archive.json, and update CITING.md. All three overview files use stable guide paths. Review any explicit identifiers in those files. Commit related edits together.
4. Build before deployment. The site checks citation links, PDF hashes and the versioned source archives against the confirmed manifest. It does not sign in to Zenodo. Verify both live language downloads and DOI resolution after publishing.
5. Maintain stable article and problem URLs. Check the sitemap in Search Console and check OpenAlex, Semantic Scholar and Google Scholar by DOI and title separately for each article and for the collection.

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
- Standalone publications use their own metadata. Each article page carries its own publication metadata.

## Advance the published edition

After the GitHub Release and the Zenodo version DOI have been verified and the two DOI fields in `CITATION.cff` agree, run the following with the release PDFs and `SHA256SUMS.txt`.

```sh
python -B website/pin.py PATH_TO_ASSETS
python -B website/build.py --pdf-dir PATH_TO_ASSETS
```

Review [edition.json](edition.json), both abstracts, the numerical examples, the briefs and links to the tagged source. Commit the pin with all related edits. Until then the core PDFs and proofs stay on the last verified release.

## Publish and verify

The [Pages workflow](../.github/workflows/pages.yml) builds selected changes on `main` or runs on demand. In GitHub Actions check **Academic site** for the exact commit. After deployment run `python -B website/check_live.py` against a fresh build of that commit. This compares the public files, PDF types and indexing headers. A stale CDN response can take time to refresh. To roll back, revert the site changes in a new commit and verify again.

Keep the URL-prefix property matching the [root](https://yemaodiaoling-max.github.io/product-coincidence/) in [Search Console](https://search.google.com/search-console/). For HTML-tag verification store only the public verification meta tag's content in `website/google-verification.txt` and leave it in place. Never store account credentials. Submit the [sitemap](https://yemaodiaoling-max.github.io/product-coincidence/sitemap.xml) and inspect all article URLs. Preserve the full visible abstracts, one article per URL, citation tags and direct local PDF links described in the [Scholar inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html). Site checks cannot establish indexing.

For the strata paper run python -B paper/check_strata.py. Keep both Python files, TeX and BibTeX synchronized in the source ZIP. The build checks these files and the PDF and ZIP digests.

## Working notes

The homepage groups core papers, external problems and proof advances. Maintain both languages of the application titles, summaries and check names in [notes.json](notes.json). When a result changes, review the [page](templates/note.html), [interactive calculation](notes.js), both same-name manuscripts and the corresponding check together. The builder checks file presence. Working links follow main while archived references remain pinned. Text-only changes on GitHub require no site rebuild. Update the metadata whenever a web summary changes.

For tensor embeddings, run python -B paper/check_embeddings.py and python paper/build_embeddings.py. Package both scripts, TeX, BibTeX and licenses. Verify guide page numbers and the three SHA-256 values.

The geometry-across-orders page uses templates/lifting.html and lifting.js. Update both language texts in the same template. Keep the five working notes paired under docs/notes and docs-zh/notes. Test with python -B -m checks chord_geometry. Cite a commit until an edition is archived.
