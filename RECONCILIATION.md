---
type: Index
title: Reconciliation Report
description: Phase 2 de-duplication and conflict report across 20 PCI standards. Human review gate before canonical section bodies are written.
resource: ""
tags: [okf, reconciliation, pci]
timestamp: 2026-08-16T00:00:00Z
owner: "Softspace (nicholas.lim@softspace.com.my)"
status: review
version: 1.0.0
branch: sections
section: null
standards: []
source_ref: ""
---

# Reconciliation Report

Domain: PCI SSC security standards. 20 source documents reconciled into 15
canonical sections. This is the Phase 2 HUMAN GATE. Nothing below silently
resolves a conflict: every disagreement records both values and a PROPOSED
resolution for a human to accept or override. All 27 conflicts below were
reviewed and their proposed resolutions accepted; each is now recorded as a
Reconciliation note in the relevant canonical section page. Full per-cluster
classification tables live alongside the bundle in `../okf-work/recon/NN.md`
(one file per canonical section).

## How to read this

- **DUPLICATE** - same rule in many docs, collapsed to one canonical statement.
- **CONSISTENT-COMPLEMENTARY** - different facets merged into one statement.
- **LEGITIMATE-VARIANCE** - genuinely scoped differences, both kept and labelled
  by scope (device class, entity type, attended vs unattended, and similar).
- **CONFLICT** - same purpose AND same scope, different value. Listed in full
  below. THESE NEED YOUR DECISION.

## Corpus totals

- Source documents: 20
- Canonical sections: 15
- Duplicate clusters collapsed: ~132
- Consistent-complementary merges: ~75
- Legitimate-variance blocks kept: ~71
- CONFLICTS flagged for human decision: 27 (listed below)

## Per-section summary

| NN | Canonical section | Dup | Comp | Var | CONFLICTS |
|----|-------------------|-----|------|-----|-----------|
| 01 | [Governance, Scope and Roles](sections/01%20Governance%20Scope%20and%20Roles/Governance%20Scope%20and%20Roles.md) | 4 | 3 | 4 | 0 |
| 02 | [Cryptographic Key Management](sections/02%20Cryptographic%20Key%20Management/Cryptographic%20Key%20Management.md) | 26 | 5 | 7 | 3 |
| 03 | [Cryptographic Algorithms and Key Strengths](sections/03%20Cryptographic%20Algorithms%20and%20Key%20Strengths/Cryptographic%20Algorithms%20and%20Key%20Strengths.md) | 6 | 3 | 7 | 2 (1 shared with 02) |
| 04 | [PIN Protection and Processing](sections/04%20PIN%20Protection%20and%20Processing/PIN%20Protection%20and%20Processing.md) | 8 | 6 | 6 | 0 |
| 05 | [Account Data Protection, Storage and Retention](sections/05%20Account%20Data%20Protection%20Storage%20and%20Retention/Account%20Data%20Protection%20Storage%20and%20Retention.md) | 5 | 8 | 3 | 1 |
| 06 | [Physical Security and Tamper Response](sections/06%20Physical%20Security%20and%20Tamper%20Response/Physical%20Security%20and%20Tamper%20Response.md) | 8 | 5 | 6 | 4 |
| 07 | [Device and Hardware Security](sections/07%20Device%20and%20Hardware%20Security/Device%20and%20Hardware%20Security.md) | 6 | 6 | 6 | 1 |
| 08 | [Secure Software Lifecycle](sections/08%20Secure%20Software%20Lifecycle/Secure%20Software%20Lifecycle.md) | 10 | 9 | 4 | 1 |
| 09 | [Software and Application Security Controls](sections/09%20Software%20and%20Application%20Security%20Controls/Software%20and%20Application%20Security%20Controls.md) | 6 | 7 | 2 | 1 |
| 10 | [COTS and Mobile Payment Acceptance](sections/10%20COTS%20and%20Mobile%20Payment%20Acceptance/COTS%20and%20Mobile%20Payment%20Acceptance.md) | 14 | 3 | 7 | 0 |
| 11 | [Attestation, Testing, Evaluation and Listing](sections/11%20Attestation%20Testing%20Evaluation%20and%20Listing/Attestation%20Testing%20Evaluation%20and%20Listing.md) | 8 | 4 | 2 | 2 |
| 12 | [Vendor, Third-Party and TSP Obligations](sections/12%20Vendor%20Third-Party%20and%20TSP%20Obligations/Vendor%20Third-Party%20and%20TSP%20Obligations.md) | 8 | 3 | 3 | 1 |
| 13 | [Logging, Monitoring and Incident Response](sections/13%20Logging%20Monitoring%20and%20Incident%20Response/Logging%20Monitoring%20and%20Incident%20Response.md) | 7 | 4 | 6 | 5 (1 shared with 02) |
| 14 | [Network and Communications Security](sections/14%20Network%20and%20Communications%20Security/Network%20and%20Communications%20Security.md) | 8 | 4 | 4 | 3 |
| 15 | [Access Control and Authentication](sections/15%20Access%20Control%20and%20Authentication/Access%20Control%20and%20Authentication.md) | 8 | 5 | 6 | 5 |

