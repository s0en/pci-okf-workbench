---
type: Section
title: Cryptographic Algorithms and Key Strengths
description: Approved cryptographic algorithms and the minimum and equivalent key sizes and strengths for symmetric, asymmetric, and hash functions, including the KEK-strength relationship.
resource: ""
tags: [pci, cryptography, key-strength, algorithms]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "03 Cryptographic Algorithms and Key Strengths"
standards: [PCI PIN Security Requirements v3.1, PCI P2PE Standard v3.2, PCI PTS HSM Security Requirements v5.0, PCI Token Service Provider Security Requirements v1.0, PCI Card Production Logical Security Requirements v3.0.1, PCI Mobile Payments on COTS v1.1, PCI Contactless Payments on COTS v1.0, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI DSS v4.0.1, PCI 3DS Core Security Standard v1.0, PCI 3DS Data Matrix v1.2, PCI 3DS SDK Security Standard v1.1, PCI Secure Software Standard v2.0, PCI PTS POI Security Requirements v7.0]
source_ref: ""
---

# Cryptographic Algorithms and Key Strengths

This section defines the approved cryptographic algorithm families and the minimum and equivalent key sizes and strengths required for symmetric ciphers, asymmetric key transport and signature, and hash functions across the PCI corpus. It also fixes the strength relationship between a key-encrypting key (KEK) and the keys it protects. A general 112-bit-security floor governs the POI, host, and key-transport family; a deliberately higher 128-bit-security floor is scoped to approved PCI PTS HSM hardware and token service providers. Where standards are objective-based rather than prescriptive, that difference is recorded as legitimate variance rather than as a conflict.

## Approved algorithms

Only the following algorithm families are approved: AES (symmetric encryption); TDEA/DEA (symmetric, subject to the migration and strength limits below); RSA/IFC, ECC (ECDSA, EdDSA, ECDH, ECMQV) and FFC (DSA, Diffie-Hellman, MQV) for asymmetric key transport, establishment and signature; and the SHA-2 / SHA-3 hash families (PIN v3.1 Annex C; P2PE v3.2 Annex C; HSM v5.0 Annex A; TSP v1.0 Annex A). MD4, MD5 and SHA-1 are inadequate; SHA-1 must not be used for digital signatures except a narrow ROM-boot exception (PIN v3.1 Annex C; P2PE v3.2 Annex C; CP-Log v3.0.1 Annex A; MPoC v1.1 App C; CPoC v1.0 App C; SPoC-Sec v1.1 App C).

Permitted signature schemes are DSA, RSA (PKCS1-v1.5 or PSS) and ECDSA (P2PE v3.2 Annex C; PIN v3.1; HSM v5.0 Annex A; TSP v1.0 Annex A).

## Minimum and equivalent key sizes

### Scope: general POI, host and key-transport (112-bit-security floor)

Applies to PIN, P2PE, CP-Log, MPoC, CPoC, and SPoC and their equivalents.

- Minimum key sizes: AES 128; RSA/IFC 2048; ECC 224; FFC (DSA/DH/MQV) 2048/224 (PIN v3.1 Annex C p.199; CP-Log v3.0.1 Annex A; MPoC v1.1 App C Table 7; CPoC v1.0 App C Table 7; SPoC-Sec v1.1 App C; SPoC-Test v1.1 App C).
- Diffie-Hellman parameters p at least 2048 bits and q at least 224 bits; ECDH curve at least as secure as P-224 (PIN v3.1 Annex C; CP-Log v3.0.1 Annex A; SPoC-Sec v1.1 App C).
- Equivalent strengths: 112-bit maps to RSA 2048 / ECC 224 / FFC 2048/224; 128-bit maps to RSA 3072 / ECC 256 / FFC 3072/256 / AES 128; 192-bit maps to RSA 7680 / ECC 384 / AES 192; 256-bit maps to RSA 15360 / ECC 512 / AES 256 (PIN v3.1 Annex C; P2PE v3.2 Annex C).
- Hash: SHA-2 / SHA-3 only, output at least 256 bits on POI version 3 and higher (PIN v3.1 Annex C; P2PE v3.2 Annex C).

