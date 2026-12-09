---
type: Section
title: Secure Software Lifecycle
description: Lifecycle-process controls for secure design, development, code review, change management, versioning, release integrity, secure update delivery, and vulnerability management across vendor software and device-firmware manufacturing.
resource: ""
tags: [pci, secure-sdlc, vulnerability-management, change-control]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "08 Secure Software Lifecycle"
standards: [PCI Secure SLC Standard v1.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Mobile Payments on COTS v1.1, PCI Contactless Payments on COTS v1.0, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI DSS v4.0.1, PCI 3DS Core Security Standard v1.0, PCI 3DS SDK Security Standard v1.1, PCI P2PE Standard v3.2, PCI Card Production Logical Security Requirements v3.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI PTS POI Security Requirements v7.0, PCI PTS HSM Security Requirements v5.0, PCI Token Service Provider Security Requirements v1.0]
source_ref: ""
---

# Secure Software Lifecycle

This section reconciles the lifecycle-process controls that govern how payment software is designed, built, reviewed, changed, versioned, released, and maintained, across both vendor software development and PTS device-firmware manufacture. Product-level runtime behaviour lives in section 09, key-management values in section 02, algorithm strengths in section 03, and logging/incident handling in section 13; where a clause is dual-tagged, only its lifecycle-process facet is reconciled here.

## Governance and people

Overall responsibility for the security of a vendor's software products is formally assigned by senior leadership, cascaded to defined roles across the entire software lifecycle, and reported to senior leadership at least annually (SLC v1.1 req 1.1-1.2; SSS v2.0 front matter; MPoC v1.1 App.D D.1.1.1; DSS v4.0.1 req 6 Secure-SLC ref; 3DS-Core v1.0 req P2-2.1.2).

A company-wide software security policy and strategy is defined, approved by senior leadership, covers every control objective of the lifecycle, and is reviewed at least annually and updated as needed (SLC v1.1 req 2.1-2.6). SLC-type lifecycle requirements removed from the Secure Software Standard are governed here, not in the product standard (SSS-SOC p.2).

Software development personnel maintain current software-security skills for their role, reviewed at least annually, which equals at least once every 12 months, and all developers hold at least a basic understanding of software-security concepts (SLC v1.1 req 1.3; DSS v4.0.1 req 6.2.2; MPoC v1.1 App.D D.1.1.3 and A.5.3.2; SPoC-Test v1.1 A5; CPoC v1.0 req 1.8.1).

## Secure design and threat modelling

Software is designed using secure-coding practices aligned to industry references (OWASP, SANS CWE Top 25, CERT Secure Coding) and engineered to prevent or mitigate common attack classes such as injection, insecure crypto, insecure communications, insecure storage, business-logic abuse, and buffer overflows (DSS v4.0.1 req 6.2.1/6.2.4; P2PE v3.2 req 2B-1.4; CP-Log v3.0.1 req 5.6.1; CP-Phy v3.0.1 req C.6; 3DS-Core v1.0 P1-3 guidance; SLC v1.1 req 3.3).

Threats to the software and weaknesses in its design are continuously identified, assessed, and mitigated across the entire code base including all third-party, open-source, and shared components; residual-risk decisions are recorded, justified, and approved by personnel independent of the developers (SLC v1.1 req 3.1-3.4 and req 4.1 "objective personnel"; SSS v2.0 req 10-1/10-2; 3DS-SDK v1.1 req 4.1-4.2 and p.41 guidance; P2PE v3.2 req 2B-1.4.2/2B-1.2.1).

## Security testing and code review

Security testing (static and dynamic analysis, software-composition analysis, and penetration testing) is performed throughout the lifecycle, including after release, by authorized and objective personnel; all test/debug code, hard-coded keys, and test data are removed before production release (SLC v1.1 req 4.1; SSS v2.0 req 10-1; 3DS-SDK v1.1 req 4.3; DSS v4.0.1 req 6.2.3; P2PE v3.2 req 2B-1.1.2/2C-1.1; CP-Log v3.0.1 req 5.8a-b; CP-Phy v3.0.1 req C.6; SPoC-Test v1.1 A6).

A penetration test is performed before initial deployment and at least annually thereafter (SPoC-Test v1.1 A6; 3DS-Core v1.0 req 4.2.5; CPoC v1.0 req 1.7.5; CP-Phy v3.0.1 req C.5.10; MPoC v1.1 A.4.2.5).

