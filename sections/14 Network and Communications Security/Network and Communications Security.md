---
type: Section
title: Network and Communications Security
description: Reconciled network segmentation, transport security, remote access, wireless, and inter-component secure-channel controls across the PCI corpus.
resource: ""
tags: [pci, network, tls, segmentation, remote-access]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "14 Network and Communications Security"
standards: [PCI DSS v4.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI Card Production Logical Security Requirements v3.0.1, PCI PTS POI Security Requirements v7.0, PCI PTS HSM Security Requirements v5.0, PCI PIN Security Requirements v3.1, PCI P2PE Standard v3.2, PCI Token Service Provider Security Requirements v1.0, PCI 3DS Core Security Standard v1.0, PCI 3DS SDK Security Standard v1.1, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Mobile Payments on COTS v1.1, PCI Contactless Payments on COTS v1.0, PCI SPoC Security Requirements v1.1, PCI SPoC Test Requirements v1.1, PCI SPoC MSR Annex v1.1]
source_ref: ""
---

# Network and Communications Security

This section reconciles how the PCI corpus protects networks and data in transit: isolating trusted from untrusted networks, securing transport with strong cryptography, governing firewall and network security control rulesets, controlling remote and VPN access, restricting wireless, and establishing secure channels between software and COTS components. Where standards fix different numeric values for the same control, both are preserved and the accepted conflict decision is recorded inline.

## General network and communications security

Isolate trusted networks from untrusted networks with network security controls; restrict inbound and outbound traffic to only what is necessary and deny all other traffic by default (DSS req 1.3.1, DSS req 1.3.2, DSS req 1.4.1, DSS req 1.4.2, 3DS-Core v1.0 req 2.1.3, 3DS-Core v1.0 req 2.1.4). Systems that store account data must not be directly accessible from untrusted networks (DSS req 1.4.4). Dedicated personalization and decryption networks are isolated from general corporate networks (CP-Log v3.0.1 req 4.1.1, CP-Log v3.0.1 req 4.2, CP-Phy v3.0.1 App C.5.4, P2PE v3.2 req MM-A-2.1, P2PE v3.2 req MM-B-1.1, CPoC v1.0 req A.2.1).

Apply anti-spoofing measures and limit disclosure of internal IP addresses and routing information to authorized parties, using NAT or IP masquerading where appropriate (DSS req 1.4.3, DSS req 1.4.5, CP-Log v3.0.1 req 4.4.2d, CP-Log v3.0.1 req 4.4.2f, CP-Phy v3.0.1 App C.5.4).

Use strong cryptography and secure protocols to protect account data and sensitive assets whenever transmitted over open, public, or untrusted networks, including via end-user messaging technologies such as email, IM, SMS, and chat (DSS req 4.2.1, DSS req 4.2.2, SSS v2.0 req 6-2.3). Only trusted keys and certificates are accepted and certificate validity is confirmed (DSS req 4.2.1).

Deploy and continuously monitor mechanisms that detect, alert on, and block known and unknown network attacks at the environment perimeter and at critical points (DSS req 11.5.1, 3DS-Core v1.0 req 2.2.1, 3DS-Core v1.0 req 2.2.2, CPoC v1.0 req A.2.4).

## Transport security and minimum TLS version

TLS is the required transport-security protocol. SSL and early TLS (TLS 1.0 and TLS 1.1) are prohibited, and negotiated fallback or downgrade to insecure versions or cipher suites is not permitted (DSS req 4.2.1, CP-Phy v3.0.1 App C.5.6.3, CP-Log v3.0.1 req 4.6.2c, 3DS-Core v1.0 req 5.2.2, SSS v2.0 req 6-2.2.7, MPoC v1.1 req 1A-5.6, CPoC v1.0 req 1.5.4, SPoC-Sec v1.1 req 4.2.5).

Per-scope minimum version:

