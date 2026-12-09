# PCI OKF Workbench

A de-duplicated [Open Knowledge Format](OKF_SCHEMA.md) (OKF) bundle that
reconciles 20 PCI SSC security standards into 15 canonical sections, plus a
single-page browser workbench for reading, navigating and extending it.

Each shared rule is stated once and cited to every source document and page it
came from. Cross-document disagreements are surfaced as Reconciliation notes,
and every source standard maps to the sections it contributes to.

## What is in the bundle

| Path | Contents |
|------|----------|
| [`index.md`](index.md) | Bundle landing page |
| [`sections/`](sections/index.md) | The 15 canonical, reconciled sections (`NN Name/Name.md`) |
| [`standards/`](standards/index.md) | One landing page per source standard, listing the sections it feeds |
| [`RECONCILIATION.md`](RECONCILIATION.md) | De-duplication counts and the 27 resolved conflicts |
| [`TRACEABILITY.md`](TRACEABILITY.md) | Every section mapped to the source documents and page numbers it cites |
| [`OKF_SCHEMA.md`](OKF_SCHEMA.md) | Frontmatter schema, page types and style rules |
| `index.html` | The workbench viewer |
| `okf-manifest.json` | List of markdown files the viewer loads |
| `gen_manifest.py` | Regenerates `okf-manifest.json` |
| `netlify.toml` | Netlify settings: no build step, publish the repo root |

### Canonical sections

01 Governance, Scope and Roles - 02 Cryptographic Key Management -
03 Cryptographic Algorithms and Key Strengths - 04 PIN Protection and Processing -
05 Account Data Protection, Storage and Retention -
06 Physical Security and Tamper Response - 07 Device and Hardware Security -
08 Secure Software Lifecycle - 09 Software and Application Security Controls -
10 COTS and Mobile Payment Acceptance - 11 Attestation, Testing, Evaluation and Listing -
12 Vendor, Third-Party and TSP Obligations -
13 Logging, Monitoring and Incident Response -
14 Network and Communications Security - 15 Access Control and Authentication

### Source standards

PCI DSS v4.0.1, PIN Security, PTS POI, PTS HSM, P2PE, Secure Software Standard
and its supporting documents, Secure SLC, 3DS Core, 3DS SDK, 3DS Data Matrix,
SPoC (security, test and MSR annex), CPoC, MPoC, Card Production (logical and
physical) and Token Service Provider. See [`standards/index.md`](standards/index.md)
for exact titles and versions.

## Using the workbench

The viewer is a static page: it fetches `okf-manifest.json`, then every
markdown file listed there, and renders the bundle in the browser.

Serve the repo root over HTTP (opening `index.html` from `file://` will not
work, because the page uses `fetch`):

```sh
python3 -m http.server 8000
# open http://localhost:8000/
```

The repo deploys as-is to static hosts:

- Netlify: add a new site from the repo, leave the build command blank and set
  the publish directory to `.` (the repo root). `netlify.toml` already sets
  this, and marks `okf-manifest.json` as `no-cache` so new or renamed pages show
  up straight after a deploy.
- GitHub Pages: deploy from the default branch root. `.nojekyll` is included so
  files are served untouched.

The workbench provides:

- A section by standard coverage matrix, with drill-down to the cited units.
- A reader for every section, standard and index page.
- A guided ingest flow for adding one more PCI SSC standard from a PDF:
  decompose, compare against existing sections, then review proposed additions
  and conflicts. In-progress drafts are kept in browser `localStorage`. The
  ingest step relies on Claude, so it runs only when the page is hosted as a
  Claude artifact. On a static host (Netlify, GitHub Pages, a local server) the
  Ingest tab is hidden and `#ingest` redirects to the matrix.
- Export of the updated bundle as a zip, laid out like this repo: every markdown
  file, `okf-manifest.json`, `gen_manifest.py`, `netlify.toml`, `.nojekyll` and
  a read-only `index.html`. The exported `index.html` has the ingest feature
  removed, so an unzipped bundle can be committed and deployed to Netlify
  without changes.

Runtime dependencies (marked, DOMPurify, pdf.js, JSZip) and fonts load from
public CDNs, so the page needs network access.

### Ingest-only code in `index.html`

Everything that only the ingest flow uses is wrapped in paired markers:
`<!-- @ingest:start -->` ... `<!-- @ingest:end -->` in markup and
`/* @ingest:start */` ... `/* @ingest:end */` in CSS and JavaScript. The export
removes each marked block from its copy of the page. When you add ingest code,
keep it inside a marked block. A missing, nested or mismatched marker makes the
export fail with the line number rather than write a half-stripped page.

## Editing the bundle

- Editing the text of an existing markdown file needs no extra step.
- After adding, renaming or deleting a markdown file, regenerate the manifest
  (GitHub Pages cannot list directories):

  ```sh
  python3 gen_manifest.py            # from the repo root
  python3 gen_manifest.py path/to/bundle
  ```

- Every page needs `type`, `title` and `description` frontmatter. Follow
  [`OKF_SCHEMA.md`](OKF_SCHEMA.md) for the full field reference.
- Keep prose plain ASCII: no section signs, em or en dashes, arrows, curly
  quotes or ellipsis glyphs (see the "No AI-tell glyphs" rule in the schema).
- `TRACEABILITY.md` is generated from the inline citations in the section
  bodies. Do not edit it by hand.

## How the bundle was built

Source PDFs were extracted to text and read end to end, decomposed per
document, clustered by meaning into 15 canonical sections, then reconciled:
duplicates collapsed, complementary facets merged, scoped differences kept as
labelled variance, and genuine conflicts flagged for human decision. All 27
flagged conflicts were reviewed and resolved before the section bodies were
written.

## Disclaimer

This bundle is an unofficial working aid. It is not endorsed by or affiliated
with the PCI Security Standards Council and does not replace the official
standards. For assessment and compliance decisions, always refer to the
original documents at <https://www.pcisecuritystandards.org/>.

## License

The original work in this repository is released under the [MIT License](LICENSE).
PCI SSC standards content remains the property of PCI Security Standards
Council, LLC; see the third-party section of [`LICENSE`](LICENSE).
