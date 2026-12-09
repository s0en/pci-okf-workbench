---
type: Section
title: PIN Protection and Processing
description: How cardholder PINs must be captured, encrypted, translated, transmitted, stored, printed and distributed across attended devices, software-on-COTS acceptance, HSMs, and issuer card production.
resource: ""
tags: [pci, pin, encryption, cots]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "04 PIN Protection and Processing"
standards: [PCI PIN Security Requirements v3.1, PCI PTS POI Security Requirements v7.0, PCI PTS HSM Security Requirements v5.0, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI Contactless Payments on COTS v1.0, PCI Card Production Logical Security Requirements v3.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI DSS v4.0.1, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI 3DS Data Matrix v1.2]
source_ref: ""
---

# PIN Protection and Processing

Cardholder PINs must be handled only inside secure cryptographic hardware, encrypted with approved strength, never stored or displayed in the clear, and confined to standard PIN-block formats. PIN Security Requirements v3.1 is the authoritative source; device standards (POI, HSM), software-on-COTS acceptance standards (MPoC, SPoC, CPoC), issuer card-production standards (CP-Log, CP-Phy), and data-scope standards (DSS, SSS-SAI, 3DS-DM) add scoped facets that are reconciled here. This section contains no cross-standard conflicts; the one near-conflict, the legacy EPP/PED RSA-1024 key size, is kept as a labelled device-class variance.

## Core PIN-processing rules (all environments)

- All cardholder PINs must be processed only in equipment conforming to Secure Cryptographic Device (SCD) requirements, and a cleartext PIN must never appear outside an SCD (PIN v3.1 req 1). SCDs must be PCI PTS approved (EPP, PED, SCRP, UPT, or HSM) or FIPS 140-2/140-3 Level 3 or higher (PIN v3.1 req 1, 1-3).
- Online PINs must be encrypted using an approved technique meeting or exceeding TDEA double-length key strength, or AES; offline IC-card PINs are handled per EMV Book 2 and ISO 9564 (PIN v3.1 req 2, 2-3). Algorithm and key-size floors are reconciled in section 03.
- Online interchange PINs must use only ISO 9564-1 PIN-block formats 0, 1, 3, or 4; format 2 is used only for the IC-reader-to-IC-card leg (PIN v3.1 req 3). Standard formats must not be translated to non-standard formats; format 1 may translate to 0, 3, or 4 but never back to 1; the PAN must not change during translation between PAN-bearing formats (PIN v3.1 req 3-3).
- PINs must not be stored except as part of a store-and-forward transaction, and then only for the minimum time necessary; encrypted PIN blocks must not be retained in transaction journals or logs and must be masked or deleted before logging (PIN v3.1 req 4, 4-1; POI v7.0 B4). The PIN and PIN block are Sensitive Authentication Data and must not be stored after authorization even when encrypted, except as permitted for issuers (DSS req 3.3.1; SSS-SAI Table 7; 3DS-DM matrix).
- The PIN must not be displayed during entry; the device shows only non-significant symbols and provides no per-digit visual, audible, or haptic signal (POI v7.0 B3; SPoC-Sec v1.1 req 2.4.4, 2.4.6; MPoC v1.1 req 1E-1.3, 1E-1.4).
- Acquiring HSMs must not output cleartext PINs, must not support PIN-change functionality, and must perform non-ISO PIN-block translation only under a documented, approved business need (PIN v3.1 req 29-4.2; HSM v5.0 B12, B13).
- The KDH private key used for remote key distribution to POIs expires every five years unless another mechanism prevents use of a compromised KDH private key (PIN v3.1 req 22-5).

## Scope: attended PCI PTS POI devices

- The device protects the PIN during transmission between the PIN-entry device and the ICC reader, enciphered per ISO 9564 or via an authenticated IC-card encipherment key depending on integration and CVM (POI v7.0 B21). This is the device-internal PIN-to-ICC-reader leg complementing the interchange formats above (PIN v3.1 req 3).
- Integration of approved components must not lower the PIN-protection level; the terminal exposes only one payment-card PIN-acceptance interface and blocks PIN entry on other keyboard-like interfaces (POI v7.0 C1.1, C2.5).

## Scope: software-based PIN entry on COTS (SPoC and MPoC)

These clauses are facets of the same COTS software-PIN control set, merged from the MPoC PIN-CVM module, the SPoC security module, and the SPoC test requirements.

- PIN values, digits, and touch locations must never leave the PIN-CVM / MPoC software until formed into a fully encrypted ISO format 4 PIN block, with the PAN supplied by the SCRP as a secure PAN token (SPoC-Sec v1.1 req 2.5.7; SPoC-Test v1.1 B13.2; MPoC v1.1 req 1E-1.5).
- TDES for customer-PIN encryption is permitted only on the SCRP and is the sole TDES exception (SPoC-Sec v1.1 req 2.5.7; SPoC-Test v1.1 B13.1).
- PIN entry is permitted only for EMV chip transactions (contact or contactless) processed online; magnetic-stripe PIN entry is not permitted (SPoC-Sec v1.1 req 2.4.3; MPoC v1.1 req 1E-1.2).
- Attestation must succeed before PIN entry; overlay, screen-share, focus-steal, screen-capture, sensor activation, or non-full-screen states must terminate the transaction and delete all collected PIN data (MPoC v1.1 req 1E-1.6, 1E-1.7; SPoC-Sec v1.1 req 2.4.2; SPoC-Test v1.1 B10.3).
- The PIN-entry keypad must be rendered by the application, not the OS keyboard, and the PIN must be fully masked with no per-digit correlation signal (SPoC-Sec v1.1 req 2.4.4, 2.4.5, 2.4.6).
- PIN-related data (PIN, touch locations, PIN block, PIN key) must not be stored persistently and must be erased when no longer required; buffers clear on transaction end, timeout, tamper, or loss of focus (MPoC v1.1 req 1E-1.8; SPoC-Sec v1.1 req 2.1.10).
- Offline PIN verification is permitted only through a PCI PTS POI device approved for that purpose; neither software solution performs offline PIN verification in software (MPoC v1.1 req 1E-1.9; SPoC-Sec v1.1 req 2.4.3 note).

