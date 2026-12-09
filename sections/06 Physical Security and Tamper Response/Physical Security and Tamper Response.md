---
type: Section
title: Physical Security and Tamper Response
description: Facility physical security controls and device/software tamper detection, resistance and response across the PCI corpus, kept scope-separated.
resource: ""
tags: [pci, physical-security, tamper-response, facility]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "06 Physical Security and Tamper Response"
standards: [PCI Card Production Physical Security Requirements v3.0.1, PCI Token Service Provider Security Requirements v1.0, PCI P2PE Standard v3.2, PCI PIN Security Requirements v3.1, PCI PTS POI Security Requirements v7.0, PCI PTS HSM Security Requirements v5.0, PCI 3DS Core Security Standard v1.0, PCI DSS v4.0.1, PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI 3DS SDK Security Standard v1.1, PCI Secure Software Standard v2.0]
source_ref: ""
---

# Physical Security and Tamper Response

This section covers two distinct physical-security worlds that must not be silently merged: (1) facility and site physical security (secure rooms, vaults, CCTV, alarms, backup power) for card-production facilities, token-service data environments, P2PE decryption secure rooms, PIN CA facilities and Key-Injection Facilities, and 3DS data centers; and (2) device and software tamper resistance and response for physically secure cryptographic devices and for COTS, mobile and 3DS software. Most cross-document differences below are scope-driven legitimate variance; genuine conflicts are called out explicitly in the reconciliation notes.

## Device tamper resistance and response

Scope: physically secure cryptographic devices (POI, HSM, SCD).

A physically secure device shall use tamper-detection and tamper-response mechanisms that cause it to become immediately inoperable and to automatically and immediately erase all sensitive data (secret and private keys, PINs) upon a tamper attempt, protecting against drilling, lasers, chemical solvents, opening of covers, splitting of the casing or seams, and attacks through ventilation openings (POI v7.0 req A1; HSM v5.0 req A1; PIN v3.1 req 29-1; P2PE v3.2 req 4D device controls). Defeating the tamper mechanism or altering a sensitive function shall require an attack potential of at least 26 per device for identification and initial exploitation, with a minimum of 13 for initial exploitation (POI v7.0 req A2, req A4; HSM v5.0 req A1, req A3). Determining any secret or private key by penetration or by monitoring emanations shall require an attack potential of at least 35 for identification and initial exploitation, with a minimum of 15 for initial exploitation (POI v7.0 req A6, req A7; HSM v5.0 req A4). Security shall not be compromised by altering environmental or operational conditions such as temperature or operating voltage (POI v7.0 req A3; HSM v5.0 req A2). The device shall self-test integrity and authenticity at least once per day, or perform continuous error checking, and reinitialize memory at least every 24 hours (POI v7.0 req B1; HSM v5.0 req B1).

### Component- and asset-scoped attack-potential thresholds

These survive as legitimate variance because they are genuinely scoped per device element and asset class, not competing values for one target.

- Account-data and SRED keys: at least 26 identification plus initial exploitation, minimum 13 initial (POI v7.0 req A6, req A7).
- Account-data readers and manual-PAN-only keypads: at least 16, minimum 8 (POI v7.0 req A10); MSR salt disclosure at least 16, minimum 8 (SPoC-MSR v1.1 req K16.2).
- Display-prompt and UI-correspondence alteration: at least 18, minimum 9 (POI v7.0 req A8, req C1.2, req C2.4).
- ICC reader penetration: at least 20, minimum 10; SCRP ICC reader at least 26, minimum 13 (POI v7.0 req A13).
- Biometric reader: at least 20, minimum 10 (POI v7.0 req A15).

### Scope: HSM controlled versus non-controlled environment

HSM processing elements not restricted to a controlled environment shall protect to at least 35 (minimum 15 initial exploitation); those restricted to a controlled environment shall protect to at least 26 (minimum 13 initial exploitation) (HSM v5.0 req F1).

## Software and COTS tamper resistance

Scope: COTS and mobile acceptance software, 3DS SDK. This is the software-domain analogue of hardware tamper response, not a substitute for it, and uses a distinct 25-point software costing scheme.

