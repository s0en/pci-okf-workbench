---
type: Section
title: COTS and Mobile Payment Acceptance
description: Canonical acceptance-solution rules for payment on commercial off-the-shelf devices across the CPoC, MPoC and SPoC standards, including baseline integrity, attestation cadence, offline windows and card-read paths.
resource: ""
tags: [pci, cots, mobile-acceptance, attestation]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "10 COTS and Mobile Payment Acceptance"
standards: [PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1]
source_ref: ""
---

# COTS and Mobile Payment Acceptance

This section reconciles the dedicated PCI standards for accepting payments on commercial off-the-shelf (COTS) devices: Contactless Payments on COTS (CPoC), Mobile Payments on COTS (MPoC), and the Software-based PIN entry on COTS family (SPoC Security, SPoC Test, and the SPoC MSR Annex). The three acceptance models differ by design, so scope-specific rules are kept and labelled as legitimate variance; where the standards state the same rule it is collapsed to a single canonical statement. No true conflict lands in this section: the differing attestation-polling intervals and offline windows are legitimate variance driven by distinct acceptance models, not competing values for one control.

## Scope and acceptance model

The acceptance models are genuinely scoped differences and are kept side by side (legitimate variance by solution type).

- CPoC scope: a merchant-attended contactless-acceptance solution using the COTS device native NFC interface plus a secure CPoC application. Software-based PIN entry is not permitted and offline or deferred transactions are prohibited (CPoC v1.0 Purpose p.5; CPoC v1.0 req 2.5.12; CPoC v1.0 req 2.3.1).
- SPoC scope: software-based PIN CVM entry on a COTS device paired with an external PCI PTS approved SCRP (SRED), for contact and contactless EMV chip transactions processed online. Offline payment transactions are prohibited (SPoC-Sec v1.1 Scope p.19; SPoC-Sec v1.1 req 6.1.1).
- MPoC scope: a unified merchant-operated COTS acceptance solution that must implement chip-based acceptance (contact and/or contactless) plus at least one COTS-native method of entry (COTS-native NFC or COTS-native PIN); it may also support MSR, manual, and PTS-POI entry (MPoC v1.1 req 1A-1.4; MPoC v1.1 Scope p.16).

### Software-based PIN entry on the COTS device

- CPoC prohibits software-based PIN or biometric entry on the COTS device (CPoC v1.0 req 2.5.12).
- SPoC and MPoC permit COTS-native PIN entry under strict controls, including ISO format 4 PIN blocks and per-transaction unique keys (SPoC-Sec v1.1 Scope, Module 1E via SPoC; MPoC v1.1 Module 1E). This is scoped by solution type, not a conflict.

## Baseline, distribution and integrity

The following rules are stated identically across the contributing standards and are collapsed to one canonical statement each (duplicate).