Pre-release code and non-code configuration is reviewed by an individual other than the author who is competent in secure coding and code review (P2PE v3.2 req 2B-1.2/1.2.1; DSS v4.0.1 req 6.2.3; CP-Log v3.0.1 req 5.8; 3DS-SDK v1.1 req T.4.3.2).

## Vulnerability management

Newly discovered vulnerabilities are fixed in a timely, risk-ranked manner, decisions not to fix are approved and justified case-by-case, and previously resolved vulnerabilities are not reintroduced into production (SLC v1.1 req 4.2; 3DS-SDK v1.1 req 4.4/T.4.4.6; SSS v2.0 req 10-1). A vulnerability-detection process and secure disclosure are maintained beyond the last assessment, spanning both device-firmware and software facets of the same ongoing process (HSM v5.0 G11; POI v7.0 E10-E12; SLC v1.1 req 4.1-4.2; 3DS-SDK v1.1 req 4.4).

**Reconciliation note (C12):** DSS v4.0.1 req 6.3.3, 3DS-Core v1.0 req 4.2.7, and MPoC v1.1 A.4.2.7 require critical or high-severity remediation "within one month". CP-Log v3.0.1 req 5.3j and CP-Phy v3.0.1 App B.6 require critical Internet-facing patches "within 7 business days", otherwise a maximum of 30 business days with CISO / IT-security-manager / IT-director sign-off, with other security-relevant patches "within 30 days" (CP-Log v3.0.1 req 5.3g). P2PE v3.2 req 1B-3.3 and CPoC v1.0 require critical software updates "deployed to POI devices within 30 days of receipt". SLC v1.1 req 4.2, SSS v2.0, and 3DS-SDK v1.1 req T.4.4.2 leave the SLA vendor-defined and risk-based with no fixed number.
Decision: split by scope for genuinely distinct populations, keeping each value where scopes do not overlap - (a) vendor fix availability is risk-based with the most critical patched immediately, per the objective-based SLC/SSS/3DS-SDK standards; (b) enterprise and 3DS system patching is within one month for critical/high (DSS, 3DS-Core, MPoC); (c) card-production Internet-facing components are within 7 business days, maximum 30 business days with tri-role sign-off, and other patches within 30 days (CP-Log, CP-Phy); (d) merchant-deployed POI devices are within 30 days of receipt (P2PE, CPoC). The only genuine residual conflict is where an operator runs Internet-facing DSS/3DS systems inside a card-production facility, so scopes (b) one month and (c) 7 business days touch: adopt the stricter 7-business-day rule for Internet-facing critical patches and one month for all other critical/high, while recording the objective-based (a) as the vendor's own obligation.

## Change control and versioning

All changes to software are identified, assessed for security impact, authorized, tested in a non-production environment, and provided with rollback procedures; emergency changes follow the same control after the fact (DSS v4.0.1 req 6.5.1; SLC v1.1 req 5.1; 3DS-Core v1.0 req 3.3.1-3.3.5; P2PE v3.2 req 2B-1.3/1D-1.2; CP-Log v3.0.1 req 5.2; CP-Phy v3.0.1 req C.5.12; CPoC v1.0 req 1.7.8). The change inventory records the individual creator of the code and the individual authorizing each change (SLC v1.1 req 5.1); where applicable, transfer from test to production is signed off by both development and production staff under dual control (CP-Log v3.0.1 req 5.2c-h).

Pre-production environments are separated from production with duties segregated; live PANs are not used for testing or development; and test data and test accounts are removed before production (DSS v4.0.1 req 6.5.3-6.5.6; P2PE v3.2 req 2B-1.1.1/1.1.2; CP-Log v3.0.1 req 5.6.3d-e; CP-Phy v3.0.1 req C.6).

Every software version is uniquely identified and tracked with a documented, Program-conformant versioning methodology; wildcards, if used, are explicitly documented and applied only to non-security-impacting changes, with security-impacting version elements to the left of the first wildcard; the software exposes a mechanism to report its version (SLC v1.1 req 5.2; SSS v2.0 req 1-5/1-5.1 and 11-5; P2PE v3.2 req 2B-1.7 to 1.9; CPoC v1.0 req 1A-1.8; MPoC v1.1 req 1A-1.8).

## Software composition and provenance

