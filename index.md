---
type: Index
title: PCI OKF Bundle
description: De-duplicated Open Knowledge Format bundle reconciling 20 PCI SSC security standards into 15 canonical sections.
resource: ""
tags: [okf, pci, index]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: null
standards: []
source_ref: ""
---

# PCI OKF Bundle

Domain: PCI SSC security standards. This bundle reconciles 20 source standards
into 15 canonical, de-duplicated sections. Each shared rule is stated once and
cited to every source it came from; cross-document disagreements are surfaced
as Reconciliation notes; and every source document maps to the sections it
feeds. The bundle is the single source of truth.

## Navigate

- [Canonical sections](sections/index.md) - the 15 reconciled sections.
- [Source standards](standards/index.md) - the 20 PCI standards and the sections
  each one contributes to.
- [Reconciliation report](RECONCILIATION.md) - de-duplication counts and the 27
  resolved conflicts.
- [Traceability reference](TRACEABILITY.md) - every section mapped to the source
  documents and page numbers it cites, for full traceability back to the PDFs.
- [Frontmatter schema](OKF_SCHEMA.md) - how pages are structured.
- Navigation map: open `viz/index.html` after running the visualizer.

## How it was built

Source PDFs were extracted to text and read end to end, decomposed per document,
clustered by meaning into 15 canonical sections, then reconciled: duplicates
collapsed, complementary facets merged, scoped differences kept as labelled
variance, and genuine conflicts flagged for human decision. All 27 flagged
conflicts were reviewed and resolved before the section bodies were written.
