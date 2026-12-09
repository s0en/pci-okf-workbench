---
type: Section
title: Software and Application Security Controls
description: Runtime and application-layer security controls for payment software - environment self-checks, anti-tamper, RASP, attack self-defense, input defense, integrity and authenticity, attestation behavior, white-box crypto, anti-malware, and hardening.
resource: ""
tags: [pci, application-security, runtime-protection, anti-tamper]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "09 Software and Application Security Controls"
standards: [PCI 3DS Core Security Standard v1.0, PCI 3DS SDK Security Standard v1.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Secure SLC Standard v1.1, PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI DSS v4.0.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI PTS POI Security Requirements v7.0, PCI PTS HSM Security Requirements v5.0]
source_ref: ""
---

# Software and Application Security Controls

This section states the runtime and application-layer security controls that payment software must implement: detecting a hostile execution environment, resisting reverse engineering, detecting attacks and failing securely, defending against application-layer attacks, maintaining integrity and authenticity through the software lifecycle, behaving safely under attestation and monitoring, protecting cryptography by software (white-box), clearing sensitive buffers, running with least functionality, and providing anti-malware. Secure-SDLC process controls are governed by section 08; account-data handling by section 05; and crypto algorithms and key sizes by section 03.

## Environment self-checks

Payment software conducts security checks of its execution environment at minimum during initialization and reports the results, at minimum determining whether the device is rooted or jailbroken, an emulator is in use, a debugger is attached, or the software has been tampered with (3DS-SDK v1.1 req 1.1). It confirms it was installed from a trusted source and does not perform normal transaction processing when sideloaded (3DS-SDK v1.1 req 1.2; SPoC-Sec v1.1 req 2.3.3). Software that fails its tamper or environment checks is prohibited from accepting account data or PINs (CPoC v1.0 req 2.1.8; SPoC-Sec v1.1 req 2.3.3).

## Run-time integrity

Beyond the initialization checks, the software performs run-time integrity checks to detect modification of its own functionality (3DS-SDK v1.1 req 1.3; CPoC v1.0 req 2.1.6), and maintains the integrity of all code including third-party components throughout the lifecycle (SLC v1.1 req 6.1).

## Anti-reverse-engineering and runtime protection

Software binaries are protected from reverse engineering using obfuscation, RASP, anti-debugging, anti-hooking, and, where relied upon, OS-provided or device-specific protections such as a TEE or SE (3DS-SDK v1.1 req 1.4, req 2.6; CPoC v1.0 req 2.1.1 to 2.1.5; MPoC v1.1 req 1B-1.5, req 1B-1.11; SSS v2.0 req D1-1, req D1-2; SPoC-Sec v1.1 req 2.3.1). Where device-specific features are relied upon, the software does not execute when those features are absent or disabled (3DS-SDK v1.1 req T.1.4.9).

## Attack detection and self-defense

The software is designed to pre-emptively mitigate anomalous behavior arising from external input, error conditions, and externally hosted third-party elements (SSS v2.0 req 5-2), and to detect suspected anomalous behavior and either mitigate or minimize its impact or fail securely (SSS v2.0 req 5-3; SLC v1.1 req 3.3). Suspected-anomalous-behavior events are recorded with a unique event ID, protected with strong cryptography, and retained for a defined period (SSS v2.0 req 5-3.3). Failures or weaknesses in security controls are detected and weak controls are updated, augmented, or replaced in a timely manner (SLC v1.1 req 3.4).

## Input and application-layer defense

The software mitigates common application attacks including injection, cross-site scripting, clickjacking, CSRF, insecure deserialization, and resource starvation via input validation, safe APIs, contextual escaping, secure parser and interpreter configuration, and secure session management (SSS v2.0 reqs C2-1 to C3-1; DSS v4.0.1 req 6.2.4; 3DS-Core v1.0 req 3.4.3 to 3.4.5). Public-facing web applications are additionally protected by periodic vulnerability assessment or a continuously running automated technical solution such as a WAF (DSS v4.0.1 req 6.4.1, req 6.4.2).

## UI and channel isolation

### Scope: 3DS SDK-embedded UI

The UI rendered by the 3DS SDK in both Native and HTML modes is isolated so that displayed and captured user data is not accessible to unauthorized processes (3DS-SDK v1.1 req 2.7); the SDK intercepts all external URL requests from the HTML UI and handles them internally rather than passing them to the OS or the Internet (3DS-SDK v1.1 req 2.8); and it prevents injection or execution of any JavaScript, with no JavaScript parsing or execution code present in source even if disabled (3DS-SDK v1.1 req 2.9).

## Software integrity, authenticity, and secure updates

Releases and updates are delivered in a manner that assures the integrity of the updated code, using checksums and properly implemented digital signatures (SLC v1.1 req 6.2). Executables and scripts are digitally signed and signatures are checked before use and at attestation intervals (SPoC-Sec v1.1 req 2.2.6; POI v7.0 req B22 to B26). The app provides mechanisms for merchants and the back end to validate app authenticity and to display the current version (CPoC v1.0 req 2.4.1 to 2.4.3). Signature generation is performed under dual control with keys secured in an HSM approved to PCI HSM or FIPS 140-2 Level 3 or above (SPoC-Sec v1.1 req 2.2.7; SPoC-Test v1.1 req TB6.5).

