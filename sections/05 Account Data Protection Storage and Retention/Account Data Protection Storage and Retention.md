---
type: Section
title: Account Data Protection, Storage and Retention
description: Canonical rules for defining, minimizing, protecting, storing, and retiring cardholder data and sensitive authentication data across the PCI corpus.
resource: ""
tags: [pci, account-data, retention, storage]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "05 Account Data Protection, Storage and Retention"
standards: [PCI DSS v4.0.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI 3DS Core Security Standard v1.0, PCI 3DS Data Matrix v1.2, PCI 3DS SDK Security Standard v1.1, PCI P2PE Standard v3.2, PCI Mobile Payments on COTS v1.1, PCI Contactless Payments on COTS v1.0, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI PTS POI Security Requirements v7.0, PCI PIN Security Requirements v3.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Token Service Provider Security Requirements v1.0, PCI Secure SLC Standard v1.1]
source_ref: ""
---

# Account Data Protection, Storage and Retention

This section states the canonical rules for what counts as account data, how its storage and retention are minimized, how sensitive authentication data (SAD) is treated after authorization, and how stored primary account numbers (PANs) are rendered unreadable and masked. Rules that are genuinely scoped to a device class or entity type (issuer, card production, 3DS, COTS/mobile) are kept as labelled variances rather than collapsed. All statements are traceable to their source documents.

## Definition of account data

Account data comprises cardholder data (CHD) and sensitive authentication data (SAD). CHD is the PAN, cardholder name, expiration date, and service code; SAD is full track / chip-equivalent data, the card verification code, and the PIN / PIN block. The PAN is the defining factor for CHD (DSS v4.0.1 req 3 front matter; SSS-SAI v1.0 Table 6; 3DS-SDK v1.1 Table 2; CP-Log v3.0.1 req 3.1).

A sensitive-data classification model (confidentiality; integrity; integrity plus authentication, or an equivalent secret / confidential scheme) underpins the protection level applied to each account-data asset (SSS-SAI v1.0 Table 1 and Tables 3-5; SPoC-Sec v1.1 asset definitions; CP-Log v3.0.1 req 3.1 classifications).

## Storage minimization and retention

Storage of account data is minimized: it is collected and retained only where necessary and only for as long as necessary, governed by a documented retention-and-disposal policy that sets a specific retention period supported by a documented business, legal, or regulatory justification, and account data is securely deleted (rendered irretrievable) when no longer needed (DSS v4.0.1 req 3.2.1; SSS v2.0 req 2-1.3 and req A1-1 / A1-2; SSS-SAI v1.0 Table 7; 3DS-Core v1.0 req 5.1.1-5.1.2; 3DS-SDK v1.1 req 2.1-2.2; SLC v1.1 req 7.2; CPoC v1.0 req 2.8.6; MPoC v1.1 req 1D-1.6).

A process verifies at least once every three months (that is, quarterly) that data stored past its retention period has been securely deleted (DSS v4.0.1 req 3.2.1; CP-Log v3.0.1 req 3.5e).

**Reconciliation note (C6):** DSS v4.0.1 req 3.2.1 requires "a specific retention period" set by the entity with documented business justification and fixes no numeric cap. CP-Log v3.0.1 req 3.5b fixes hard limits for the card-production context: cardholder data is deleted within 30 days of the date the card file is personalized unless the issuer has authorized longer retention in writing; any issuer-authorized retention does not exceed six months from the date the card is personalized; and each issuer authorization to retain cardholder data is valid for no longer than two years. Decision: treat as legitimate variance by scope (card production IS in scope; keep both retention values by scope). Apply the DSS entity-defined-period rule as the general baseline, and apply the CP-Log 30-day / six-month-cap / two-year-authorization rule as the binding retention ceiling whenever the entity performs card production or cloud-based provisioning. Both values are surfaced side by side below and are not merged.

### Scope: general (any entity storing CHD)

The retention period for stored CHD is defined by the entity and supported by a documented business, legal, or regulatory justification; no fixed numeric cap applies (DSS v4.0.1 req 3.2.1).

### Scope: card production and provisioning

Cardholder data is deleted within 30 days of the date the card file is personalized unless the issuer has authorized longer retention in writing; any authorized retention does not exceed six months from the date the card is personalized; and each issuer authorization to retain cardholder data is valid for no longer than two years (CP-Log v3.0.1 req 3.5b).

## Sensitive authentication data after authorization