## CONFLICTS - decisions required (27)

Each row: the disagreeing values with locators, and a proposed resolution with a
one-line rationale. Accept, override, or ask for detail. Nothing is applied to
the canonical section bodies until you confirm.

### 02 Cryptographic Key Management

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C1 | Key-destruction affidavit retention | min 2 years (PIN req 24-2.2; P2PE req 24-2.2) | kept indefinitely (CP-Log req 7.11j; TSP req 3.10.10) | 2 years as floor; indefinite where card-production/tokenization standards apply | Same record, different retention floor. Longer is safe; keep both by scope |
| C2 | Key-mgmt audit-log retention (see also C21) | 2 years after key destruction (PIN req 26-1; P2PE req 26-1; CPoC req 1.4.10) | life span of the key (CP-Log req 7.12b; TSP req 3.11.2) | Retain for life of key AND at least 2 years after destruction (union) | Union satisfies every source without weakening any |
| C3 | KEK strength floor (see also C5) | KEK at least as strong as the key it protects, no lower bound (PIN, P2PE, SSS req 8-4) | KEK may be weaker but must give at least 128-bit strength (MPoC req 1A-4.8) | Adopt equal-or-greater as canonical; admit MPoC phrasing only where protected key is <= 128-bit; flag to owner | MPoC wording could permit a weaker KEK in principle |

### 03 Cryptographic Algorithms and Key Strengths

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C4 | TDEA symmetric minimum | key size 112, double-length (PIN Annex C; CP-Log Annex A) | 168, triple-length = 112-bit effective (P2PE Annex C; MPoC App E) | Canonicalize as triple-length, 168-bit key = 112-bit effective strength; read PIN 112 as effective strength | Reconciles wording; avoids endorsing 2-key TDEA |
| C5 | KEK strength (shared with C3) | equal-or-greater than protected key (PIN, P2PE, HSM, TSP, SSS) | at least 128-bit (MPoC req 1A-4.8) | Same as C3 | Same underlying disagreement, tracked once |

### 05 Account Data Protection, Storage and Retention

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C6 | Cardholder data retention period | entity-defined period with business justification, no numeric cap (DSS req 3.2.1) | delete within 30 days of personalization; issuer-authorized retention capped at 6 months; authorization valid max 2 years (CP-Log req 3.5b) | Variance by scope: DSS entity-defined baseline; CP-Log 30-day / 6-month-cap / 2-year-authorization binds whenever the entity does card production or provisioning. Confirm card production is in scope | Different entity classes; both must survive |

### 06 Physical Security and Tamper Response

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C7 | Facility backup power | 48 hours (CP-Phy req 2.2c / 2.4.3b) | 2 hours (TSP req 6.3.4 / 6.4.3) | Keep both as facility-class variance; adopt 48h as floor if unified | Card-production vault vs token data centre |
| C8 | CCTV frame rate | at least 4 fps (CP-Phy req 2.4.6.2a; TSP req 6.3.5) | 5 frames per 3 seconds, about 1.67 fps (PIN req 32-2.9.2) | 4 fps canonical; PIN CA-facility keeps its rate; flag whether to raise | Same control, different minimum |
| C9 | Lone-occupancy alarm | fewer than 2 staff within 60 s (CP-Phy req 2.3.4.5a) | one person more than 30 s (PIN req 32-2.7 / 32-9.6) | Adopt stricter 30 s floor; note CP-Phy 60 s as card-production scope | Stricter is safer |
| C10 | Physical access-log retention | at least 3 years (P2PE req 4D-4.3) | at least 1 year (TSP req 6.4.6) vs at least 3 months (CP-Phy req 2.4.3.1d) | 3 years strictest floor; others as scoped minimums | Same record type, three floors |