## Buffer clearing

The software automatically clears sensitive data from internal buffers and working memory it controls on transaction completion or termination, timeout awaiting a cardholder or merchant response, a tamper-detection event, and when the app is halted, loses focus, or is backgrounded; reliance on garbage collection alone is not compliant (CPoC v1.0 req 2.5.3; SPoC-Sec v1.1 req 2.1.10; SPoC-Test v1.1 req TB7; SPoC-MSR v1.1 req 2.3; MPoC v1.1 req 1B-1.4; 3DS-SDK v1.1 req 2.2).

## Least functionality and platform protection

The software runs with least privilege, accesses only the platform resources and repositories required for its function, and does not disable or interfere with platform security features (3DS-Core v1.0 req 3.2.5; CPoC v1.0 req 2.5.6 to 2.5.8; HSM v5.0 req B16; MPoC v1.1 req 1B-1.11). Platform-based security mechanisms relied upon to protect sensitive assets are evaluated or certified (SSS v2.0 req 5-1; MPoC v1.1 req 1B-1.3; SSS-SAI v1.0 Table 4). Software-defense mechanisms are themselves enumerated as sensitive functionality subject to these controls (SSS-SAI v1.0 Table 4, Table 5).

## Anti-malware

Controls to prevent, or to detect and remove, malicious software are implemented, active, and maintained; cannot be disabled or altered by users except where documented and authorized for a limited period; and are kept current (DSS v4.0.1 req 5.3.5; 3DS-Core v1.0 req 4.1.1 to 4.1.2; CP-Phy v3.0.1 req B.5; CP-Log v3.0.1).

## Attestation and monitoring runtime behavior

Where the solution uses an attestation-and-monitoring architecture, A&M controls validate the integrity of attestation results, resist time-of-check-to-time-of-use attacks, do not leak information about the mechanism, are unclonable via a cryptographically authenticated freshness indicator, and let the back end detect all A&M failures; the software can suspend or block payment processing on tamper or attestation failure (CPoC v1.0 req 3.3.1 to 3.3.5; MPoC v1.1 req 1C-1 to 1C-4; SPoC-Sec v1.1 req 3.4; SPoC-Test v1.1 req TC2 to TC3; POI v7.0 req B26).

### Attestation polling cadence (LEGITIMATE-VARIANCE)

The qualitative A&M controls above are common across solution classes; only the numeric polling cadence differs by solution class, and each value governs a different architecture and threat exposure. They are not competing values for a single scope.

#### Scope: contactless-on-COTS (CPoC)

Attestation is performed at startup and at unpredictable intervals polled during an online session at least every 30 minutes (CPoC v1.0 req 3.3.7, req 3.4.7).

#### Scope: mobile-on-COTS (MPoC)

Attestation is performed at startup and at least every 60 minutes of continuous operation, else processing is suspended until attestation is performed (MPoC v1.1 req 1C-3.4).

#### Scope: PIN-on-COTS (SPoC)

Maximum monitoring frequency is 5 minutes, and a successful attestation enables the SCRP for no more than twice the maximum monitoring frequency, i.e. no more than 10 minutes (SPoC-Test v1.1 req TC2.19).

## Software-protected (white-box) cryptography as an application defense

Where cryptography is protected primarily by software, the protection resists analysis and abuse, does not expose cleartext keys or intermediate results, and the software-protected instance is changed periodically and retired securely (CPoC v1.0 req 2.2; MPoC v1.1 req 1B-2; SPoC-Sec v1.1 req 2.5.6). White-box keys used only as an app-layer obfuscation defense are not used directly to protect account data (CPoC v1.0 req 2.2.5; MPoC v1.1 req 1B-2.6).

**Reconciliation note (C13):** The disagreement concerns the change cadence for the same purpose - periodic replacement of the white-box instance to prevent key recovery. CPoC fixes replacement "at least monthly" (CPoC v1.0 req 2.2.3) with retirement "no later than six months after initial deployment" (CPoC v1.0 req 2.2.4), and SPoC fixes "at least monthly" (SPoC-Sec v1.1 req 2.5.6; SPoC-Test v1.1 req TB4). MPoC instead leaves it objective-based: the maximum period is "less than the estimated time to reverse-engineer the protections" (MPoC v1.1 req 1B-2.4). Decision: the white-box instance is replaced at least monthly AND before the estimated time to defeat the protection, whichever is sooner. The monthly figure is the prescriptive floor where a solution fixes a number; MPoC's objective bound is the ceiling and governs where a solution can justify a shorter time-to-break.

## Secure development mandate (pointer)

All payment software is developed under a secure lifecycle per PCI Secure SLC or the applicable Appendix D controls (CPoC v1.0 req 1.8.1; SPoC-Sec v1.1 req 1.5.1; MPoC v1.1 req 2B-1.1; DSS v4.0.1 req 6.2). The primary home for these secure-SDLC process controls is section 08 ([Secure Software Lifecycle](../08%20Secure%20Software%20Lifecycle/Secure%20Software%20Lifecycle.md)); they are noted here only as a cross-reference because the source docs co-tag them.

## Contributing standards

- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
