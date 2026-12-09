---
type: Section
title: Logging, Monitoring and Incident Response
description: The shared corpus rules for audit-log generation, protection, content, retention and review; monitoring and detection of suspicious activity and critical-control failures; and incident-response planning, breach and key-compromise notification, with scope-specific retention variances kept and five conflicts reconciled.
resource: ""
tags: [pci, logging, monitoring, incident-response]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "13 Logging, Monitoring and Incident Response"
standards: [PCI Card Production Logical Security Requirements v3.0.1, PCI Mobile Payments on COTS v1.1, PCI PIN Security Requirements v3.1, PCI SPoC Security Requirements v1.1, PCI DSS v4.0.1, PCI Token Service Provider Security Requirements v1.0, PCI Card Production Physical Security Requirements v3.0.1, PCI SPoC Test Requirements v1.1, PCI 3DS Core Security Standard v1.0, PCI P2PE Standard v3.2, PCI Contactless Payments on COTS v1.0, PCI PTS HSM Security Requirements v5.0, PCI PTS POI Security Requirements v7.0, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI 3DS SDK Security Standard v1.1, PCI Secure SLC Standard v1.1]
source_ref: ""
---

# Logging, Monitoring and Incident Response

This section reconciles how the PCI standards require entities to generate and protect audit logs, what those logs must contain, how long they are retained and how often they are reviewed, how systems and devices detect and respond to suspicious activity and critical-control failures, and how incidents, breaches and key compromises are planned for and reported. The general logging, monitoring and incident-response rules are near-identical across the corpus and are stated once. Retention values that legitimately differ by record class and facility scope are kept side by side. Five conflicts land here (C17-C21); each is reconciled below without silently merging the source values.

## Audit-log generation, protection and content

Audit logs must be enabled and active for all system components that handle account data and for all security functions, and every logged event must be linked to an individual user (DSS req 10.2.1, 3DS-Core v1.0 req 7.2.1-7.2.2, CP-Log v3.0.1 req 5.4a, CPoC v1.0 req 2.7.3). Each entry records at minimum: user identification, event type, date and time, success or failure indication, origination of the event, and the identity or name of the affected data, system, component or resource (DSS req 10.2.2, SPoC-Sec v1.1 req 2.6.3, 3DS-Core v1.0 req 7.2.3-7.2.4, SSS v2.0 req 4-1.7, MPoC v1.1 A.7).

Logs must be protected against unauthorized modification and deletion, must be backed up, and must be time-synchronized to a trusted time source such as International Atomic Time or UTC (DSS req 10.3.x and 10.6.1, CP-Log v3.0.1 req 5.4f, 3DS-Core v1.0 req 7.2.5, SPoC-Sec v1.1 req A.7.3 and A.7.5, CPoC v1.0 req A.7.5 and 2.7.5, MPoC v1.1 A.7).

Logs must never contain clear-text PIN blocks or sensitive authentication data; the same rule appears under different asset names across the corpus (PIN v3.1 req 4 and 4-1, SPoC-Sec v1.1 req 2.6.1, CPoC v1.0 req 2.7.2, 3DS-SDK v1.1 Table 2, SSS v2.0 req 3.x).

## General audit-log retention

General security audit and monitoring logs must be retained for at least one year, with a minimum of the most recent three months immediately available for analysis (DSS req 10.5.1, 3DS-Core v1.0 req 7.2.6, SPoC-Sec v1.1 req A.7.6, CPoC v1.0 req A.7.6, MPoC v1.1 req A.7.2.6, CP-Log v3.0.1 req 5.4e). For card production, CP-Log additionally requires daily backup with at least three months held online and one year held offline (CP-Log v3.0.1 req 5.4e).

## Audit-log review

Security-critical logs must be reviewed at least once daily. This covers all security events and all logs from components that store, process or transmit account data, and from critical or security-function systems (DSS req 10.4.1). Where the more granular card-production cadence applies, review is tiered: real-time for high-risk alerts, daily for IDS/IPS logs, weekly for wireless access points and authentication servers, and monthly for routers and user-account logs (CP-Log v3.0.1 req 5.4c). Across all scopes, logs must be monitored for anomalies and suspicious activity (SPoC-Sec v1.1 req A.7.4, TSP v1.0 req 7.1.1). The daily minimum and the tiered cadence differ only in granularity and do not contradict one another.

## Scope-specific log retention (legitimate variance)

Retention floors below apply to distinct record classes in distinct facility scopes and are all kept; they are not competing values for the same record.

### Scope: mobile provisioning and card-production audit trails

- Mobile-provisioning success and failure logs are retained for at least 45 days (CP-Log v3.0.1 req 3.9a).
- Card-production material and waste audit trails and production logs are retained for at least 24 months (CP-Phy v3.0.1 req 3.7.1f, req 3.7.1.2, req 3.10a, req 2.3.6.2h).