- POI devices implementing an IP stack: TLS 1.3 or higher (POI v7.0 p.2).
- Card-production networks and remote access: a floor of TLS 1.2, with SSL and TLS 1.0/1.1 prohibited (CP-Phy v3.0.1 App C.5.6.3, CP-Log v3.0.1 req 4.6.2c).
- 3DS component communications (ACS, DS, 3DSS): only approved TLS versions and cipher suites per Annex D of the current EMV 3DS Protocol and Core Functions Specification, with configurations that must not roll back to unapproved versions (3DS-Core v1.0 req 5.3.1, 3DS-Core v1.0 req 5.3.3).
- COTS and mobile acceptance solutions (CPoC, MPoC, SPoC): objective-based, using recent and secure versions of TLS with cipher suites that enforce strong cryptography (CPoC v1.0 secure-channel guidance, MPoC v1.1 App C secure-channel).

**Reconciliation note (C22):** The minimum TLS version differs across docs for the same underlying purpose (protect communications in transit). Values quoted: "TLS 1.3 or higher" (POI v7.0 p.2) vs an implied floor of "TLS 1.2" from "SSL and TLS 1.0/1.1 are expressly prohibited" (CP-Log v3.0.1 req 4.6.2c, CP-Phy v3.0.1 App C.5.6.3) vs "approved versions per EMV 3DS Annex D" (3DS-Core v1.0 req 5.3.1) vs "recent and secure versions of TLS" (CPoC v1.0, MPoC v1.1, objective-based, no fixed number). Decision: adopt TLS 1.2 as the universal baseline floor; require TLS 1.3 or higher where the POI IP-stack scope applies; treat the objective-based COTS wording as "at least the baseline, prefer latest" rather than a separate lower bar. The POI 1.3+ requirement and the CP 1.2 floor are a genuine version-value conflict for overlapping IP-communications scope and require a human decision before this becomes a single normative number; the device-class scope is the legitimate-variance axis.

### Scope: legacy card-present POI (labelled variance)

Existing card-present point-of-sale POI terminals still using SSL or early TLS may remain in service only if confirmed not susceptible to known SSL/TLS exploits, with a documented Risk Mitigation and Migration Plan maintained by service providers (DSS req A2.1, DSS req A2.1.2, DSS req A2.1.3). This is a narrow legacy carve-out and does not relax the SSL/early-TLS prohibition above for new deployments.

## Firewall and network security control ruleset governance

Document, authorize, and maintain network device and firewall configurations and rulesets with business justification, and secure configuration files against unauthorized change (DSS req 1.2.8, CP-Log v3.0.1 req 4.3a, CP-Log v3.0.1 req 4.3b). Deploy firewalls between trusted and untrusted networks and between any wireless network and the CDE (DSS req 1.3.3, CP-Log v3.0.1 req 4.4.1).

**Reconciliation note (C23):** The ruleset review cadence differs for the same purpose (periodic review of network access control rulesets). Values quoted: "at least once every six months" (DSS req 1.2.7) vs "monthly, or quarterly with review after every configuration change" (CP-Phy v3.0.1 App C.5.4, CP-Log v3.0.1 req 4.4.1g) vs "at least quarterly" (CPoC v1.0 req A.2.2). Decision: adopt the strictest applicable cadence for the environment - monthly for card-production networks; at least six-monthly for the general CDE per the DSS baseline. The choice of a single global number is human-gated.

## Remote access and VPN

Restrict remote and non-console access to authorized administrative purposes from approved locations, prohibit personally owned hardware where required, and require a VPN using IPSec (tunnel mode, no aggressive mode, CA certificates, ESP, and PFS via IKE) or TLS (CP-Log v3.0.1 req 4.6.1a, CP-Log v3.0.1 req 4.6.2a, CP-Log v3.0.1 req 4.6.2l, CP-Phy v3.0.1 App C.5.6.3, TSP v1.0 req 2.7.7, P2PE v3.2 req 4D-3.1, DSS req 1.5.1). All VPNs providing access to the 3DE must protect against eavesdropping, replay, and MITM (3DS-Core v1.0 req 4.5.1).

