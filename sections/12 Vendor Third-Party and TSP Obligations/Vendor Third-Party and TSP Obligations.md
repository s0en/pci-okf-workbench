---
type: Section
title: Vendor, Third-Party and TSP Obligations
description: Obligations for entities that use, engage, or act as vendors, third-party service providers, or token service providers across the PCI corpus.
resource: ""
tags: [pci, third-party, vendor, tsp]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "12 Vendor, Third-Party and TSP Obligations"
standards: [PCI DSS v4.0.1, PCI 3DS Core Security Standard v1.0, PCI 3DS SDK Security Standard v1.1, PCI P2PE Standard v3.2, PCI Secure SLC Standard v1.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Token Service Provider Security Requirements v1.0, PCI PTS HSM Security Requirements v5.0, PCI PTS POI Security Requirements v7.0, PCI PIN Security Requirements v3.1, PCI Card Production Physical Security Requirements v3.0.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI SPoC Test Requirements v1.1]
source_ref: ""
---

# Vendor, Third-Party and TSP Obligations

This section reconciles the obligations that apply when an entity uses, engages, or is itself a vendor, third-party service provider (TPSP), or token service provider (TSP). It covers only clauses whose primary intent is a third-party obligation; clauses whose real home is key lifecycle, physical/tamper, attestation, or secure SDLC content are reconciled in those sections. The unifying principle is that outsourcing a function never outsources accountability.

## Core obligations for any entity that uses third parties

- An entity remains ultimately responsible for the security of the account data, 3DS data, or payment tokens it is accountable for, even where a function is outsourced; outsourcing does not transfer that responsibility (3DS-Core v1.0 p.11; SLC v1.1 req 1.1; SSS v2.0 p.5; TSP v1.0 req 8.1.1).
- The entity maintains a current list of all third-party service providers (TPSPs) with which account data is shared or that could impact the security of account data (DSS v4.0.1 req 12.8.1; 3DS-SDK v1.1 req 2.3 / T.2.3.1). Card production adds registration mechanics: an approved-supplier/agent list and an external-service-provider (ESP) list (CP-Phy v3.0.1 req 1.5.1, req 1.4.1).
- The entity performs due diligence before engaging a third party (DSS v4.0.1 req 12.8.3; 3DS-Core v1.0 req 2.4.2).
- A written agreement is maintained with each third party in which the third party acknowledges its responsibility for the security of the data it possesses, stores, processes, or transmits, or could otherwise affect; the agreement is signed before access is granted (DSS v4.0.1 req 12.8.2; 3DS-Core v1.0 req 2.4.5; P2PE v3.2 req 3B-1.1; CP-Log v3.0.1 req 3.3h).
- Responsibilities are clearly split and documented per requirement between the entity, each third party, and any shared responsibilities (a responsibility matrix) (DSS v4.0.1 req 12.8.5; 3DS-Core v1.0 req 2.4.3).
- The entity operates a program to monitor each third party's compliance status at least once every 12 months, or more frequently where risk warrants (DSS v4.0.1 req 12.8.4; 3DS-Core v1.0 req 2.4.4).

**Reconciliation note (C16):** DSS v4.0.1 req 12.8.4 fixes the review at "at least once every 12 months"; 3DS-Core v1.0 req 2.4.4 requires the entity to "periodically" verify compliance, with the frequency left entity-defined but risk-supported (3DS-Core v1.0 p.12). Decision: adopt the DSS 12-month interval as the minimum baseline, and permit a shorter interval where the entity's risk analysis requires it. Rationale: the prescriptive floor is the safer common denominator and does not violate the objective-based rule.

- Third-party logical and remote access is identified, controlled, monitored, and enabled only when needed and disabled when not in use (DSS v4.0.1 req 8.2.7, req 12.8; 3DS-Core v1.0 req 5.2.5; CPoC v1.0 req A.4.6; SPoC-Sec v1.1 req A.4.6).

## Scope: entity is itself a service provider