Software-protected assets and code on a COTS device shall resist tamper and reverse engineering to an attack rating of 25 points as costed per the applicable software methodology, with monitoring disabled during the resistance test (MPoC v1.1 req 1B-1.14, req 1C-4.4; SPoC-Test v1.1 req TB1.x). Payment software shall detect rooted, jailbroken, developer, emulator and debugger states, side-loaded applications, and its own modification, report them to the back-end monitoring system, and cease accepting account data or PINs when a tamper check fails (CPoC v1.0 req 2.1.7, req 2.1.8; 3DS-SDK v1.1 req 1.1, req 1.3; SPoC-Sec v1.1 req 2.3.3, req 3.4.10; SSS v2.0 req 5-3).

## Key erasure on removal, repair or decommission

All secret and private keys and key material shall be rendered irrecoverable (zeroized) before a device is removed from service, returned, repaired or decommissioned; where a resident key cannot be zeroized the device shall be physically destroyed under dual control (PIN v3.1 req 31-1; HSM v5.0 req B19, req H3; POI v7.0 req E9; TSP v1.0 req 3.13.4). A device shall be delivered and stored in transit under tamper-evident controls, or shall contain a secret that erases automatically on any physical or functional alteration and is verifiable only by the key-loading facility (HSM v5.0 req H3; POI v7.0 req F3).

## Facility physical security

Scope: secure rooms, vaults and data centers.

Facility perimeter and secure areas shall be monitored 24/7 by a physical intrusion-detection system connected to the alarm system (3DS-Core v1.0 req 7.1.6; TSP v1.0 req 6.2.7; P2PE v3.2 req 4D-4.11; CP-Phy v3.0.1 req 2.4.1). Entry to secure areas shall use a positively controlled single-entry portal (mantrap) granting entry to one authenticated person at a time and preventing piggybacking (3DS-Core v1.0 req 7.1.2, req 7.1.5; TSP v1.0 req 6.2.2, req 6.2.6; CP-Phy v3.0.1 req 2.3.1, req 2.3.4). A controlled door or gate left open longer than 30 seconds shall raise a local audible alarm (CP-Phy v3.0.1 req 2.4.1a, req 2.3.2.1i, req 2.3.4.4g; TSP v1.0 req 6.5.1; P2PE v3.2 req 4D-4.21); for CP-Phy WIP-storage and vault doors the threshold is 60 seconds (CP-Phy v3.0.1 req 2.3.5.2, req 2.3.5.6e).

CCTV shall cover all entrances and exits, capture identifiable time-stamped images day and night, and be tested monthly with test records retained at least 2 years (CP-Phy v3.0.1 req 2.4.6.1b; TSP v1.0 req 6.3.1). Dual control and two-person presence shall be enforced for high-security areas such as vaults, key rooms and Key-Injection Facilities (CP-Phy v3.0.1 req 2.3.5.6c; PIN v3.1 req 13-9.2, req 32-1.1; TSP v1.0 req 6.2, req 3.3.2; HSM v5.0 req D2, req G5). Physical access shall be authorized by job function, revoked immediately on termination, and logged (3DS-Core v1.0 req 6.1.3, req 6.1.4; TSP v1.0 req 6.4.x; CP-Phy v3.0.1 req 2.4.2, req 2.4.3).

Card-production vaults shall be reinforced concrete of at least 15 cm (6 in), or certified to UL 608 Class 1 or EN1143-1 class 6, providing at least 30 minutes tool-and-torch penetration resistance (CP-Phy v3.0.1 req 2.3.5.6b). This is a card-production scope value only; no other document fixes a vault build specification.

### Scope: CCTV image retention by facility class

Kept as scoped legitimate variance because the facility classes differ; flagged because an assessor may mistake them for one contradictory CCTV rule. Label every canonical use by facility scope.

- Card-production facilities: at least 90 days (CP-Phy v3.0.1 req 2.4.6.4a).
- Token-service Data Environments: at least 90 days (TSP v1.0 req 6.3.8).
- P2PE decryption secure rooms: at least 45 days (P2PE v3.2 req 4D-4.8).
- PIN CA facilities and Key-Injection Facilities: at least 45 days (PIN v3.1 req 32-2.9.6, req 13-9.3).

### Scope: alarm and response time by facility class

