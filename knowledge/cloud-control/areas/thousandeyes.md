# Cisco Cloud Control: ThousandEyes area

- **Last verified:** 2026-12-06. Opened from the Cloud Control top bar. Navigation, cross-launch timing, and the
  Assistant are in `../PLATFORM_MAP.md`; labels and rules are in `knowledge/README.md`.

## What lives where

- Dashboard "ThousandEyes Built-in" and Alert List. Test "MEXICO-UPLINK-PUBLIC-Inet" showed 100% loss from both
  Mexico City edge agents, with Path Visualization ending at one hop; the test view took about 16 s [verified
  2026-09-24]. A later Assistant answer found one of the "MexicoCity" agents located in Morrisville, North Carolina
  [verified 2026-10-02]. Loss figures disagreed across runs; check live.

## Actions that change state

- Run Instant Test starts a test; Snapshot creates a share link [verified 2026-09-24].

## Traps

- The hand-off from Cloud Control can expire while Cloud Control stays signed in: the cross-launch worked, then
  landed on the ThousandEyes Log In page ("No Tenant", "Access token required to view products"), from a new tab and
  from the original one. Check it right before ThousandEyes takes and ask the owner to sign in again if it fails
  [verified 2026-12-06].
- The cross-launch address carries a sign-in token after `#cl_token=`. Print addresses only through `C.safeUrl`
  (L115) [verified 2026-12-06].
- Redaction: the ThousandEyes header shows the demo user's name, and a path tooltip showed a public router hostname
  [verified 2026-09-24].