### Scope: card-production facility (CP-Phy)

- Visitor registration records retained at least 90 days (CP-Phy v3.0.1 req 1.3.1e).
- Access-control-system audit trail retained at least 3 months (CP-Phy v3.0.1 req 2.4.3.1d).
- Security-device inspection and battery-test logs retained at least 18 months (CP-Phy v3.0.1 req 2.4.7.1c, req 2.4.7.2).

### Scope: token data environment (TSP)

- Electronic access-control records retained at least 1 year (TSP v1.0 req 6.4.6).
- Access-control-system test reports retained at least 3 years (TSP v1.0 req 6.4.7).
- CCTV test records retained at least 2 years (TSP v1.0 req 6.3.1).
- Business-as-usual compliance records retained at least 12 months (TSP v1.0 req 8.3.3).

### Scope: P2PE decryption facility / key-injection facility

- Physical-access logs retained at least 3 years (P2PE v3.2 req 4D-4.3).
- Decryption-device critical-change logs and suspicious-activity records retained at least 1 year (P2PE v3.2 req 4C-1.1, req 4C-1.4).
- KIF key-loading PC access logs retained at least 3 years (PIN v3.1 req 13-9.3).

### Scope: PIN / P2PE device test and inspection records

- Records of device tests and inspections retained at least 1 year (PIN v3.1 req 29-4.4.4, req 31-1.6, P2PE v3.2 req 29-4.4.4).

### Scope: software (SSS)

Retention for software anomalous-behavior and sensitive-mode-access records is vendor-defined via documented risk analysis; if the period is configurable, the allowable range must be stated (SSS v2.0 req 4-1.7.6, req 5-3.3.4, SSS-SAI v1.0 Table A7). This is an objective-based standard that leaves the value to the vendor's risk analysis and is not a conflict with the prescriptive standards above.

## Monitoring and detection

Entities must detect, alert on and respond to suspicious activity, anomalies and failures of critical security controls, including firewalls and network security controls, IDS/IPS, file-integrity monitoring, anti-malware, physical and logical access controls, audit logging and segmentation (DSS req 10.7.x, SPoC-Sec v1.1 req A.2.3 and A.6.2, CPoC v1.0 req A.6.2, TSP v1.0 req 7.1.1 and 8.3.1, P2PE v3.2 req 3A-3.1 and 4C-1.2 to 4C-1.3, MPoC v1.1 3B-2). A documented methodology must provide timely identification of attack patterns with alerts to responsible personnel and a defined response procedure (TSP v1.0 req 7.1.1, SPoC-Sec v1.1 req A.7.7).

Device-resident logs must be sufficient to reconstruct a security incident; this device-capability facet complements the operational logging rules above (HSM v5.0 E3, POI v7.0 req 30-2, P2PE v3.2 req 4C-1.1).

COTS payment applications must transmit their logs securely to the back-end monitoring system and must not be able to disable logging; the CPoC app transmits its logs at least every 24 hours while executing and before processing any new transaction (CPoC v1.0 req 2.7.1, SPoC-Sec v1.1 req 2.6.1, MPoC v1.1 3B-2.3 and 1C-2.x). The 24-hour and pre-transaction cadence is a COTS-app-scope addition and is not in conflict with the general rule.

### Attestation and anti-tamper timing (COTS acceptance scope, legitimate variance)

These are distinct triggers on distinct scopes and all survive:

- Manual tamper-event review must be actioned within 48 hours or payment processing is auto-disabled (SPoC-Sec v1.1 req 3.2.7, CPoC v1.0 req 3.2.12, SPoC-Test v1.1 TC2.13 and TD4.3).
- Attestation with the attestation-and-monitoring (A&M) back-end is performed at startup and at least every 60 minutes of continuous operation (MPoC v1.1 req 1C-3.4).
- Payment acceptance is disabled after 24 hours without an A&M back-end response (MPoC v1.1 req 1F-2.4).

## Incident response

A documented incident-response plan must be maintained and ready to activate, covering roles and responsibilities, communication and contact strategy, containment and mitigation per incident type, business recovery and continuity, data backup, analysis of legal reporting obligations, coverage of all critical components, and adoption of payment-brand incident-response procedures (DSS req 12.10.1, 3DS-Core v1.0 req 7.1.1-7.1.2, MPoC v1.1 req A.7.1.3, SPoC-Sec v1.1 req A.6.1, CPoC v1.0 req A.6.1, CP-Log v3.0.1 req 2.3a, SLC v1.1 req 9.x, SSS v2.0 req 5-3). The plan must be reviewed and tested at least once every 12 months (DSS req 12.10.2, 3DS-Core v1.0 req 7.1.3, MPoC v1.1 req A.7.1.3, SPoC-Sec v1.1 req A.6.5, CPoC v1.0 req A.6.5). DSS additionally requires specific personnel designated to respond on a 24/7 basis (DSS req 12.10.3).

