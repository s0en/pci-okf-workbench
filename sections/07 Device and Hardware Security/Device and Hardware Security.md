---
type: Section
title: Device and Hardware Security
description: Approval evidence, integrity self-test, firmware authentication, isolation, remote administration, life cycle, and operational controls for payment devices and hardware (POI, HSM, MSR, and COTS host platforms).
resource: ""
tags: [pci, device, hsm, poi]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "07 Device and Hardware Security"
standards: [PCI PTS HSM Security Requirements v5.0, PCI PTS POI Security Requirements v7.0, PCI PIN Security Requirements v3.1, PCI P2PE Standard v3.2, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI Contactless Payments on COTS v1.0, PCI 3DS Core Security Standard v1.0, PCI 3DS Data Matrix v1.2, PCI Card Production Physical Security Requirements v3.0.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Token Service Provider Security Requirements v1.0, PCI DSS v4.0.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard v2.0 Summary of Changes]
source_ref: ""
---

# Device and Hardware Security

This section covers the security of the payment devices and hardware themselves: the Point of Interaction (POI/PED/UPT/EPP/SCR/SCRP), Hardware Security Modules (HSM), other Secure Cryptographic Devices (SCD), Magnetic-Stripe Readers (MSR), and the COTS platforms that host software-based acceptance. It governs which approval or certification a device must hold, how the device self-tests and authenticates its firmware, how applications and tenants are separated, how the device is remotely administered, and how the device is controlled from manufacture through deployment, operation, and removal from service. Physical tamper mechanics are section 06, the key values carried inside these devices are section 02, and the algorithms are section 03; this section treats the device as an approved, integrity-checked unit.

## Device-approval evidence

- All cardholder-entered PINs must be processed only in equipment conforming to Secure Cryptographic Device (SCD) requirements, and PINs must never appear in clear outside an SCD (PIN v3.1 req 1). The approved SCD device classes are the PCI PTS POI classes (EPP, PED, SCRP, UPT) and the PCI PTS HSM (PIN v3.1 p.4).
- Account-data capture and encryption at the point of acceptance must use a PCI PTS POI device whose approval listing (model, hardware version, firmware version, application version) matches the deployed unit, and that listing cannot be sampled (POI v7.0 About; P2PE v3.2 req 1A-1.1; MPoC v1.1 req 1D-2.2, 1D-2.3; SPoC-Sec v1.1 req 6.1.1; SPoC-Test v1.1 req TF1.1; PIN v3.1 req 1-1).
- Where the device captures account data for encryption, it must be listed with SRED functionality and have SRED enabled and active before the device is placed into service (POI v7.0 SRED functionality; P2PE v3.2 req 1A-1.1, 1A-1.1.1; MPoC v1.1 p.34).
- Acquirers and deployers must maintain device records matching the approval listing: vendor, model, PCI PTS approval number, hardware and firmware versions, and resident application versions (PIN v3.1 req 1-1, 1-4).

### HSM device-approval level

An HSM used for key management, PIN processing, or account-data decryption must be either PCI PTS HSM approved, OR certified to FIPS 140-2 or FIPS 140-3 overall Level 3 or higher (CP-Log v3.0.1 req 7.14c; PIN v3.1 req 1-3; P2PE v3.2 req 1-3; TSP v1.0 req 3.1.1). PCI PTS HSMs must run per their PTS-approved security policy, and FIPS HSMs must operate in FIPS-approved mode using FIPS-approved primitives (P2PE v3.2 req 4A-1.1.2, 4A-1.1.3).

**Reconciliation note (C11):** PIN (req 1-3), CP-Log (req 7.14c), and P2PE (intro p.4, req 1-3) state "FIPS 140-2 or 140-3 overall Level 3 or higher, or PCI PTS HSM", and P2PE additionally admits overall Level 3 or 4. TSP (req 3.1.1, 3.4.2), SPoC-Sec (req 1.2.5, 5.1.3), and 3DS-Core (req P2-6) state only "FIPS 140-2 Level 3, or PCI PTS HSM" and do not mention 140-3. MPoC (p.33) states "PCI PTS HSM or FIPS 140-2/140-3 Level 3 (or 4)". Decision: adopt the union. The canonical requirement is "PCI PTS HSM approved OR FIPS 140-2/140-3 overall Level 3 or higher". FIPS 140-2 Level 3 is treated as the floor and FIPS 140-3 Level 3 (and Level 4) as satisfying it; the 140-2-only documents are read as predating the 140-3 transition, not as forbidding 140-3.

## Scoped device-security controls (LEGITIMATE-VARIANCE)

The following controls differ by device class and are kept side by side rather than collapsed.

### Scope: HSM (PCI PTS HSM v5.0)

