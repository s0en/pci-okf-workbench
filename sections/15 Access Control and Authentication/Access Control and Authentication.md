---
type: Section
title: Access Control and Authentication
description: Reconciled logical and physical access control, user authentication, MFA, and credential-policy requirements across the PCI corpus, kept per-scope where values differ.
resource: ""
tags: [pci, access-control, authentication, mfa, passwords]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: "15 Access Control and Authentication"
standards: [PCI DSS v4.0.1, PCI Card Production Logical Security Requirements v3.0.1, PCI Card Production Physical Security Requirements v3.0.1, PCI PTS HSM Security Requirements v5.0, PCI PIN Security Requirements v3.1, PCI P2PE Standard v3.2, PCI Token Service Provider Security Requirements v1.0, PCI SPoC Security Requirements v1.1, PCI SPoC MSR Annex v1.1, PCI SPoC Test Requirements v1.1, PCI Contactless Payments on COTS v1.0, PCI Mobile Payments on COTS v1.1, PCI 3DS Core Security Standard v1.0, PCI Secure Software Standard v2.0, PCI Secure Software Standard Sensitive Asset Identification v1.0, PCI Secure Software Standard v2.0 Summary of Changes, PCI Secure SLC Standard v1.1, PCI PTS POI Security Requirements v7.0]
source_ref: ""
---

# Access Control and Authentication

This section reconciles logical and physical access control and user
authentication across the PCI corpus. Every environment enforces the same core
intent - unique identity, least privilege, strong authentication, prompt
revocation - but prescriptive standards fix different numeric thresholds for
password length, lockout, expiry, history, and review cadence depending on the
environment. Objective-based standards leave those thresholds vendor-defined
through risk analysis. Where values genuinely differ by scope they are kept
side by side rather than collapsed, and each numeric conflict carries a
Reconciliation note (C25, C26, C27).

## Core logical access control (all scopes)

1. Every user is assigned a unique ID before access is granted; shared, group,
   or generic accounts are used only by exception and are managed
   (DSS req 8.2.1; DSS req 8.2.2; CP-Log req 6.1d; HSM req 6.1h;
   SPoC-Sec req A.4.3; CPoC req A.4.3; 3DS-Core req 5.2.2). Card-production and
   HSM systems add a dual-control emergency-password procedure for any shared
   privileged credential (CP-Log req 6.1i to req 6.1l; HSM req 6.1i to req 6.1l).
2. Access is granted on least-privilege and need-to-know by job function, with
   documented approval by authorized personnel and a default deny-all posture
   (DSS req 7.2.1 to req 7.3.3; CP-Log req 6.1d and req 6.1g; SPoC-Sec req A.4.1;
   CPoC req A.4.1; 3DS-Core req 5.1.3; TSP req 4.1.1; SLC req 7.2).
3. Access for terminated personnel is revoked immediately; accounts are locked
   immediately when a user leaves or a credential is known or suspected
   compromised (DSS req 8.2.5; CP-Log req 6.4d and req 6.4e).
4. Inactive user accounts are removed or disabled within 90 days of inactivity
   (DSS req 8.2.6; CP-Log req 6.4a; 3DS-Core req 5.2.4 requires removal or
   disable without fixing a value).
5. Third-party and remote-access accounts are enabled only when needed and
   monitored while in use (DSS req 8.2.3; DSS req 8.2.7; SPoC-Sec req A.4.6;
   CPoC req A.4.6; 3DS-Core req 5.2.5; HSM req 6.1f).
6. Application and system (non-interactive) account credentials are managed,
   restricted from interactive use unless needed, not hard-coded, and protected
   against misuse (DSS req 8.6.1 to req 8.6.3; CP-Log req 7.1g; MPoC req 1A-6.2).

## Periodic access review

Legitimate variance by scope: the same recurring control (review of all user
accounts and access privileges) is fixed at different intervals by different
standards.

### Scope: DSS-aligned, token data environment, and monitoring environments

Review all user accounts and assigned access privileges at least once every six
months (DSS req 7.2.4; SPoC-Sec req A.4.8; CPoC req A.4.8; TSP req 4.1.2).

### Scope: card production and HSM / key-management

Validate all system access at least quarterly (CP-Log req 6.1m; HSM req 6.1m;
P2PE req 4D).

**Reconciliation note (C27, review cadence):** DSS req 7.2.4, SPoC-Sec req
A.4.8, CPoC req A.4.8, and TSP req 4.1.2 fix "at least every six months"; CP-Log
req 6.1m, HSM req 6.1m, and P2PE req 4D (Hybrid Host System) fix "quarterly" for
the same recurring access review. Decision: treat six months as the baseline
maximum interval and keep quarterly as the tighter obligation for the
CP-Log/HSM/P2PE-Hybrid scopes. Quarterly satisfies the six-month baseline; do
not relax those scopes to six months.

## Authentication factors and MFA

Legitimate variance by scope: MFA obligations differ because the protected
environments and entities differ.