- The solution provider must define and maintain a COTS system baseline of acceptable platforms. Each supported platform must at minimum enforce a mandatory access control framework, a trusted boot validating OS authenticity, and validation of the application cryptographic signature on load and execution. The baseline must exclude rooted or jailbroken devices and is validated by the attestation process on initial install and during each back-end attestation check (CPoC v1.0 req 3.1.3 to 3.1.10; SPoC-Sec v1.1 req 3.1.1 to 3.1.6; SPoC-Test v1.1 TC1.3 and TC1.6; MPoC v1.1 req 4A-3.3 and 4A-3.4).
- Baseline-management policy must not wait for a vulnerable platform to fall out of use before removing it (CPoC v1.0 req 3.1.2; SPoC-Sec v1.1 req 3.5.10; SPoC-Test v1.1 TC1.8).
- The application must be installed and updated only through the official OS store using cryptographic validation. Third-party stores and operational side-loading are prohibited, and OS or application rollback must be prevented or detected (CPoC v1.0 req 2.6.3 and 2.6.4; SPoC-Sec v1.1 req 2.2.4; MPoC v1.1 req 4A-1.2 and 2B-1.2).
- Application executables and scripts must be digitally signed under dual control using keys in an HSM approved to at least FIPS 140-2 Level 3 (or FIPS 140-3 equivalent) or PCI HSM (CPoC v1.0 req 2.6.10; SPoC-Sec v1.1 req 2.2.7; SPoC-Test v1.1 TB6.5; MPoC v1.1 req 4A-2.2). See also section 02 [Cryptographic Key Management](../02%20Cryptographic%20Key%20Management/Cryptographic%20Key%20Management.md).
- The application must uniquely identify and authenticate each instance to the back-end monitoring system and the back-end attestation component (CPoC v1.0 req 2.4.2; SPoC-Sec v1.1 req 2.1.3; MPoC v1.1 req 1C-2.1). It must detect and report rooted, jailbroken, developer-mode, emulator, or side-loaded state, and an application that fails tamper checks must be prohibited from accepting account data or PIN data (CPoC v1.0 req 2.1.7 and 2.1.8; SPoC-Sec v1.1 req 2.3.3; MPoC v1.1 req 1B-1.7 and 1C-3.3).
- The application must validate its own authenticity to the merchant to defeat look-alike applications and must expose a version-number mechanism (CPoC v1.0 req 2.4.1 and 2.4.3; MPoC v1.1 req 1A-1.8 and 4A-1.5; SPoC-Sec v1.1 req 2.2.8 via EULA / security policy). These are complementary facets of one authenticity obligation.

### COTS baseline reassessment cadence

Both formulations are kept as legitimate variance (objective-based versus prescriptive framing), not a conflict.

- CPoC and SPoC: reassess all supported platforms at least every year (CPoC v1.0 req 1.7.2 and 3.1.11; SPoC-Sec v1.1 req 3.5.10; SPoC-Test v1.1 C4 / TC4.1).
- MPoC: perform a risk-based OS vulnerability review no greater than every 3 months (MPoC v1.1 req 4A-3.5). This is an objective, risk-based ceiling rather than a fixed annual value.

## Attestation and monitoring cadence

The three polling minimums are kept as legitimate variance labelled by standard, because each governs a different acceptance model and device or asset exposure profile. This is explicitly not a conflict: SPoC handles live PIN entry on an untrusted COTS surface with a paired SCRP and warrants the tightest polling; CPoC handles contactless-only with no PIN; MPoC is the newest unified model that also supports an offline mode. Each solution must apply the interval mandated by the standard it is certified against.

- SPoC: attestation must be performed at initialization and at least every 5 minutes of operation if not otherwise activated. The maximum monitoring frequency is 5 minutes, and each successful attestation may enable the SCRP for no more than twice that frequency, that is no more than 10 minutes (SPoC-Sec v1.1 req 3.2.3; SPoC-Test v1.1 TC2.3 and TC2.19).
- CPoC: COTS-platform and application attestation must be performed at unpredictable intervals polled during an online session, at least every 30 minutes, in addition to startup and event triggers (CPoC v1.0 req 3.3.7; CPoC v1.0 req 3.4.7).
- MPoC: the software must perform attestation with the A&M back-end at startup and at least every 60 minutes of continuous operation when not offline, else suspend payment processing until attestation is performed (MPoC v1.1 req 1C-3.4).

## Offline acceptance windows

Only MPoC permits offline acceptance at all, so this is legitimate variance rather than competing numbers. MPoC itself carries two distinct limits that must not be confused; CPoC and SPoC are online-only and have no offline window.

### Scope: CPoC and SPoC (online-only)

- All payment processing must be online. Offline or deferred acceptance is prohibited, so no offline window exists (CPoC v1.0 req 2.3.1 and 2.3.2; SPoC-Sec v1.1 Scope p.19 and req 2.4.3).

### Scope: MPoC (offline mode permitted)

- Payment transactions may be accepted in offline mode for a maximum of 48 hours (MPoC v1.1 req 1F-1.2).
- Payment acceptance must be disabled after 24 hours without a response from the A&M back-end (MPoC v1.1 req 1F-2.4). This A&M-disconnect window of 24 hours is a separate limit from the 48-hour offline-acceptance window.
- Offline mode is unavailable immediately after reboot until the back-end is contacted (MPoC v1.1 req 1F-2.1).

