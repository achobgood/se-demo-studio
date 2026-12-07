# Cisco Cloud Control: Collaboration Control Hub area

- **Last verified:** 2026-10-01. Opened from the Cloud Control top bar. Navigation, cross-launch timing, and the
  Assistant are in `../PLATFORM_MAP.md`; labels and rules are in `knowledge/README.md`.

## What lives where

- Overview with "Read-only admin" and "Webex site admin" role labels; Monitoring lists Analytics, Troubleshooting,
  and Reports. A click on Troubleshooting did not leave Overview [verified 2026-10-01]. The September job found
  every Webex meeting in the org rated good; the usable poor-quality example was a Webex Calling call (see
  `examples/cloud-control-se-demo/PRODUCT_NOTES.md`).

## Traps

- Free-text search was unreliable on camera, and in one call detail the Geolocation row contradicted Location
  [verified 2026-09]. Do not build a beat on either without a rehearsal.
- What an integration shares sets the story: Webex Control Hub gives Cloud Control inventory only, no alerts and no
  topology [docs 2026-09, L10; source page not kept]. No Webex alert can start a Cloud Control story, and the demo
  should not say Cloud Control alerts on, or pulls in, Webex call quality.

## Not yet explored

- Troubleshooting with call or meeting data in the current build.
