---
type: Index
title: OKF Frontmatter Schema
description: Frontmatter specification and type resolution for this bundle.
resource: ""
tags: [okf, schema]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: null
standards: []
source_ref: ""
---

# OKF Frontmatter Schema

This bundle is an Open Knowledge Format projection of the PCI SSC security
standards corpus. It is organized section-first: canonical, de-duplicated
sections are the content axis, and source documents ("standards") are landing
pages that map to the sections they contribute to. The bundle is the single
source of truth; Confluence, RAG, and the graph visualizer are one-way
read-only projections.

## Mandatory vs recommended

Exactly one field is mandatory: `type`. The lint gate (`tools/okf_lint.py`)
additionally enforces non-empty `title` and `description` on every page, and
rejects placeholder or empty ownership. Everything else is convention.

## Field reference

```yaml
---
type: Section            # Section | Standard | Index
title: Access Control
description: One-line summary - the reconciled intent of this section.
resource: ""             # canonical published URL; empty until published
tags: [example-tag]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review           # draft | review | approved
version: 1.0.0
branch: sections         # "sections" for section pages, "standards" for standard pages
section: "06 Access Control"   # canonical section id (null for standard/index pages)
standards: [Doc A, Doc B] # section pages: contributing source docs
source_ref: ""           # standard pages: original document reference (file / doc number)
---
```

| Field | Section page | Standard page | Index page |
|-------|-------------|-------------|-----------|
| `type` | `Section` | `Standard` | `Index` |
| `branch` | `sections` | `standards` | dir's branch |
| `section` | canonical id `"NN Name"` | `null` | `null` |
| `standards` | list of contributing source docs | `[]` | `[]` |
| `source_ref` | `""` | original file / doc number | `""` |

## Type resolution

`type` resolution is first-match, most-specific-first. The bundle uses three
types: `Section`, `Standard`, `Index`. Keep `type` plus `title` plus `description`
on every page so the lint gate passes.

## Node families and edges

- Section pages (`sections/NN <Name>/<Name>.md`) are the reconciled canonical
  statement of one section, de-duplicated across all 20 source documents.
- Standard pages (`standards/<Doc>.md`) are one per source document; the "Sections
  this standard contributes to" list carries the standard-to-section edges.
- Edges: standard to section (participation, from a section's `standards:` list and
  the standard page's contribution list) and section to section (see-also, from
  body cross-links). The visualizer renders both.

## No AI-tell glyphs

This bundle must not contain the section sign, em or en dashes, arrows, curly
quotes, ellipsis, a middle dot or raw bullet used as a separator, or the
`<= >= x` math glyphs in prose. Use plain ASCII: `s.` or `clause` for sections,
`-` for hyphens and list bullets, "to" or "see also" for arrows, straight
quotes, `...`, and `<= >= x` only inside a table cell where math is unavoidable.