The composition of the software is documented in a bill of materials with provenance, restricted to what is required for its function, and its third-party/open-source components are inventoried and monitored for known vulnerabilities with a defined patching strategy; unsupported dependencies are avoided or their risk demonstrably mitigated (SSS v2.0 req 1-2/1-3/1-4 and 10-1.1/10-2; SLC v1.1 req 3.2/3.2.b; HSM v5.0 G11 SBOM; DSS v4.0.1 req 6.3.1/6.3.2).

## Release integrity and secure update delivery

The integrity of all software code, including third-party components, is maintained across the lifecycle, and releases and updates are delivered in a manner that assures integrity via cryptographically signed executables and checksums verified before use and at installation/update (SLC v1.1 req 6.1-6.2; SSS v2.0 req 11-1/11-4; P2PE v3.2 req 2C-2.1; CPoC v1.0 req 2.6.8-2.6.9; SPoC-Sec v1.1 req 2.2.6).

The release-signing process runs under dual control using cryptographic keys secured within an approved device. Each channel names the device class approved for it; both values are kept as legitimate variance, not a value conflict.

### Scope: COTS payment-app channels

Release/update signing uses an HSM approved to at least FIPS 140-2 Level 3 (or FIPS 140-3 equivalent) or PCI HSM (CPoC v1.0 req 2.6.10; SPoC-Sec v1.1 req 2.2.7).

### Scope: PTS-POI application channels

Release/update signing uses an SCD or HMD under dual control (P2PE v3.2 req 2C-2.1.2).

## Stakeholder guidance and security communications

The vendor provides stakeholders with clear, current secure implementation, configuration, and operation guidance covering all components, platforms, configurable security options, installation, integration, update, removal, and version retrieval; the guidance is reviewed at least annually and updated whenever software or security-relevant options change (SLC v1.1 req 8.1-8.3; SSS v2.0 req 11-3; 3DS-SDK v1.1 req 5.1/5.3; CPoC v1.0 req 1.9; P2PE v3.2 req 2C-3.1; TSP v1.0 req 8.x).

The vendor maintains bi-directional security communication channels, including a confidential vulnerability-reporting mechanism (a plain shared inbox such as an unencrypted info@ address is non-compliant; a TLS-secured portal or strong-crypto email is acceptable), notifies stakeholders of security updates in a timely manner, issues mitigation instructions when a patch is not readily available, and supplies a release-note summary of the specific changes and their impact on any update (SLC v1.1 req 9.1-9.3/10.1; 3DS-SDK v1.1 req 4.4/5.2/T.4.4.4; SPoC-Test v1.1 TA6.5; CPoC v1.0 req 1.7.6; HSM v5.0 G11; MPoC v1.1 req 3B).

## Developer eligibility

Where a vendor does not itself hold a PCI Secure SLC qualification, the software it produces for a PoC solution must instead be developed under the standard's own Appendix D secure-software-lifecycle requirements; a Secure SLC listing relied upon requires a full assessment within the previous 36 months, with an annual attestation if the last full assessment was more than 12 months ago (MPoC v1.1 req 1A-1.1/2B-1.1 and App.D p.240; CPoC v1.0 req 1.8.1; SPoC-Sec v1.1 req 1.5.1; SPoC-Test v1.1 A5).

## Scope: device-firmware manufacturing (legitimate variance)

For PTS-POI devices and HSMs, the manufacturing lifecycle adds change-control procedures that trigger re-certification for any change to physical or functional security capability (pure error-only fixes exempt); firmware and firmware changes inspected and reviewed through a documented, auditable process and verified free of hidden or unauthorized functions; certified firmware stored to preclude unauthorized modification (dual control or standardized cryptographic authentication); and development-security documentation of the physical, procedural, and personnel measures protecting design integrity, made available so a key-loading or initial-deployment facility can verify component authenticity (POI v7.0 E1/E2/E3/E8/F4; HSM v5.0 G1/G2/G3/G8/H4). These are distinct in scope from the vendor software SDLC above and both survive.

## Scope: software-protected cryptography refresh (legitimate variance)

For COTS software (white-box) cryptographic protection only, cryptographic material and transformation tables are changed on a prescriptive cadence: the implementation is recompiled with new seeds/nonces at least monthly, and retired white-box key material is securely deleted no later than six months after the initial deployment of the app versions using it (CPoC v1.0 req 2.2.3-2.2.4; SPoC-Test v1.1 B4; SPoC-Sec v1.1 B4). This prescriptive cadence is scoped to COTS software-protection and does not apply to hardware-backed key management; the runtime facet belongs to section 09.

## Contributing standards

- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
