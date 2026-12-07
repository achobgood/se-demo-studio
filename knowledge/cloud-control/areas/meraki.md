# Cisco Cloud Control: Meraki area

- **Last verified:** 2026-12-06. Opened from the Cloud Control top bar or product menu. Navigation, cross-launch
  timing, and the Assistant are in `../PLATFORM_MAP.md`; labels and rules are in `knowledge/README.md`.

## Actions that change state

- An Assurance alert marked "Agent-managed" starts its root-cause agent when clicked. A write block caught part of
  it, and the analysis finished anyway. Name it as a state change before clicking [verified 2026-12-06].
- Organization > Actions selects its first alert when the page opens, so if that alert is "Agent-managed", opening
  the page alone could start its agent [hypothesis 2026-12-06: seen to auto-select, not seen to start an agent].

## Traps

- The network selector hung the shared Chrome once (L12) [verified 2026-09-24].
- The Meraki launch carries a sign-in token in its address and tab title; print neither (L115) [verified
  2026-12-06].
- Redaction: the footer shows the organization ID and the last sign-in IP [verified 2026-09-24].