- All access requires at least one authentication factor (knowledge, possession,
  or inherence); factors are rendered unreadable in transit and storage; and
  identity is verified before any factor is changed (DSS req 8.3.1 to req 8.3.3;
  3DS-Core req 5.3.1 requires strong authentication without specifying a method).

### Scope: cardholder data environment (DSS)

MFA for all non-console administrative access into the CDE, for all non-console
access into the CDE, and for all remote access originating outside the network
that could reach the CDE (DSS req 8.4.1; DSS req 8.4.2; DSS req 8.4.3). MFA
systems resist replay, cannot be bypassed, and require success of at least two
different factor types (DSS req 8.5.1).

### Scope: back-end monitoring environment (SPoC / CPoC / MPoC)

MFA for all user access to system components in the monitoring environment
(SPoC-Sec req A.4.7; CPoC req A.4.7; MPoC A.4-equivalent).

### Scope: token data environment (TSP)

MFA for all administrative access into and within the TDE (TSP req 5.1.1).

### Scope: HSM systems

MFA for all non-console administrative access and for all remote network access
(HSM req 6.1e; HSM req 6.1f).

### Scope: online CA / key-management

MFA for non-console access to online CA operations (PIN req 25-3.3).

### Scope: P2PE Hybrid Host System

MFA within the scope of Req 4D (P2PE req 4D).

## Password and passphrase policy

The prescriptive standards fix different numeric values for password length,
lockout threshold, expiry, and history depending on scope. Each per-scope block
below keeps its own values; the three numeric conflicts are reconciled in the
notes that follow.

### Scope: DSS-aligned and card production (baseline)

- Minimum length 12 characters, with an 8-character floor only where a system
  cannot support 12, containing numeric and alphabetic characters
  (DSS req 8.3.6; CP-Log req 6.2.2d).
- If a password is the only authentication factor, it is changed at least once
  every 90 days, or the account security posture is dynamically analyzed
  (DSS req 8.3.9); card production fixes a hard maximum life of 90 days and a
  minimum life of at least one day (CP-Log req 6.2.2h).
- A new password cannot match any of the last four passwords used
  (DSS req 8.3.7; CP-Log req 6.2.2h).
- Newly issued or reset passwords are unique per user, are forced to change on
  first use, and expire if unused within 24 hours (DSS req 8.3.5;
  CP-Log req 6.2.2; TSP req 5.2.1).
- Lock out after not more than 10 invalid attempts (DSS) or 6 invalid attempts
  (card production); lockout lasts at least 30 minutes or until the user's
  identity is confirmed (DSS req 8.3.4; CP-Log req 6.4b).

### Scope: key-management / online CA (PIN Annex A, carried by P2PE Req 25.8)

- Minimum length 8 characters, mixed alphabetic, numeric, and special
  characters, or a NIST SP 800-63B equivalent (PIN req 25-8.4; P2PE req 25.8).
- Expiry not more than 90 days; minimum life at least one day (PIN req 25-8.3;
  P2PE req 25.8).
- Lock out after not more than 5 invalid attempts (PIN req 25-8.5;
  P2PE req 25.8).
- Password history prevents reuse within the last 12 months (PIN req 25-8.6;
  P2PE req 25.8).
- Logon-token PIN or passphrase at least 8 decimal digits, or equivalent
  (PIN req 25-8.9; P2PE req 25.8).

### Scope: P2PE Hybrid Host System (Req 4D)

- Password changed at least every 30 days; minimum length 8 characters; lockout
  after not more than 5 attempts; logon-token PIN at least 10 alphanumeric
  characters; idle-session timeout 15 minutes; access review quarterly
  (P2PE req 4D).

### Scope: legacy token data environment (TSP)

- Minimum length 7 characters, containing at least three of upper-case,
  lower-case, numeric, and special characters; not displayed on entry
  (TSP req 5.2.2; TSP req 5.2.3). Logon-token PIN or passphrase strength follows
  the key-management scope above.

**Reconciliation note (C25, minimum length):** DSS req 8.3.6 and CP-Log req
6.2.2d require "12 characters (8 if unsupported)"; PIN req 25-8.4 and P2PE req
25.8 require "8 characters"; TSP req 5.2.2 requires "7 characters". Decision:
adopt 12 as the baseline, retain an 8-character floor for constrained systems
and for the key-management/CA scope, and raise TSP's legacy 7-character value to
8 to align with PIN (7 is the weakest legacy low; converge upward).

**Reconciliation note (C26, lockout threshold):** DSS req 8.3.4 fixes "not more
than 10"; CP-Log req 6.4b fixes "maximum 6"; PIN req 25-8.5, P2PE req 25.8, and
P2PE req 4D fix "not more than 5". Decision: keep 10 as the DSS baseline and keep
the tighter values 5 (key-management/CA and P2PE) and 6 (card production) for
their scopes, since a lower threshold always satisfies the higher baseline.

