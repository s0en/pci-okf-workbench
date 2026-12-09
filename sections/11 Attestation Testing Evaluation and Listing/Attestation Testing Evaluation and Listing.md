---
type: Section
title: Attestation, Testing, Evaluation and Listing
description: Independent lab evaluation, source-code access, listing integrity, ongoing testing cadences, attack-costing thresholds, evidence recency, and signed attestation across PCI device, software and solution standards.
resource: ""
tags: [pci, evaluation, testing, listing, attestation]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "11 Attestation, Testing, Evaluation and Listing"
standards: [PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI 3DS Core Security Standard v1.0, PCI 3DS Data Matrix v1.2, PCI 3DS SDK Security Standard v1.1, PCI DSS v4.0.1, PCI P2PE Standard v3.2, PCI Secure SLC Standard v1.1, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Secure Software Standard v2.0, PCI PTS HSM Security Requirements v5.0, PCI PIN Security Requirements v3.1, PCI PTS POI Security Requirements v7.0, PCI Token Service Provider Security Requirements v1.0, PCI SPoC MSR Annex v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1]
source_ref: ""
---

# Attestation, Testing, Evaluation and Listing

This section consolidates how PCI devices, software products, SDKs and COTS/mobile solutions are independently evaluated, tested, attested and listed. Source documents are the sole source of truth: every normative clause below cites its origin, legitimate scope variances keep both values, and the two conflicts landing here (C14 and C15) are recorded with a Reconciliation note rather than merged.

## Independent evaluation and listing integrity

Every in-scope device, software product, SDK or COTS/mobile solution must be evaluated by a PCI-recognized laboratory before listing; test evidence supplied solely by the vendor with no lab testing may be rejected by PCI SSC (CPoC v1.0 p.25-26; SPoC-Test v1.1 p.11; SSS v2.0 p.5; 3DS-SDK v1.1 p.11; MPoC v1.1 App D).

The vendor must make full source code available to the evaluating lab, including obfuscated code and in-scope open-source libraries; failure to do so is a failure to meet the applicable security objectives (SPoC-Test v1.1 p.10; 3DS-SDK v1.1 p.11; SSS v2.0 p.5; CPoC v1.0 App E p.157).

A deployed device or solution must match its PCI listing on all identifying attributes (vendor, model, hardware version, firmware version, application version, approval number, SRED status); the listed instance cannot be sampled (POI v7.0 p.6-7; HSM v5.0 p.6-7; PIN v3.1 req 1-1 and req 1-4; P2PE v3.2 req 1A-1.1; SPoC-MSR v1.1 clause 5.2).

Vendor or third-party test evidence may be relied upon only after the lab or assessor first verifies the vendor is Secure SLC-qualified (SSS v2.0 p.5; SLC v1.1 p.9; SPoC-Test v1.1 p.11).

A formal signed attestation (an officer of the company or the lab; an AoC; or an EMVCo Letter of Approval plus PCI Attestation as applicable) must accompany the evaluation submission (POI v7.0 p.32-34; HSM v5.0 declaration forms; 3DS-Core v1.0 p.13; P2PE v3.2; CPoC/SPoC AoC).

Back-end environments that store or process PAN/SAD require a full PCI DSS assessment (plus DESV where applicable), with the AoC covering that scope (SPoC-Test v1.1 req TE1 p.71; CPoC v1.0 req 3.6 and req 4.1; MPoC v1.1; P2PE v3.2 Domain 4; DSS v4.0.1 umbrella).

## Ongoing testing cadences (per scope)

### Scope: general entity (PCI DSS baseline)

- Internal and external vulnerability scans at least once every three months; external scans by a PCI SSC Approved Scanning Vendor (DSS v4.0.1 req 11.3.1, req 11.3.2).
- Internal and external penetration testing at least once every 12 months and after significant change (DSS v4.0.1 req 11.4.2, req 11.4.3).
- Segmentation-control penetration testing at least once every 12 months (DSS v4.0.1 req 11.4.5).

### Scope: service provider / multi-tenant / tokenization (TDE) / COTS back-end monitoring environment

- Segmentation-control penetration testing at least once every six months (DSS v4.0.1 req 11.4.6; DSS v4.0.1 req A1.1.4; TSP v1.0 req 1.1.4; CPoC v1.0 App A req A.2.6).
- Vulnerability scans at least quarterly; back-end penetration test at least annually (CPoC v1.0 App A req A.3.3, req A.3.5).

