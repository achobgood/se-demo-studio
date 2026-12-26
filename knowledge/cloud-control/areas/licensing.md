# Cisco Cloud Control: Licensing

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: license balance filtered to Overused
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- About 2 s. Filters License Method, Billing Type, Balance, Architecture, Sub-Architecture; "57 results"; Generate
  report (state change). Columns License Name, Available, In Use, Balance, Account, Architecture, Sub-Architecture,
  Billing Type, License Method. Default sort puts the negative balance first [verified 2026-12-06; 57 also on
  2026-10-01]. **No expiration column, tab, or filter** on the list or the record (S6 mentions expiration) [absent
  2026-12-06, 22:20].
- Balance options Fully Used, Overused, Underused, Unknown. **Overused: 1 result**, Aironet DNA Advantage Term
  Licenses, Available 0, In Use 85, **Balance -85**, Wireless, Prepaid, Smart [verified 2026-12-06].
- Detail (row click on 2026-12-06; since 2026-12-07 only the license name opens it; 6.5 s; its address starts with "test-"): "Back to Licensing", an "Account: <number> -> <dCloud
  virtual account>" header (the parent-account line S7 dates to Nov 24), tabs **Associated Devices 85** and
  **Purchases And Transactions [disabled]** [verified 2026-12-06; disabled also 2026-10-01].
- Associated Devices: 85 rows over 3 pages (32 C9115AXI-H, 53 C9120AXI-H); columns Device Name, Device Identifier,
  Authorized for Use, Requested, Last Contact, Trust Established; Authorized for Use 0 and Requested 1 on every row
  checked, Last Contact Jan 16, 2025 to Mar 16, 2026. **None of these APs is in Inventory** (model and serial
  searches return 0) [likely, 2026-12-06].
- All 57 names: Meraki (MX/MR/MS/MV/MT, CLOUD), Catalyst 9200/9300/9500, DNAC appliances, Nexus 9300, MDS, Intersight,
  ThousandEyes (Cloud and Enterprise Units 7,532; End User Monitoring agents 66), Splunk (Cloud Ingest 180 GB/day,
  Active Storage 17,900 GB), Duo Advantage 650, SIA/SPA Advantage. **No Cloud Control subscription record**. One
  name renders "Nexus 9300 XF3 ¿ NXOS Advantage" [verified 2026-12-06].
- The Assistant does not reach this data: "Which licenses have a negative balance?" ended "The Catalyst Center
  license lookup needs a Meraki organization to be selected"; naming product and org returned "no records"
  [verified 2026-12-06].
- **Re-checked 2026-12-07 (rc1, rehearsal) and recorded 2026-12-08:** 57 results, Aironet first; Balance > Overused
  gives 1 result (Available 0, In Use 85, Balance -85, alert icon) and adds `?balance=overused` to the address.
  Clicking the row does nothing: click the license **name**. The record opens on **Associated Devices (85)** by
  default; Purchases And Transactions still disabled. "Back to Licensing" kept the Overused filter once and dropped
  it once, so a take clears it conditionally [verified 2026-12-07 and 2026-12-08].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Licensing Aironet overuse | real record, devices stale | 2026-12-06 | 85 APs, last contact by Mar 2026, not in Inventory |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Licensing page; record detail | about 2 s; 6.5 s | 2026-12-06 |