### 07 Device and Hardware Security

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C11 | HSM approval level | FIPS 140-2 or 140-3 Level 3+ (P2PE also allows Level 4), or PCI PTS HSM (PIN req 1-3; CP-Log req 7.14c; P2PE req 1-3) | FIPS 140-2 Level 3 only (no 140-3), or PCI PTS HSM (TSP req 3.1.1; SPoC-Sec req 5.1.3; 3DS-Core req P2-6) | Canonical: PCI PTS HSM OR FIPS 140-2/140-3 overall Level 3 or higher; confirm 140-3 acceptable where older 140-2-only text appears | 140-3 supersedes 140-2; older docs predate it |

### 08 Secure Software Lifecycle

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C12 | Critical/high vuln + patch remediation SLA | within one month (DSS req 6.3.3; 3DS-Core req 4.2.7; MPoC A.4.2.7) | critical Internet-facing within 7 business days, max 30 business days with sign-off (CP-Log req 5.3j; CP-Phy App B.6); to POI within 30 days (P2PE req 1B-3.3); risk-based vendor-defined (SLC req 4.2; SSS; 3DS-SDK) | Split by scope; where internet-facing DSS/3DS systems run inside a card-production facility, adopt the stricter 7-business-day rule | Genuinely different populations; residual clash resolved to stricter |

### 09 Software and Application Security Controls

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C13 | White-box crypto change cadence | at least monthly (CPoC req 2.2.3; SPoC-Sec req 2.5.6) | objective-based, shorter than estimated time to reverse-engineer (MPoC req 1B-2.4) | Replace at least monthly AND before estimated time-to-break, whichever is sooner | Monthly floor plus objective ceiling honours both |

### 11 Attestation, Testing, Evaluation and Listing

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C14 | Attack-costing pass threshold | any Low monitor rating = immediate fail, qualitative (SPoC-Test App B; CPoC App B) | at least 25 points (MPoC App B) | Retain each standard's own threshold labelled by standard; do not normalize | Scales are not numerically interchangeable |
| C15 | Assessment-recency window for leveraged evidence | 12 months for leveraged DSS/AoC (3DS-Core App B; SPoC-Test req TE1.4) | 36 months plus annual attestation for Secure SLC listing reliance (MPoC App D) | Variance by evidence type (DSS/AoC 12mo; SLC listing 36mo+attestation); flag misapplication risk | Different evidence, easy to confuse |

### 12 Vendor, Third-Party and TSP Obligations

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C16 | Third-party compliance-monitoring frequency | at least once every 12 months (DSS req 12.8.4) | periodically, entity-defined, risk-supported (3DS-Core req 2.4.4) | Adopt DSS 12-month floor as baseline; allow shorter where risk analysis requires | Prescriptive floor plus risk-based tightening |

### 13 Logging, Monitoring and Incident Response

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C17 | CCTV retention | at least 90 days (CP-Phy req 2.4.6.4a; TSP req 6.3.8) | at least 45 days (PIN req 6-3.9 / 32-2.9.6; P2PE) | 90-day floor for card-production and TDE; 45-day floor for PIN/P2PE key-facility scope | Same control, different floors by facility |
| C18 | Critical-control-failure response | within 48 hours (SPoC-Sec req A.6.3; CPoC req A.6.3) | promptly, no number (DSS req 10.7.3; TSP req 8.3.1.1) | 48h as outer bound; promptly as objective for DSS/TSP scope | Prescriptive vs objective-based |
| C19 | Incident/breach notification window | within 24 hours to VPA plus issuers, weekly updates (CP-Log req 2.3c) | no fixed window (DSS req 12.10.1; 3DS-Core req 7.1.2); immediate, defers to brand (P2PE req 3A-3.1) | Notify acquirer/brand/issuer within 24 hours, weekly updates, unless a brand mandates shorter | 24h is the only concrete floor |
| C20 | Key-compromise notification window | payment brand or CISO within 24 hours (CP-Log req 7.13h; TSP req 3.12.8) | immediately, no number (CPoC req 1.4.12; 3DS-Core req 6.1.10; SPoC-Sec req 1.4.12) | Internal owner plus affected issuer immediately; payment brand within 24 hours | Combines the two into one timeline |
| C21 | Key-mgmt audit-log retention (shared with C2) | life span of key (CP-Log req 7.12b; TSP req 3.11.2) | at least 2 years after key destruction (CPoC req 1.4.10; PIN req 26-1) | Same as C2 (union) | Same disagreement, tracked once |

