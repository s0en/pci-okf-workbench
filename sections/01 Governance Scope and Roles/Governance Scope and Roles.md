---
type: Section
title: Governance, Scope and Roles
description: How each PCI standard declares its own scope, why the standards do not supersede one another, and the shared rules for accountability, named security roles, review cadence, compensating controls, and assessment gates.
resource: ""
tags: [pci, governance, scope, roles]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "01 Governance, Scope and Roles"
standards: [PCI 3DS Core Security Standard v1.0, PCI 3DS Data Matrix v1.2, PCI 3DS SDK Security Standard v1.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI Contactless Payments on COTS v1.0, PCI DSS v4.0.1, PCI PTS HSM Security Requirements v5.0, PCI Mobile Payments on COTS v1.1, PCI P2PE Standard v3.2, PCI PIN Security Requirements v3.1, PCI PTS POI Security Requirements v7.0, PCI Secure SLC Standard v1.1, PCI SPoC MSR Annex v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Token Service Provider Security Requirements v1.0]
source_ref: ""
---

# Governance, Scope and Roles

This section is the umbrella governance layer that every PCI standard opens with. Each standard declares its own object of protection and boundary, none supersedes another, and the payment brands - not the standards - set and enforce the compliance mandate. Across the corpus the same governance rules recur: accountability cannot be outsourced, a named individual or role holds overall security responsibility under senior-leadership oversight, operational reviews run at least quarterly, undefined intervals must be justified by risk analysis, compensating controls must meet defined criteria, and each program has its own assessment gate.

## Scope and precedence

Each PCI standard governs a distinct, self-declared scope and does not supersede any other PCI standard; whether an entity must validate, and the enforcement of that validation, is set by the payment brands and their compliance programs, not by the standard itself (CPoC v1.0 p.6; MPoC v1.1 p.33; 3DS-Core v1.0 p.5; DSS v4.0.1 req 12).

Where a requirement conflicts with country, state, or local law, the law applies (CP-Phy v3.0.1 p.1; CP-Log v3.0.1).

### Per-scope objects of protection

The object of protection differs by standard. These are legitimate variance: each is kept, labelled by standard or environment, because the scopes do not overlap in a way that could conflict.

- 3DS: the 3DS Data Environment (3DE) and 3DS Data (3DS-Core v1.0 p.10; 3DS-DM v1.2 p.5); application-based EMV 3DS for the SDK (3DS-SDK v1.1 p.2).
- Card acceptance on COTS: the CPoC solution (CPoC v1.0 p.5-6); the SPoC solution and its Target of Evaluation (SPoC-Sec v1.1 p.19; SPoC-Test v1.1 p.8); the MPoC solution (MPoC v1.1 p.33-35).
- Data at rest and in transmission: the Cardholder Data Environment for DSS (DSS v4.0.1); the Tokenization Data Environment for a TSP (TSP v1.0 p.7); the P2PE solution end to end (P2PE v3.2 p.8).
- Devices and keys: PIN key-management across SCD/POI/HSM (PIN v3.1 p.4); POI device evaluation (POI v7.0 p.1-2); HSM device management up to the point of deployment (HSM v5.0 p.3).
- Facilities and software: the card-production facility (CP-Log v3.0.1; CP-Phy v3.0.1 p.1-2); the secure software lifecycle (SLC v1.1 p.6); and the software product (SSS v2.0; SSS-SAI v1.0 p.4-5; SSS-SOC).

## Accountability and responsibility

Ultimate responsibility for the security of the in-scope environment and data remains with the assessed entity and cannot be transferred by outsourcing. Where a third-party or service provider performs part of the scope, that provider must demonstrate compliance for the service it provides, either through its own assessment (producing AOC/ROC/ROV evidence) or by being included in the client's assessment (3DS-Core v1.0 p.11; DSS v4.0.1 req 12.8 and 12.9; SLC v1.1 p.9; TSP v1.0 req 1.1; P2PE v3.2 req 3D; CPoC v1.0 req 1.9; MPoC v1.1 req 5A).

### Named security-responsibility role