Require multi-factor authentication for all remote and VPN connections (CP-Log v3.0.1 req 4.6.2g, CP-Phy v3.0.1 App C.5.6.3, TSP v1.0 req 2.7.3, 3DS-Core v1.0 req 4.3.1). Decline access after three consecutive unsuccessful attempts, with counters reset only by an authorized individual after identity validation (CP-Log v3.0.1 req 4.6.2h, CP-Log v3.0.1 req 4.6.2i, CP-Phy v3.0.1 App C.5.6.3, TSP v1.0 req 2.7.4, TSP v1.0 req 2.7.5). Log remote access and review the logs at least weekly (CP-Log v3.0.1 req 4.6.2k, CP-Phy v3.0.1 App C.5.6.3, TSP v1.0 req 2.7.6).

**Reconciliation note (C24):** The remote-access inactivity timeout differs for the same purpose (idle privileged-session timeout). Values quoted: "within five minutes" (CP-Phy v3.0.1 App C.5.6.3, CP-Log v3.0.1 req 4.6.2j) vs "15 minutes" (P2PE v3.2 req 4D-3.7). Decision: apply 5 minutes for card-production remote access and 15 minutes for P2PE decryption-environment non-console access; confirm whether the device-class distinction justifies keeping both values or whether a single floor applies. Human-gated.

## Wireless

Wireless controls are genuinely scoped by device class, so both positions are kept.

### Scope: general CDE

Wireless is permitted only with industry best-practice strong cryptography for authentication and transmission, firewalls between the wireless network and the CDE, and detection of rogue wireless access points at least once every three months (DSS req 1.3.3, DSS req 4.2.1.2, DSS req 11.2.1).

### Scope: 3DS components, TDE/HSM, and P2PE decryption environments

Wireless is prohibited outright (3DS-Core v1.0 req 4.4.1, TSP v1.0 req 2.8.1, P2PE v3.2 req MM-A-2.3). TDE wireless scans are performed at least monthly (TSP v1.0 req 2.8.2).

## Inter-component secure channels (software and COTS acceptance)

A secure channel must exist between each physically or logically disparate component. Each channel provides mutual authentication to uniquely identify each component before exchanging sensitive assets and protects against MITM and replay attacks (MPoC v1.1 req 1A-5.5, CPoC v1.0 req 1.5.2, SPoC-Sec v1.1 req 4.2.2, SSS v2.0 req 6-2.2.5, TSP v1.0 req 2.6.4, TSP v1.0 req 2.6.5). Secret or private keys establishing a secure channel are unique per session except by chance and are kept separate from data-encryption keys (MPoC v1.1 req 1A-5.3, CPoC v1.0 req 1.5.3, SPoC-Sec v1.1 req 4.2.3, SSS v2.0 req 6-2.2.6). Channels prevent downgrade attacks (MPoC v1.1 req 1A-5.6, SPoC-Sec v1.1 req 4.2.5, SSS v2.0 req 6-2.2.7).

Sensitive assets are encrypted and authenticated at the data level during transport and are not protected solely by the secure channel, except where platform-based attestation applies (MPoC v1.1 req 1A-5.7, SSS v2.0 req 6-2, SSS v2.0 req 6-2.1). Assets sent via end-user messaging technologies are protected with strong cryptography (SSS v2.0 req 6-2.3). Sensitive-asset identification for these channels follows the associated guidance (SSS-SAI v1.0).

## Link-level and HSM remote-administration channels

Unique secret keys are used per identifiable link between the host systems of two organizations or between logically separate systems, and are not shared with any other organization or system (PIN v3.1 req 17, PIN v3.1 req 17-1). POIs communicate only with CAs for certificate signing and with KDHs for key management, transaction, and certificate-status purposes (PIN v3.1 req 18-4, PIN v3.1 req 18-5).

### Scope: HSM remote administration (labelled variance)

Cryptography used for remote administration of an HSM provides at least 128 bits of security, and the protocol provides forward secrecy and mutual authenticity (HSM v5.0 req E4). Non-console access to HSMs must meet the TSP secure-channel requirements and prevent MITM and replay attacks (TSP v1.0 req 2.6.4, TSP v1.0 req 2.6.8).

## Contributing standards

- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI 3DS SDK Security Standard v1.1](../../standards/3DS-SDK-Security-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