- Provide written agreements to customers acknowledging the provider's responsibility for the security of account data it handles or could impact (DSS v4.0.1 req 12.9.1).
- On customer request, supply PCI DSS compliance-status and responsibility-matrix information sufficient for the customer to meet its own req 12.8 monitoring duty (DSS v4.0.1 req 12.9.2; P2PE v3.2 req 4B-1.6 requires the decryption environment to hold a QSA PCI DSS assessment within the previous 12 months; P2PE v3.2 req 4E-1.1 component-provider annual reporting; P2PE v3.2 req 3B-1.1 proof of compliance).

## Scope: hardware vendor and manufacturer supply chain

- Device vendors and manufacturers maintain a documented chain of custody and transfer of accountability for each device from manufacture through reseller or intermediary to the initial-key-loading facility and initial deployment; absent explicit agreements the device vendor remains responsible; each device carries a unique visible identifier and the vendor keeps an operational-management manual recording the device's full life cycle (HSM v5.0 H1-H8; POI v7.0 F1-F8; PIN v3.1 req 29-2; SPoC-MSR v1.1 MSR M).

## Scope: software, SDK, and solution vendor

- The vendor cooperates fully with the assessing laboratory or assessor, providing all un-obfuscated and obfuscated source code and a test platform with full accessibility; evidence supplied solely by the vendor without laboratory testing may cause the report to be rejected; where a party relies on another party's testing, that tester must first be verified as qualified or Secure-SLC-qualified (CPoC v1.0 p.25-26; SPoC-Sec v1.1 req 4.3.10; SPoC-Test v1.1 p.10-11; SSS v2.0 p.5; 3DS-SDK v1.1 p.11; SLC v1.1 p.9; SSS-SOC v2.0 assessment sections).
- The vendor maintains bi-directional channels for stakeholders to report and receive security-issue information, notifies stakeholders of security updates in a timely manner (vendor-initiated, not pull-only), provides release-note change summaries, and issues mitigation instructions where a timely fix is not available (SLC v1.1 req 9.1-9.3, req 10.1; 3DS-SDK v1.1 req 5.1-5.3; HSM v5.0 G11; POI v7.0 E12).
- The provider gives merchants and integrators guidance defining their security responsibilities via the appropriate program artifact - a merchant user manual (CPoC v1.0 req 1.9.1-1.9.3), a communication plan (MPoC v1.1 req 5A-1.3, req 5A-2.1), the P2PE Instruction Manual (P2PE v3.2 req 3C-1.1, reviewed at least annually per req 3C-1.2), or the security policy in the app EULA (SPoC-Test v1.1 TB14) - reviewed at least annually and on change.
- Where an SDK or software uses third-party services or components, it does so only where documented and justified, keeps an inventory of them, and manages their vulnerabilities (3DS-SDK v1.1 req 2.3, T.2.3.1, T.2.3.3; SSS v2.0 req 1-3.1 third-party elements in the bill of materials).

## Scope: card production (legitimate variance)

- External Service Providers (ESPs) and vendor's agents are managed: ESP employers meet the vendor's personnel-screening requirements, a pre-approved third-party access list is provided to reception and guards, ESPs are escorted at all times in high-security areas, and ESPs servicing high-security-area equipment carry adequate liability insurance; agents are registered with the VPA before any card-related business and may not possess cards, card components, or personalization data (CP-Phy v3.0.1 req 1.4.1, req 1.5.1).
- The vendor is liable for unexplained loss, theft, deterioration, or destruction of card products or components in its facility and must carry liability insurance covering these risks (CP-Phy v3.0.1 p.2, req 1.2.1.1b, req 1.4.1e). This insurance and liability obligation is unique to card production and has no analogue in the other standards; it is preserved as a scoped rule (legitimate variance), not a conflict.
- Personnel and agent changes affecting security, and known or suspected compromises, are notified to the VPA (card production: CP-Phy v3.0.1 req 1.1.7, req 1.5.1; CP-Log v3.0.1 req 7.13h within 24 hours) or to the payment brands and affected parties (P2PE v3.2 req 3A-3.4). Recipients and triggers differ by program and both survive (legitimate variance).

## Contributing standards

- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