A named individual or role holds overall responsibility for security, with senior-leadership or board-level accountability. The role labels differ by standard but describe the same governance function and compose rather than contradict.

- Card production names an individual with overall security responsibility, plus a CISO, a backup CISO, and an IT Security Manager, with enforced separation of duties (CP-Phy v3.0.1 req 1.1.6; CP-Log v3.0.1 req 1.2).
- DSS assigns overall responsibility and accountability for information security to an individual or team, optionally formalized in a charter (DSS v4.0.1 req 12.1.1 and 12.4.1).
- Comparable named-owner requirements appear as a nominated individual (PIN v3.1 req 28-1), senior leadership under Control Objective 1 (SLC v1.1), roles defined in the security policy (HSM v5.0 C1), and a CISO/Security Manager under executive management (TSP v1.0 s. 8.3). SPoC, CPoC, and MPoC likewise assign security-governance personnel.

## Review cadence

Governance operational reviews are performed at least quarterly to verify that operational and business-as-usual procedures are being followed, by personnel assigned to security governance (CPoC v1.0 req 1.7.9; SPoC-Sec v1.1 req 3.7.3; MPoC v1.1 req 3B; TSP v1.0 req 8.3.3).

### Board reporting cadence (labelled variance)

Two distinct reporting cadences apply to different reporting objects and entity classes, and both are kept:

- Scope: card-production facility. The individual with overall security responsibility reports to the board or Senior Executive Committee on a regular basis, preferably monthly, with the frequency documented (CP-Phy v3.0.1 req 1.1.6h). "Preferably monthly" is a documented-frequency good practice, not a fixed minimum.
- Scope: DSS and TSP service-provider review. Executive management performs a quarterly review of the compliance program and business-as-usual procedures, with executive sign-off (DSS v4.0.1 req 12.4.1; TSP v1.0 req 8.3.3).

Because these govern different reporting objects (physical card-production board reporting versus DSS/TSP compliance-program review), the monthly good practice does not collide with the quarterly review.

### Risk-based frequency where no minimum is stated

Where a standard defines no minimum frequency for an activity, the entity may define the frequency, but it must be supported by the entity's security policy and risk-management strategy (3DS-Core v1.0 p.12; DSS v4.0.1 targeted risk analysis req 12.3.1). Objective-based standards (SSS v2.0; SLC v1.1) deliberately leave most quantitative thresholds vendor-defined and risk-based; this objective-based design is not a conflict with the prescriptive standards.

## Compensating controls

Compensating controls, where permitted, must meet the intent and rigor of the original requirement, provide a similar level of defense, be above and beyond other applicable PCI requirements, and be commensurate with the additional risk; the assessor must thoroughly evaluate and validate each one (3DS-Core v1.0 p.12-13; DSS v4.0.1 compensating-controls worksheet).

## Assessment gates

Program-specific assessment gates apply per standard and are kept as scoped variance, because each program has its own gating process against a distinct evaluation program:

- 3DS: an entity must complete EMVCo functional testing and receive an EMVCo Letter of Approval before the PCI 3DS assessment (3DS-Core v1.0 p.13).
- Devices: lab evaluation and PCI SSC listing are required (POI v7.0 p.1-2; HSM v5.0).
- Software: an assessor ROV/ROC is required (SSS v2.0; SLC v1.1 p.9).
- Acceptance solutions: SPoC, CPoC, and MPoC solutions are listed via the relevant Program Guide (SPoC-MSR v1.1; SPoC-Test v1.1).
- P2PE: a solution may not be partially assessed and cannot use "N/A" for omitted aspects (P2PE v3.2 p.8).

### Leveraging a PCI DSS assessment for 3DS baseline

A PCI DSS assessment may be leveraged to satisfy 3DS Part 1 baseline controls only if the 3DE is contained within a CDE with all 3DS components in scope, and the applicable PCI DSS requirements were confirmed "In Place" through a PCI DSS assessment performed no more than 12 months prior to the 3DS assessment; Part 2 requirements always apply regardless of PCI DSS (3DS-Core v1.0 Appendix B). This 12-month leverage window is stated only by 3DS-Core; there is no competing value in another standard.

## Contributing standards

- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