## Response deadlines and back-end protection

- A manual attestation or tamper-event response that has not been actioned must be escalated and actioned within 48 hours; automated systems must disable further payment processing once an event has gone un-actioned for 48 hours (CPoC v1.0 req 3.2.12; SPoC-Sec v1.1 req 3.2.7; SPoC-Test v1.1 TC2.13).
- The solution must incorporate or feed an anomaly and fraud-detection system, and the response to potentially fraudulent activity must not exceed 48 hours (CPoC v1.0 req 3.5.5; SPoC-Test v1.1 TD4.3).
- Where the back-end monitoring and attestation systems reside in the CDE they must comply with PCI DSS including DSS Appendix A3 (DESV). Where PAN is not present and the environment is outside an existing CDE, they must comply with the standard's Appendix A basic protections (CPoC v1.0 req 3.6.1 and 3.6.2; SPoC-Sec v1.1 req 3.6.1 and 3.6.2; MPoC v1.1 req 3C-1.1).
- Under those Appendix A protections, back-end audit logs must be retained at least 1 year with a minimum of 3 months immediately available (CPoC v1.0 req A.7.6; SPoC-Sec v1.1 req A.7.6; MPoC v1.1 req A.7.2.6), and failures of any critical security control must be responded to within 48 hours (CPoC v1.0 req A.6.3; SPoC-Sec v1.1 req A.6.3).

## Software-protected (white-box) crypto cadence

Both formulations are kept as legitimate variance (prescriptive versus objective-based), not a conflict.

- CPoC and SPoC: cryptographic material in software-based protection must be changed at least monthly, and (CPoC) retired material must be securely deleted no later than six months after initial deployment (CPoC v1.0 req 2.2.3 and 2.2.4; SPoC-Sec v1.1 req 2.5.6; SPoC-Test v1.1 TB4.2).
- MPoC: the software-protected crypto instance must be replaced on a period shorter than the estimated time to reverse-engineer the protection (MPoC v1.1 req 1B-2.4). This is objective-based rather than a fixed monthly value.

## Card-read paths, MSR and SCRP

- Chip-based acceptance and offline-PIN entry require a PCI PTS approved SCRP listed with SRED functionality (SPoC-Sec v1.1 req 6.1.1; SPoC-Test v1.1 TF1.1; SPoC-MSR v1.1 clauses 1.2 and 1.3; MPoC v1.1 req 1D-2.2 and relationship p.34).
- Magnetic-stripe data may be accepted only through an approved or SRED path, and software-based PIN entry is never permitted for magnetic-stripe transactions (SPoC-MSR v1.1 clauses 1.2 and 1.3 and req 2.2; MPoC v1.1 req 1D-3.x and relationship p.34).
- Where the SCRP is unavailable, MSR-based transactions may proceed only if the back-end monitoring system can detect the SCRP absence and the solution provider has a documented risk-based policy covering the time period unavailable, the number of transactions allowed, and other mitigating controls (SPoC-MSR v1.1 req 2.1.1).
- The contactless kernel must be a payment-brand-approved implementation operating in online-authorization mode with integrity protection (CPoC v1.0 req 5.1.1, 5.1.2 and 5.2.1; MPoC v1.1 req 1D-4.1 to 1D-4.4).

## Transaction binding and merchant guidance

- The solution must associate each transaction to a specific merchant and COTS device combination (SPoC adds the paired SCRP) for tracking; if the association is not successful the transaction must fail (CPoC v1.0 req 3.5.3; SPoC-Sec v1.1 req 4.1.2; SPoC-Test v1.1 TD1.3; MPoC v1.1 req 5A-1.2).
- A merchant user manual and security guidance identifying control points and merchant security responsibilities must exist, be disseminated, and be reviewed at least annually and upon changes (CPoC v1.0 req 1.9.1 to 1.9.3; SPoC-Sec v1.1 req 4.3.1; MPoC v1.1 req 1G-1.x and 5A-1.3).

## Contributing standards

- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