The TDEA minimum for this scope is reconciled in the C4 note below.

Note on TDEA omission: SPoC-Sec App C, SPoC-Test App C, MPoC App C Table 7, and CPoC App C Table 7 deliberately omit a TDEA minimum from the table, which lists only RSA 2048 / ECC 224 / DSA 2048-224 / AES 128. This is a legitimate variance, not a contradicting number: these COTS standards constrain TDES separately (PIN via ISO 9564-2 TDES at least 112, and the MSR annex bans TDEA) (SPoC-Sec v1.1 App C; SPoC-Test v1.1 App C; MPoC v1.1 App C Table 7; CPoC v1.0 App C Table 7).

### Scope: approved HSM hardware and tokenization (128-bit-security floor)

LEGITIMATE-VARIANCE. Applies to PCI PTS HSM approved devices and TSP tokenization. The floor is deliberately higher and reflects a newer standard generation and a different device/entity class.

- Minimum key sizes: TDEA 168; AES 128; RSA 3072; ECC 256; DSA/DH 3072/256 (HSM v5.0 Annex A p.90; TSP v1.0 Annex A p.90).
- Diffie-Hellman parameters p at least 3072 bits and q at least 256 bits; ECDH curve at least as secure as P-256; TDEA should not be used in the DH/ECDH context (HSM v5.0 Annex A p.91; TSP v1.0 Annex A p.91).
- Hash: at least as many bits of security as the paired algorithm and never fewer than 128 bits; approved SHA-256 / SHA3-256 (128-bit) and SHA-512 / SHA3-512 (256-bit) (HSM v5.0 Annex A p.91-92; TSP v1.0 Annex A).

## Symmetric strength limits

- AES minimum key size is 128 bits, including HSM Master File Keys; triple-length TDEA is permitted only for existing or legacy implementations (PIN v3.1 req 12-5; P2PE v3.2 req 12-5).
- Non-PTS magnetic-stripe reader (MSR) account-data encryption must provide an effective key strength of at least 128 bits and must not use TDEA for security services (MPoC v1.1 App E req E.8.1; SPoC-MSR v1.1). LEGITIMATE-VARIANCE by MSR device class; this device-class hardening does not contradict the general annex, which still permits TDEA.

**Reconciliation note (C4):** PIN v3.1 Annex C (p.199) and CP-Log v3.0.1 Annex A state the TDEA/DEA minimum as a key size of 112 bits (double-length keys permitted), whereas P2PE v3.2 Annex C (p.242, req 8188) and MPoC v1.1 App E state the TDEA minimum as 168 bits (triple-length, giving 112-bit effective strength). Both describe the same symmetric minimum in the algorithm annex but differ because PIN expresses it as key size (112) while P2PE expresses the key size (168) that yields the same 112-bit effective strength. Decision: canonicalize as TDEA must be at least triple-length, key size 168 bits, giving 112-bit effective strength (the P2PE stricter reading, which avoids endorsing two-key TDEA), and record PIN's 112 as an effective-strength figure rather than a key-size floor.

## RSA minimums by role and device class

LEGITIMATE-VARIANCE by device class, applicability, and POI version.

### Scope: PIN

Certificate Authorities and KDHs minimum RSA 2048; POI / EPP / PED devices minimum RSA 1024 (legacy version 1 and version 2); SCRP devices minimum RSA 2048; any POI device version 3 or higher must use RSA at least 2048 with SHA-2 (PIN v3.1 req 22-5; PIN v3.1 req 10-1; PIN v3.1 Annex C). The RSA-1024 EPP/PED allowance is retained as a labelled legacy variance.

### Scope: P2PE