**Reconciliation note (C27, expiry and history):** DSS fixes expiry at 90 days
(DSS req 8.3.9) and history at the last 4 passwords (DSS req 8.3.7); the P2PE
Hybrid Host System fixes expiry at 30 days (P2PE req 4D); PIN req 25-8.6 and P2PE
req 25.8 fix history as no reuse within a 12-month window. Decision: keep 90 days
and last-4 as the baseline, keep 30-day expiry for the P2PE Hybrid Host scope
(tighter scope), and keep the 12-month history window for the key-management/CA
scope; where both a count and a window apply, enforce the stricter. (This
reconciliation note also covers the review-cadence split above under the same
conflict C27.)

## Session controls

- Idle sessions re-authenticate or lock after 15 minutes of inactivity
  (DSS req 8.2.8; CP-Log req 6.3a; P2PE req 4D). Where equipment cannot
  automatically log off, manual log-out is required (CP-Log req 6.3b).
- Objective-based standards require mechanisms that support session-timeout and
  inactivity rules but leave the interval vendor-defined through risk analysis
  (SPoC-Sec req A.4.5; CPoC req A.4.5; SSS req 4-1.x; 3DS-Core req 5.2.4).

Note (objective-based vs prescriptive): 3DS-Core (req 5.2.4), the SSS family
(SSS, SSS-SAI, SSS-SOC), the SLC standard (SLC req 7.2), and the SPoC/CPoC
monitoring-environment appendices deliberately leave lockout threshold, lockout
duration, and session timeout vendor-defined through risk analysis (SSS states
no fixed numeric values), whereas DSS, CP-Log, TSP, PIN, and P2PE prescribe
numbers. Under the decision rule this is legitimate variance (objective-based vs
prescriptive), not a conflict.

## Physical access authorization

Legitimate variance, physical facet: physical access to sensitive environments
is authorized by job function, individually identified, and (for high-security
areas) enforced under dual presence.

- Card-production high-security areas require a minimum of two authorized staff
  whenever the area is occupied, with single-occupancy alarms
  (CP-Phy req 2.3.4.1b; CP-Phy req 2.3.4.5a); access to the HSA and to
  cloud-provisioning functions requires approval by both the physical security
  manager and the production manager (CP-Phy req 1.3d).
- Token data environment entry uses MFA and one-person-at-a-time controls
  (TSP req 6.2.5; TSP req 6.2.6).
- DSS Req 9 governs physical access to the CDE, including authorization and
  individual identification (DSS req 9.2.1 to req 9.3.3).

## Device, service, and channel authentication

Legitimate variance, machine authentication: non-human authentication is kept as
a distinct sub-block because it is cryptographic entity authentication, not human
password policy.

- Remote administration and sensitive-service access are cryptographically
  authenticated and denied if the identity cannot be confirmed (POI B22; HSM E3;
  HSM E4; SPoC-MSR K9; SPoC-MSR K22; SPoC-Test TD1).
- Secure channels between components use mutual authentication with
  man-in-the-middle and replay protection and unique per-session keys
  (SPoC-Sec req 4.1; SPoC-Sec req 4.2.2; SPoC-Test TD2.3; POI D9; POI D11).

## Contributing standards

- [PCI DSS v4.0.1](../../standards/PCI-DSS.md)
- [PCI Card Production Logical Security Requirements v3.0.1](../../standards/Card-Production-Logical-Security.md)
- [PCI Card Production Physical Security Requirements v3.0.1](../../standards/Card-Production-Physical-Security.md)
- [PCI PTS HSM Security Requirements v5.0](../../standards/PTS-HSM-Security-Requirements.md)
- [PCI PIN Security Requirements v3.1](../../standards/PIN-Security-Requirements.md)
- [PCI P2PE Standard v3.2](../../standards/P2PE-Standard.md)
- [PCI Token Service Provider Security Requirements v1.0](../../standards/Token-Service-Provider-Requirements.md)
- [PCI SPoC Security Requirements v1.1](../../standards/SPoC-Security-Requirements.md)
- [PCI SPoC MSR Annex v1.1](../../standards/SPoC-MSR-Annex.md)
- [PCI SPoC Test Requirements v1.1](../../standards/SPoC-Test-Requirements.md)
- [PCI Contactless Payments on COTS v1.0](../../standards/Contactless-Payments-on-COTS.md)
- [PCI Mobile Payments on COTS v1.1](../../standards/Mobile-Payments-on-COTS.md)
- [PCI 3DS Core Security Standard v1.0](../../standards/3DS-Core-Security-Standard.md)
- [PCI Secure Software Standard v2.0](../../standards/Secure-Software-Standard.md)
- [PCI Secure Software Standard Sensitive Asset Identification v1.0](../../standards/Secure-Software-Sensitive-Asset-Identification.md)
- [PCI Secure Software Standard v2.0 Summary of Changes](../../standards/Secure-Software-Summary-of-Changes.md)
- [PCI Secure SLC Standard v1.1](../../standards/Secure-SLC-Standard.md)
- [PCI PTS POI Security Requirements v7.0](../../standards/PTS-POI-Security-Requirements.md)