The 12-month general and six-month service-provider segmentation cadences are kept as a legitimate scope variance per DSS's own split; do not collapse to one value.

### Scope: COTS/SPoC attestation and back-end monitoring (operational testing)

- Attestation performed at initialization and at least once every five minutes (SPoC-Sec v1.1 req 3.2.3).
- Manual attestation events actioned within 48 hours or payment processing auto-disabled (SPoC-Sec v1.1 req 3.2.7).
- Periodic in-field testing of the back-end monitor executed in production, on a basis comparable to the DSS quarterly scan cadence; a Low operational quality fails the evaluation (SPoC-Test v1.1 App B p.82; CPoC v1.0 App A req A.3; MPoC v1.1 req 4A-3.x).

## Attack-costing pass thresholds (per standard)

- SPoC-Sec / SPoC-Test: attack costing per Appendix B; a rating of "Low" for any back-end-monitor item during initial or periodic testing is an immediate evaluation failure (SPoC-Test v1.1 App B p.80; SPoC-Sec v1.1 B1 guidance).
- CPoC: the same qualitative rule; a "Low" operational quality of the back-end monitoring system fails the evaluation immediately (CPoC v1.0 App B p.140).
- MPoC: a requirement passes only if the most feasible attack cannot be costed for less than 25 points (MPoC v1.1 App B p.211-236).

**Reconciliation note (C14):** SPoC/CPoC value is qualitative: "any Low monitor rating is an immediate fail" (SPoC-Test v1.1 App B; CPoC v1.0 App B). MPoC value is quantitative: "passes only at at least 25 points" (MPoC v1.1 App B). Decision: retain each standard's own threshold, labelled by standard, and cross-reference; do not normalize to a single number, because the MPoC point scale and the SPoC/CPoC Low/Medium/High scale are not numerically interchangeable.

## Assessment-recency windows for leveraged evidence

- Leveraged PCI DSS evidence for a 3DS assessment must be "In Place" through a PCI DSS assessment performed no more than 12 months prior to the 3DS assessment (3DS-Core v1.0 App B p.61-65).
- The PCI DSS AoC covering a SPoC back-end must be signed by a QSA within the last 12 months (SPoC-Test v1.1 req TE1.4 p.71).
- Reliance on a Secure SLC listing requires a full Secure SLC assessment within the previous 36 months; if the most recent full assessment was more than 12 months ago, an annual attestation within the previous 12 months is also required (MPoC v1.1 App D p.240).

**Reconciliation note (C15):** For leveraging a PCI DSS assessment or AoC as current evidence, the window is "12 months" (3DS-Core v1.0 App B; SPoC-Test v1.1 req TE1.4). For reliance on a Secure SLC program listing the window is "36 months plus an annual attestation if older than 12 months" (MPoC v1.1 App D). Decision: treat as legitimate variance by evidence type - a 12-month window for leveraged DSS/AoC evidence, and a 36-month-plus-annual-attestation window for Secure SLC listing reliance - and flag the 12-versus-36 gap, because a reader could mistakenly apply the 36-month SLC window to a DSS assessment.

## Re-assessment triggers and remediation

Software, SDKs and solutions must undergo a new evaluation on significant change; 3DS SDKs specifically require a new EMVCo functional assessment and a new PCI 3DS SDK security assessment for each new operating system and each major version supported (3DS-SDK v1.1 p.12; SSS-SOC v2.0 Module D).

Exploitable vulnerabilities found in penetration testing must be corrected per the risk in question and the penetration test repeated to verify the fix (DSS v4.0.1 req 11.4.4; CPoC v1.0 App A req A.3.6; SPoC-Sec v1.1 A6; MPoC v1.1 req 4A-3.x).

## RNG statistical test configuration (prescriptive)

Where RNG output is tested, use the NIST STS tool version 2.1.2 or later (or a mathematical equivalent), obtain a sample of 2^30 bits from the vendor, and apply the fixed Table-11 parameters (bit-stream length n = 1,000,000; sample size M = 1,073; and the remaining fixed values) (CPoC v1.0 App F; MPoC v1.1 App F; SPoC-Test v1.1 App E).

## Contributing standards

- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