Root and subordinate CAs, KDHs, and POI devices all minimum RSA 2048; KDH key pairs expire every five years (P2PE v3.2 req 22-5). P2PE is SRED and hardware-decryption scoped and carries no legacy POI 1024 path.

Both survive because the device class, applicability, and POI version scope differ.

## Key-encrypting-key (KEK) strength

A KEK must be at least equal to or greater in strength than any key it protects (PIN v3.1 req 10; P2PE v3.2 req 10-1; CP-Log v3.0.1 Annex A; HSM v5.0 Annex A; TSP v1.0 Annex A; SSS v2.0 req 8-4). Exception: a 2048-bit RSA key may transport or wrap a 128-bit AES key for remote key distribution using asymmetric techniques (PIN v3.1 Annex C; P2PE v3.2 Annex C footnote 6; MPoC v1.1 App C; CPoC v1.0 App C).

Additional TDEA and RSA KEK limits: TDEA KEKs must be at least double-length (80-bit strength), must not protect AES keys, and must not encrypt keys stronger than 112 bits; an RSA KEK encrypting keys stronger than 80 bits must provide at least 112-bit strength (PIN v3.1 req 10-1; P2PE v3.2 req 10-1).

**Reconciliation note (C5, shared with C3 in section 02 [Cryptographic Key Management](../02%20Cryptographic%20Key%20Management/Cryptographic%20Key%20Management.md)):** PIN, P2PE, HSM, TSP, and SSS (SSS v2.0 req 8-4) require the KEK to be at least equal or greater in strength than the protected key with no lower bound, whereas MPoC v1.1 req 1A-4.8 states the KEK may be weaker than the key it protects but must provide at least 128 bits of strength. Same scope (KEK versus protected key), contradictory rule. Decision: adopt the equal-or-greater rule as canonical; admit the MPoC 1A-4.8 phrasing only as an accounts-and-monitoring back-end clause that applies when the protected key is at most 128-bit strength (so the at-least-128-bit KEK is in fact equal or greater), and flag the wording to the standards owner because it reads as a contradiction. This is the same underlying disagreement tracked as C3 in section 02; see also section 02 Cryptographic Key Management.

## Objective-based cryptography

LEGITIMATE-VARIANCE, not a conflict. DSS, 3DS-Core, SSS and (by reference) SLC do not publish a prescriptive minimum-key-size table. They require "strong cryptography" as defined in the PCI SSC glossary (DSS v4.0.1 req 3.5 / 4; 3DS-Core v1.0 req 5.4.2; SSS v2.0 req 9-1). Within DSS the effective-strength floor is at least 112 bits generally and at least 128 bits for disk / volume-level and certain other encryption, per NIST SP 800-131Ar2 (DSS v4.0.1 lines 13486, 13208). SSS is objective-based and only illustrates that a 2048-bit RSA key yields 112-bit effective strength (SSS v2.0 req 8). Because these leave the exact number risk-based or glossary-defined while the annex standards fix a number, this is objective-based versus prescriptive variance, not a conflict.

## 3DS asymmetric algorithm

CONSISTENT-COMPLEMENTARY. The 3DS Directory Server and ACS private keys use RSA or EC and are generated and stored in an HSM; the 3DS SDK protects ephemeral data with AES 128 or 256. No independent minimum size is stated; sizes defer to the key-management annex standards (3DS-DM v1.2; 3DS-Core v1.0 req 6.1; 3DS-SDK v1.1).

## Key-check-value truncation

KCV method 1 (encrypt an all-zero block, TDEA/ECB) is truncated to at most 24 bits (6 hex); the CMAC-based method (AES) to at most 40 bits (10 hex); AES must use the CMAC method only (PIN v3.1 req 15-1; P2PE v3.2 req 15-1; POI v7.0 glossary; CP-Log v3.0.1 Annex A; MPoC v1.1 App C; CPoC v1.0 App C; SPoC-Sec v1.1 App C).

## Contributing standards

- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