Different response types, kept as legitimate variance but flagged because the numeric floors look contradictory out of context. CP-Phy requires duress-event verification within 2 minutes (CP-Phy v3.0.1 req 2.4.4.2a) and, in its optional SOC, event-resolution SLAs of High within 6 minutes, Medium within 10 minutes, Low within 30 minutes (CP-Phy v3.0.1 req C.3.4). P2PE requires response to physical-intrusion alarms within 30 minutes (P2PE v3.2 req 4D-4.18). TSP leaves alarm response to a reasonable defined time set by risk (TSP v1.0 req 6.5.3).

**Reconciliation note (C7):** CP-Phy requires the intrusion-alarm and access-control systems to operate for a minimum of 48 hours on power failure (CP-Phy v3.0.1 req 2.2c, req 2.4.1b, req 2.4.3b). TSP requires the CCTV and access-control systems to be maintained by backup power for a minimum of 2 hours (TSP v1.0 req 6.3.4, req 6.4.3). Decision: keep both as facility-class variance (a token-service data center and a card-production facility may reasonably be held to different durations); if a single canonical duration is mandated, adopt the stricter 48 hours as the floor and record TSP's 2 hours as a data-center-specific minimum. Flag for human review; do not silently pick.

**Reconciliation note (C8):** CP-Phy and TSP require CCTV to record at least 4 frames per second (CP-Phy v3.0.1 req 2.4.6.2a; TSP v1.0 req 6.3.5, which further specifies 1 fps continuous and 3 fps on motion). PIN requires cameras to record at least 5 frames every 3 seconds, i.e. about 1.67 fps (PIN v3.1 req 32-2.9.2). Decision: adopt 4 fps as the canonical minimum for card-production and TSP facilities and record PIN's 5-frames-per-3-seconds as the PIN CA-facility-specific minimum; flag for human confirmation whether PIN facilities should be raised to 4 fps. Do not silently unify.

**Reconciliation note (C9):** CP-Phy raises a single-occupancy alarm when authorized staff in a high-security-area room falls below two within a 60-second period (CP-Phy v3.0.1 req 2.3.4.5a) and when below two for more than one minute at the access-control layer (CP-Phy v3.0.1 req 2.3.4.1b). PIN requires an alarm when one person is alone in a CA Level-3 room or KIF secure room for more than 30 seconds (PIN v3.1 req 32-2.7, req 32-9.6). Decision: adopt the stricter 30-second limit as the canonical floor and record CP-Phy's 60-second high-security-area figure as a card-production scope value. Flag for human review; do not silently pick.

**Reconciliation note (C10):** P2PE requires physical access logs retained at least 3 years (P2PE v3.2 req 4D-4.3). TSP requires electronic access-control records retained at least 1 year (TSP v1.0 req 6.4.6). CP-Phy requires the access-control-system audit trail maintained at least 3 months (CP-Phy v3.0.1 req 2.4.3.1d). Decision: adopt the strictest 3 years as the canonical floor for the decryption and token environments and record 1 year (TSP) and 3 months (CP-Phy ACS trail) as scoped minimums. Flag for human review, since these may reflect deliberately different facility-risk tiers; do not silently unify.

## Deployed-device monitoring and inspection

Deployed POI and SCD devices shall be inventoried and monitored, protected against and inspected for unauthorized alteration, substitution or skimming, with merchant tamper-detection and reporting procedures (POI v7.0 req 30; DSS v4.0.1 req 9.5.1, not applicable to manual-PAN-key-entry-only or COTS devices). The frequency and type of POI inspection are set by a targeted risk analysis (DSS v4.0.1 req 9.5.1.2.1). HSMs in a P2PE decryption environment shall be inspected for tampering by authorized personnel at least quarterly (P2PE v3.2 req 4B-1.5). On detection of suspicious activity (physical breach, tamper, substitution, unauthorized logical alteration, or security-control failure) the affected device shall be immediately removed, shut down or taken offline until integrity is verified and shall not be re-enabled until resolved (P2PE v3.2 req 3A-3.2; POI v7.0 req 30-2), and a record of suspicious activity shall be kept at least one year (P2PE v3.2 req 3A-3.3, req 4C-1.4).

Devices in transit shall be protected by tamper-evident shipping and accountability-transfer controls across the supply chain (POI v7.0 req F1-F8; HSM v5.0 req H1-H8; SPoC-MSR v1.1 Annex M; CP-Phy v3.0.1 req 4.x).

## Contributing standards

- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
