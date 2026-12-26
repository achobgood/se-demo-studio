# Cisco Cloud Control: Meraki, one network: Mexico City, Buenos Aires, and device pages

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Mapped
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- **Device pages** (13 to 20 s each) [verified 2026-12-06, 22:31 to 22:37]:
  - **CW9162-AP-2:** Online at 22:31, uptime 11 minutes, last boot 22:20:54, firmware upgrade scheduled Dec 11. One
    AP at a time drops and returns, matching the lab's AP-Reboot workflow every 2 hours (A6, changed).
  - **C9200-Access-1:** Online, uptime 205 days (not rebooted), and a **red gap on the 2-hour Connectivity bar at
    about 20:44 to 20:55**, which matches the Resolved Cloud Control action "Unreachable device" (8:55 PM): it lost
    its cloud link for about 10 minutes and recovered. The 2-hour window moves.
  - **C9300X-Leaf-1:** banner "Port 6 not forwarding traffic due to access policy." with "Suggested actions"; port 6
    amber on the port map; Cloud CLI tab with "Launch terminal" (creates a session record) and other users' session
    history (emails: redact).
  - **Buenos-Aires-Edge MX75** (Security & SD-WAN > Appliance Status): banner **"Application performance degradation
    detected by ThousandEyes."** with "Suggested actions"; MX 26.2.3 up to date, both WAN links active, connectivity
    green all day. This is the device behind the Cloud Control action "Application performance degradation".
  - Mexico City Switching > Switches: 7 online, 0 offline (22:32).
- **Mexico City > Assurance > Actions:** one alert, "Port not forwarding traffic due to access policy", C9300X-Leaf-1
  / 6, Dec 6 17:33 EST, Active, **Agent-managed**. Briefing: "Port 6 on switch C9300X-Leaf-1 ... is blocking all
  traffic in both directions because access policy #1 ('Clients-802.1x-Login') requires 802.1X authentication and
  has no RADIUS servers configured"; Impact; Root cause "zero RADIUS servers configured"; three recommended actions
  (tag "Deep Reasoning"); Reasoning log "Deep reasoning agent investigation completed Dec 6, 2026 at 20:56 EST" with
  evidence lines "confirmed via GET ..." and "No configuration changes to port 6 or access policy #1 found in the
  30-day change history". About 13.6 s to load [verified 2026-12-06]. The analysis may have been started by an
  explorer's click at 20:55 (logged).
- **Switching > Access Policies** (Mexico City, about 15 s): 3 policies; **Clients-802.1x-Login, 3 affected ports**,
  Single-Host. Its detail page (click the name, about 13 s): **Authentication method: Access Manager**, Policy Type
  802.1X, control direction Both, **Guest VLAN None, Failed Auth VLAN None**: the fallback the analysis recommends
  adding is visibly missing. There is no RADIUS server list on this page at all, so **never narrate "no RADIUS
  servers" over it** (A44, open: what Access Manager holds is unchecked; its Users page is a user list
  and was left unopened). The page is a live form with Save: keep the cursor off fields [verified 2026-12-06,
  23:28].
- **Mexico City > Clients** (landing): Switches 7 All Online, Access points 4 All Online (20:56; 1 Offline at
  22:23); 9 clients;
  group policies Bandwidth_Restrict_Phone and Bandwidth_Restrict applied. Client descriptions include people's
  names [verified 2026-12-06].
- **Mexico City > Assurance > Overview:** Experience metrics: Wireless successful connections 0% (1 AP, 1 client;
  Authentication 100% of failures), Channel availability and Coverage 100%, the rest blank. **Network health score**
  tab: notice "Network health score will be deprecated by June 2027"; **Fair 87/100** (20:58); Clients Poor 74;
  Network devices Fair 89 (APs 1 issue, 2 APs impacted; Switches 1 issue); Applications "3 potential outages
  detected: Webex Video, WebEx Meeting, Webex Audio" [verified 2026-12-06]. Again **Fair 87/100** at 22:47 ("0 pts
  last day"), so the Meraki side is steady; the Assistant's 93 stays a conflict (A7).
  **2026-12-07:** "Fair 87/100 +1 pts last day" at 10:56:41, Clients Poor 73 (Wireless 100, Wired 72), Network
  devices Fair 89 (Access points 89, -11; Switches 98, -2), Infrastructure connectivity Good 99 (LAN 99, RF 100),
  Applications "5 potential outages detected" (Office 365 2, Webex Video, WebEx Meeting, Webex Audio); the
  Assistant's answer 40 s earlier matched every sub-score (A7 closed, changed). A Canvas answer at 12:51 said 92 over
  "the last 2 hours": the window changes the score. Mexico City landing 10:54:49: "Access points 4 total, All
  Online"; Switches 7 total, All Online. Top bar Meraki > PseudoCo landed on Mexico City > Clients in about 12.5 s
  [verified 2026-12-07].
  **2026-12-07 evening (rc2, Meraki in Japanese then):** the Network health score page has a time picker (Last 2
  hours, Last day, Last week; default Last day). At 22:53 Last day read 87/100 Fair, 0 pts, while **Last 2 hours read
  90/100 Fair, +2 pts with every sub-score equal to the Assistant's answer** from 22:52 (which named "the last 2
  hours"). The picker is a view setting; it was set back to Last day [verified 2026-12-07]. Match Meraki's window to
  the window the answer states before comparing the two.
- **Lab switch drop, 2026-12-07 evening:** Mexico City landing read Switches 7 total, all online at 22:41:20 and 1
  offline at 22:56:30; a Cloud Control action "Unreachable device" (C9200-Access-1) appeared at 10:48 PM. This is the
  scheduled C9200 drop seen on 2026-12-06 [verified 2026-12-07, rc2]. The Meraki network picker (PseudoCo > Mexico
  City) took 12 s and did not hang this time [verified 2026-12-07, rc2]; Organization > Overview stays the safer way
  to reach a network.
- **Mexico City pages (23:26 to 23:30):** **Security > Security Advisories** "3 Critical, 7 High, 10 advisories"
  (as of the minute opened); **Network-wide > Compliance** FIPS 140 100% of 11 devices, configurations 9 of 15
  non-compliant (60%, SNMP checks in red); **Insight > Internet Outages** (ThousandEyes Internet Insights: 13
  outages, 18 locations in 24 h) renders as a **white panel** inside the dark page; OSPF Routing (28 interfaces, a
  live form with Save); Insight > Alerts "No alerts configured"; Staged Upgrades 7 devices. Every Mexico City
  sidebar menu was read (Wireless and Access Manager pages not opened) [verified 2026-12-06].