SAD is not stored after authorization, even if encrypted, and even where no PAN is present; all received SAD is rendered unrecoverable on completion of the authorization process, and full track contents, card verification codes, and PIN / PIN blocks are not stored post-authorization (DSS v4.0.1 req 3.3.1-3.3.1.3; SSS-SAI v1.0 Table 7 and footnotes 5-6; SSS v2.0 req A1-1; 3DS-SDK v1.1 Table 2).

Any SAD stored electronically prior to completion of authorization is encrypted using strong cryptography (DSS v4.0.1 req 3.3.2; SSS-SAI v1.0 Table 7).

### Scope: issuer / issuing service

Entities that issue payment cards or that perform or support issuing services may store SAD only where there is a legitimate issuing business need, with the data secured and encrypted using strong cryptography (DSS v4.0.1 req 3.3.2-3.3.3; SSS-SAI v1.0 footnotes 5-6).

## Rendering PAN unreadable and PAN masking

Stored PAN is rendered unreadable anywhere it is stored by one of: a keyed cryptographic hash of the entire PAN, truncation, index tokens, or strong cryptography with associated key management; where a hashed version and a truncated version of the same PAN coexist, controls prevent correlation of the two to reconstruct the original PAN (DSS v4.0.1 req 3.5.1-3.5.1.3; SSS-SAI v1.0 Table 7; SSS v2.0 req A1-2). Device-generated surrogate PANs must not permit determination of the original PAN and use a keyed-hash function where hashing is used (POI v7.0 req B24).

When displayed, PAN is masked to a maximum of the first six and last four digits, with fuller display only for personnel with a documented legitimate business need (DSS v4.0.1 req 3.4.1; CP-Log v3.0.1 req 3.3g; POI v7.0 glossary; CPoC v1.0 req 2.8.7; MPoC v1.1 req 1D-1.4; SPoC-Test v1.1 req B11).

### Scope: mobile / COTS correlatable data

Correlatable customer data (for example the email and phone supplied for virtual receipts) is shown in clear only during initial entry for error correction, thereafter masked, and is not cached in the COTS operating system (SPoC-Sec v1.1 req 2.1.8; SPoC-Test v1.1 req B11; CPoC v1.0 req 1.6).

## 3DS scope

3DS transaction data is temporarily stored, and retained in logs, only until transaction authorization and clearing are complete, and it must not be retained beyond the point at which a transaction ends before authorization (3DS-DM v1.2 Table 1 footnote 1; 3DS-Core v1.0 req 5.1.2; 3DS-SDK v1.1 req 2.2).

Storage of 3DS sensitive data is limited to the elements permitted by the PCI 3DS Data Matrix; non-permitted elements must not be written to any persistent media for any period or reason, though presence in volatile memory is permitted as needed, and permitted stored elements are protected with strong cryptography (3DS-Core v1.0 req 5.4.1-5.4.2; 3DS-DM v1.2 scope statements and Tables 1-3; 3DS-SDK v1.1 Table 2 and req 2.1).

## COTS and mobile-acceptance scope

The acceptance application does not store account data in persistent storage; any account data is held temporarily only and erased after the transaction, and cleartext account data is never returned to, exposed in, or required within the COTS rich execution environment (CPoC v1.0 req 2.8.6; MPoC v1.1 req 1D-1.3 and 1D-1.6; SPoC-Test v1.1 req B3; SPoC-Sec v1.1 req 2.1.5).

Account data is encrypted at the earliest possible point of capture and is decrypted only within a secure back-end payment-processing environment (the SRED / P2PE model); cleartext account data is not released to general application or third-party environments, including via whitelists (MPoC v1.1 req 1D-1.2; CPoC v1.0 req 4.1.1; SPoC-Sec v1.1 req 5.1.1; P2PE v3.2 req 3A-1.2.1; POI v7.0 req A10, A11, B23; SPoC-MSR v1.1 req 1.1-1.2).

## Access to stored account data

Logical access to cleartext CHD, payment tokens, and token data at rest is restricted to individuals with a legitimate business need and is reviewed at least once every six months (DSS v4.0.1 req 7.2.x; TSP v1.0 req 4.1.1-4.1.2; CP-Log v3.0.1 req 3.3d-f). See also section 15 (access control and authentication).

## PIN and PIN block in logs

PIN and PIN block are not retained in transaction journals or logs; an encrypted PIN block, if it would be logged, is masked or deleted before logging, and PINs exist only for the duration of a single transaction, except within a store-and-forward transaction where the PIN persists for the minimum time necessary (PIN v3.1 req 4 and req 4-1; DSS v4.0.1 req 3.3.1.3; CP-Log v3.0.1 req 9.1q-r). See also section 04 (PIN protection and processing).

## Contributing standards

- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