### 14 Network and Communications Security

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C22 | Minimum TLS version | TLS 1.3 or higher (POI p.2) | TLS 1.2 floor, SSL and TLS 1.0/1.1 prohibited (CP-Log req 4.6.2c; CP-Phy App C.5.6.3); approved per EMV 3DS Annex D (3DS-Core req 5.3.1); recent secure versions, objective (CPoC/MPoC) | TLS 1.2 universal floor; TLS 1.3+ for POI IP-stack scope; objective COTS treated as at least baseline. POI-vs-CP gap needs a human decision | Device-class scope but overlapping deployments |
| C23 | Firewall/NSC ruleset review cadence | every 6 months (DSS req 1.2.7) | monthly, or quarterly with post-change review (CP-Log req 4.4.1g; CP-Phy App C.5.4); quarterly (CPoC req A.2.2) | Strictest applicable per environment (CP monthly; general CDE six-monthly) | Same control, scope-driven |
| C24 | Remote/VPN idle timeout | within 5 minutes (CP-Log req 4.6.2j; CP-Phy App C.5.6.3) | 15 minutes (P2PE req 4D-3.7) | 5 min for card-production; 15 min for P2PE decryption env; confirm device-class scoping | Same control, two values |

### 15 Access Control and Authentication

| # | Conflict | Value A | Value B | Proposed resolution | Rationale |
|---|----------|---------|---------|---------------------|-----------|
| C25 | Password minimum length | 12, floor 8 (DSS req 8.3.6); 12 (CP-Log req 6.2.2d) | 8 (PIN/P2PE req 25-8.4); 7 (TSP req 5.2.2) | 12 baseline; 8 floor for constrained/key-mgmt; raise TSP 7 to 8 | 7 is a legacy low; converge upward |
| C26 | Account-lockout threshold | at most 10 (DSS req 8.3.4) | at most 6 (CP-Log req 6.4b); at most 5 (PIN/P2PE req 25-8.5) | 10 baseline; keep tighter 5/6 by scope | Stricter scopes keep their limits |
| C27 | Password expiry, history, and access-review cadence | expiry 90 days, history last 4, review 6 months (DSS req 8.3.7 / 7.2.4) | expiry 30 days Hybrid Host (P2PE req 4D); history 12-month window (PIN/P2PE req 25-8.6); review quarterly (CP-Log req 6.1m; HSM) | Baselines 90 days / last-4 / 6-month; tighter values kept for Hybrid Host, key-mgmt/CA, and card-production scopes | Three related credential-policy splits, all scope-driven |

## Notable legitimate-variance blocks (kept, not conflicts)

- Attestation/monitoring polling: SPoC at least every 5 min, CPoC at least every
  30 min, MPoC at least every 60 min - distinct acceptance models (PIN-on-COTS,
  contactless, mobile), kept by scope.
- Offline acceptance: only MPoC permits it (payment up to 48h, A&M disconnect up
  to 24h); CPoC and SPoC are online-only.
- RSA minimums by device class: general 2048; TSP 3072; legacy EPP/PED 1024 (PIN
  req 22-5). Human should confirm the 1024 carve-out is still intended.
- Objective-based vs prescriptive: SSS and SLC leave many thresholds
  vendor-defined by design; recorded as variance, not disagreement.
- MFA scoped across CDE, monitoring env, TDE, HSM, online-CA, and Hybrid Host.

## Decision

Review the 27 conflicts above. Tell me which proposed resolutions to accept, and
override any you want changed. On your confirmation I proceed to Phase 3 and
write the canonical section bodies, each conflict carrying a "Reconciliation
note" that quotes both values and records the decision.