Physical loss or theft of card products must be reported to the payment brand (VPA), the issuer and law enforcement within 24 hours of discovery; this is a card-production physical-scope rule with no competing value (CP-Phy v3.0.1 req 3.4, req 3.11a).

## Reconciliation notes

**Reconciliation note (C17):** CP-Phy v3.0.1 req 2.4.6.4a and TSP v1.0 req 6.3.8 require CCTV / surveillance-video images be kept "at least 90 days," while PIN v3.1 req 6-3.9 and req 32-2.9.6 and P2PE require "at least 45 days" for the same record type and purpose. Decision: apply a 90-day floor for card-production and token-TDE facilities, and retain the 45-day floor only for the PIN/P2PE key-facility (KIF / CA-room) scope where those standards apply. The more protective 90-day value is the general rule, but the 45-day floor remains the explicit compliance bar for PIN-scope facilities and must stay visible for those assessments (human gate: confirm whether a single 90-day floor should be imposed across all scopes).

**Reconciliation note (C18):** SPoC-Sec v1.1 req A.6.3 and CPoC v1.0 req A.6.3 fix a maximum of 48 hours to respond to a critical-security-control failure, while DSS req 10.7.3 requires response "promptly" and TSP v1.0 req 8.3.1.1 requires response "in a timely manner," with no fixed number. Decision: treat 48 hours as the outer bound (prescriptive value) while keeping "promptly" as the objective for DSS and TSP scope. This is objective-based versus prescriptive rather than contradictory values, but it is surfaced because the same control-failure event is governed by both.

**Reconciliation note (C19):** CP-Log v3.0.1 req 2.3c requires written notification within 24 hours to the payment brand (VPA) and impacted issuers, with at least weekly investigation updates (CP-Log v3.0.1 req 2.3d). DSS req 12.10.1 requires the plan to include notification of payment brands and acquirers but sets no time window; 3DS-Core v1.0 req 7.1.2 requires payment-brand notification with no window; P2PE v3.2 req 3A-3.1 requires "immediate" notification of suspicious activity and req 3A-3.4 defers timeframes to each payment brand; MPoC v1.1 req A.7.1.3 and req 5A-1.3 require payment-brand notification and a compromise/incident communications plan. Decision: notify the acquirer and affected payment brand(s) and issuer(s) within 24 hours of a known or suspected compromise as the canonical floor (the CP-Log value), with weekly investigation updates, unless a specific payment brand mandates a shorter timeframe. Rationale: 24 hours is the only explicit numeric window and satisfies the "immediate/promptly" language of the others; the P2PE deferral clause already requires honoring stricter brand rules.

**Reconciliation note (C20):** CP-Log v3.0.1 req 7.13h requires the payment brand (VPA) be notified within 24 hours of a known or suspected key compromise, with the issuer notified immediately (CP-Log v3.0.1 req 7.13a); TSP v1.0 req 3.12.8 requires the CISO be notified within 24 hours, with the issuer notified immediately (TSP v1.0 req 3.12.1). CPoC v1.0 req 1.4.12, 3DS-Core v1.0 req 6.1.10 and SPoC-Sec v1.1 req 1.4.12 require named personnel be notified "immediately" with no fixed number; PIN v3.1 req 22-1.4 requires notification of sharing organizations. Decision: notify the internal owner (CISO / Key Manager) and any affected issuer immediately, and notify the payment brand within 24 hours of a known or suspected key compromise. Rationale: this harmonizes the "immediately" (internal and issuer) and "within 24 hours" (payment brand) clauses without weakening either; the 24-hour figure is the only external-notification number stated.

**Reconciliation note (C21):** key-management audit-log retention basis. CP-Log v3.0.1 req 7.12b and TSP v1.0 req 3.11.2 require key-management logs be retained "for at least the life span of the key(s)," while CPoC v1.0 req 1.4.10, PIN v3.1 req 26-1 and the CA-log rule PIN v3.1 req 25-6.1 (also P2PE) require retention for "at least two years subsequent to key destruction." Decision: adopt the stricter, event-anchored floor - retain key-management and key-access logs for at least the life of the key AND at least two years after the key is destroyed - which satisfies every source simultaneously. This is the same disagreement tracked as C2 in section 02 [Cryptographic Key Management](../02%20Cryptographic%20Key%20Management/Cryptographic%20Key%20Management.md); the union resolution here mirrors C2. See also section 02 Cryptographic Key Management (C2).

## Contributing standards

- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
