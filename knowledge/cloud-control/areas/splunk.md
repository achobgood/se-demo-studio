# Cisco Cloud Control: Splunk area

- **Last verified:** 2026-11-16. Opened from the Cloud Control top bar or product menu. Navigation, cross-launch
  timing, and the Assistant are in `../PLATFORM_MAP.md`; labels and rules are in `knowledge/README.md`.

## What lives where

- Lands in Splunk Secure Networking Essentials, last-used workspace. The workspace switcher holds Secure
  Networking, Zero Trust Access, Network Resilience, Agentic Security Operations Center, Security Operations,
  Executive Briefing. "Agentic Security Operations Center" is telemetry panels (DNS, Firewall Threat Defense, Zeek,
  DHCP), several at zero, with no incident or decision objects. Splunk renders dark whatever the Cloud Control theme
  [verified 2026-11-16].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Splunk Enterprise Security, Mission Control, SOAR | absent | 2026-11-16 | Searched the Splunk apps panel for "secur", "soar", "enterprise", "mission" |
| Splunk target in Workflows | absent | 2026-11-16 | |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Splunk shell, then panels | about 6 s, then about 20 s | 2026-11-16 |

## Traps

- The Home action named "Splunk Alert" is a ThousandEyes alert with that name, not a Splunk event [verified
  2026-11-16].
- Redaction: the Splunk top bar shows the demo login's email address [verified 2026-11-16].

## Documented, not seen in this tenant

- Splunk's built-in webhook alert action has no documented custom headers; a Splunk SOAR playbook (HTTP app "post
  data") can send them. No packaged Splunk-to-Cloud Control remediation integration was found; the documented
  integration is sign-on, cross-launch, Splunk data and skills in AI Canvas, and the AI Assistant. The Splunk
  connection needs Splunk Cloud Platform 10.5 or later on US Commercial AWS [docs 2026-11-16].

## Not yet explored

- Raw Splunk searches, and whether a Splunk webhook alert sends the headers a Cloud Control webhook requires.