### Scope: white-box PIN-key change frequency

Both values below are kept as a legitimate variance; the mechanisms and scopes differ.

- Where white-box cryptography is used, the white-box PIN keys must be changed at least monthly (SPoC-Sec v1.1 req 2.5.6).
- Where PIN-block keys are exposed in the COTS rich execution environment (REE), they must be unique per transaction (MPoC v1.1 req 1E-1.5).

### Scope: MSR-equipped solutions

- Where an MSR (magnetic-stripe reader) path is used in the solution, software-based PIN entry must be suppressed and must not be prompted for or accepted on that path (SPoC-MSR v1.1 req 2.2; MPoC v1.1 req 1E-1.2).

### Scope: offline payment acceptance (solution-type variance)

The offline PIN-verification rule above is identical in both standards. The two solutions differ only on whether offline PAYMENT transactions are allowed; both values are kept, scoped by solution type.

- MPoC solutions may permit offline payment transactions for up to 48 hours (MPoC v1.1 req 1F-1.2).
- SPoC solutions prohibit offline payment; they are online-only (SPoC-Sec v1.1 scope).

## Scope: contactless-on-COTS (CPoC)

- The CPoC application must not support PIN or customer-biometric entry on the merchant COTS device; CPoC is contactless acceptance with no CVM PIN (CPoC v1.0 req 2.5.12).

## Scope: issuer PIN distribution (CP-Log)

- The PIN distribution system (PDS) must run on a dedicated, firewall-isolated computer that performs no other function and does not communicate with any system holding the associated cardholder data; sessions terminate once the PIN is sent (CP-Log v3.0.1 req 9.1a-c).
- PIN and authentication values must be encrypted in transmission and storage per approved key sizes; the PIN is decrypted only immediately before the final distribution channel and is never associable with the account within the PDS (CP-Log v3.0.1 req 9.1d, 9.1n-p).
- The number of attempts to obtain a PIN must be limited, with the vendor alerted when the limit is exceeded; the ID value, PIN, and auth value must not be logged and must be deleted immediately after confirmed delivery, or after an issuer-defined period if undelivered (CP-Log v3.0.1 req 9.1m, 9.1q-r).

## Scope: card-production PIN printing (CP-Phy, CP-Log)

- PIN printing must run on a dedicated network (its own firewall or standalone) or on a PIN printer directly attached to the decrypting HSM; cleartext PINs must never be available on any system on the personalization network (CP-Log v3.0.1 req 5.1i; CP-Phy v3.0.1 req 5.5, 5.6).
- Cleartext PINs must exist only for the minimum time needed for printing, must be deleted immediately after printing with a secure erasure tool, and must be concealed in tamper-evident packaging immediately after printing (CP-Phy v3.0.1 req 5.8, 5.9, 5.10). The HSM and printer operate under dual control (CP-Phy v3.0.1 req 5.11).
- PIN mailers and cards must be dispatched separately, a minimum of two days apart, except non-personalized prepaid per the card-production physical Section 5 or with officer-signed issuer approval for emergency replacement (CP-Phy v3.0.1 req 4.5c, 4.5.1.1a).

## Scope: asymmetric key size for PIN-related key transport

This is a device-class variance, not a conflict: the 1024-bit value applies only to the legacy EPP/PED device class, while 2048 applies to all other device classes covered here.

### Scope: CAs, SCRP and KDH devices

- Root and subordinate CAs, SCRP devices, and KDH devices must use RSA 2048 bits or equivalent (PIN v3.1 req 22-5; CP-Log v3.0.1 Annex A). A key-encrypting key must be at least as strong as the key it protects (DSS req 3.6.1).

### Scope: legacy EPP and PED devices

- EPP and PED devices retain RSA 1024 bits (PIN v3.1 req 22-5).

**Legitimate-variance note (EPP/PED RSA-1024, near-conflict):** PIN v3.1 req 22-5 sets "EPP/PED devices RSA 1024 bits" while the same requirement, the general Annex C floor, and CP-Log Annex A set "RSA 2048 bits" for CAs, SCRP, and KDH, and DSS requires a KEK at least as strong as the key it protects. Because the 1024-bit value applies only to the legacy EPP/PED device class and 2048 applies elsewhere, this is a legitimate device-class variance rather than a same-scope conflict. Decision: keep both, labelled by device class, as accepted by the owner. Note for human confirmation that 1024-bit RSA is below the current general 2048 minimum.

## Contributing standards

- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