- Runs self-tests either (a) pre-operational and at least once per day, OR (b) using continuous error checking, to verify firmware authenticity, signs of tampering, and a compromised state; performs conditional tests on critical operations; failure actions are consistent with FIPS PUB 140-3 (HSM v5.0 req B1).
- Firmware updates for HSM clusters are signed under a dual-control process, with signing keys maintained within a FIPS 140-3 Level 3 or higher HSM or a PCI-approved HSM; downgrade to older firmware is prevented unless it is a sensitive service (HSM v5.0 req F5).
- Multi-tenant isolation: cleartext keys of one HSM tenant are processed in execution paths and memory isolated from other tenants; storage is cleared before reuse; per-tenant provisioning keys use key agreement with perfect forward secrecy; tamper keys are unique per processing element and non-exportable; erasing one tenant's keys does not affect others (HSM v5.0 req F2, F3, F4, F6, F7, F8).
- Remote administration: the remote terminal uses secure hardware for authentication keys; the device is unusable until provisioned; the cryptography provides at least 128 bits of security with forward secrecy and mutual authenticity (HSM v5.0 req E1, E2, E4).
- Device-security cryptography implements an effective key strength of at least 128 bits (HSM v5.0 p.2; and remote admin req E4).
- Direct wireless connection is not supported by the HSM; switched-network connections use a logical secure channel (HSM v5.0 req B20).

### Scope: POI (PCI PTS POI v7.0)

- Performs a self-test for integrity and authenticity upon start-up and at least once per day to detect a compromised state, fails secure on failure, and must reinitialize memory at least every 24 hours (POI v7.0 req B1).
- Multiple-application devices enforce separation so one application cannot interfere with another or with the OS, with segregation of lesser-security and non-vendor software domains; the OS runs least privilege with mandatory access control in enforcing mode (POI v7.0 req B16, B16.1, B17).
- Software and firmware signing is performed under dual control using an SCD or HMD provided by the terminal vendor (POI v7.0 req B2.2). Remote administration access is cryptographically authenticated and denied if unconfirmed (POI v7.0 req B22).

### Scope: COTS host platform (software-based acceptance)

- The COTS OS and hardware are assumed unknown and untrusted (SPoC-Test v1.1 p.5).
- Supported platforms must provide enforcing mandatory access control, trusted boot from a hardware root of trust, application-signature validation on load with no known bypass, touch-event isolation to the focused application, and full-screen operation; the supported-platform baseline is risk-based and re-validated on update (SPoC-Test v1.1 req TB12.2, TB12.3; CPoC v1.0 req 3.1.8, 3.1.11; MPoC v1.1 req 1D-4).
- SSF-assessed software running on a POI must not implement its own RNG and must use the POI firmware RNG, and relies on the POI firmware to authenticate its files (SSS v2.0 / SSS-SOC Module B: req B2-7, B3-1, B3-2).

### Scope: MSR device approval path

A magnetic-stripe reader used in a software-based solution must be either an approved PCI PTS POI device (SCR or SCRP approval class, contact magnetic stripe only), OR a standalone non-PTS MSR evaluated by an SPoC/MPoC lab against the MSR annex (SPoC-MSR v1.1 clause 1.4, req 2.5; MPoC v1.1 req 1D-3.2, Appendix E). Only devices in the solution listing may be used (SPoC-MSR v1.1 clause 1.4).

## Firmware, life cycle, and operational device controls (shared)

- The device must support firmware updates and must cryptographically authenticate firmware before installation; if authenticity is not confirmed the update is rejected and deleted; the update mechanism provides integrity, mutual authentication, and replay protection over a declared secure protocol (HSM v5.0 req B3, B3.1; POI v7.0 req B2, B2.1; SPoC-MSR v1.1 req K10, K11.1, K12).
- Each device carries a unique visible identifier (model name and hardware version) affixed to it and retrievable by a cryptographically protected query (HSM v5.0 req H7, B17; POI v7.0 req F7; MPoC v1.1 req 1D-2.3, 1D-3.3).
- The device life cycle from manufacture to initial key loading and deployment is controlled: change control triggers re-certification; certified firmware and production software are protected, stored, and loaded under dual control; devices are assembled only from certified components; they ship in tamper-evident packaging or carry an auto-erasing secret; accountability is transferred at each handoff; and a full operational-management manual records each device's life cycle (HSM v5.0 req G1-H8; POI v7.0 req E1-F8; SPoC-MSR v1.1 req MSR L, MSR M).
- Deployed devices: SCDs (HSMs, POIs, PEDs, ATMs) are placed into service only with assurance of no unauthorized modification, substitution, or tampering and must not use default keys or passwords; a documented chain of custody from receipt to service exists; HSM serial numbers are verified against a separately communicated list; and deployed POIs are inventory-controlled and monitored for tamper and skimming, with secure update and auditable logs of critical-function changes (PIN v3.1 req 29, 30, 33; P2PE v3.2 req 1B-3.2; DSS v4.0.1 req 9.5.1).
- Removal from service: render all secret and private keys irrecoverable (zeroize) before removal, return, or repair; HSM decommissioning and physical destruction (where a key cannot be zeroized) are performed under dual control; records of tests and inspections are retained at least one year (PIN v3.1 req 31; CP-Log v3.0.1 req 7.11, 7.14f; TSP v1.0 req 3.10, 3.13.4).

## HSM-required key roles (CONSISTENT-COMPLEMENTARY)

- 3DS ACS and DS private keys must be generated and stored or managed within an HSM (3DS-Core v1.0 req P2-6; 3DS-DM v1.2 Table 2 note).
- Card-production and issuer keys must be generated within an HSM, which resides in the server/key room (CP-Log v3.0.1 req 7.5b; CP-Phy v3.0.1 req 2.3.5).

In all cases the HSM approval level is governed by the reconciliation note (C11) above.

## Contributing standards

- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS Data Matrix v1.2](../../standards/3DS-Data-Matrix.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
