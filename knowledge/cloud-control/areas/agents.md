# Cisco Cloud Control: AI agent probe results for the Assistant and Canvas

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Reference
- **Also called:** AI Assistant, AI Agents
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Template:
`toolkit/job-template/research/AGENT_PROBE.md`. Full tables are in the cloud-control-pitch job's agent probe
notes and explorer reports.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Inventory Agent | Which of my Catalyst switches have critical security advisories? | data: the two BLR-C3850 switches, 7 critical / 94 high | 18 s |
| Inventory Agent | Which devices in my inventory are non-compliant, and why? | partial: "no compliance status field"; 44 assets with a critical advisory; incomplete-evidence note | 28 s |
| Network Platform + ThousandEyes (two agents, in parallel) | For the Mexico City site, check Meraki device status and ThousandEyes test alerts, and summarize both. | data twice (19:48, 20:03): Meraki "5 unreachable-device alerts affecting Catalyst APs", health 93/100 "fair"; ThousandEyes 2 active alerts incl. MEXICO-UPLINK-PUBLIC-Inet; "The tools don't show whether the unreachable APs are related to the uplink packet loss." Wording differs per run; cards show a 5-hour time offset | 50 s (about 70 to 76 s to settled cards) |
| Network Platform Agent (licensing) | Which licenses have a negative balance? / naming Catalyst Center and PseudoCo | no data: needs a Meraki org selected; then "no records" | 9 to 18 s |

Product agents' rows (Meraki, ThousandEyes, Firewall, Intersight, Hyperfabric, Catalyst Center, Nexus Dashboard) are in
their `areas/` files.
- **Changed since 2026-09-24:** ThousandEyes, Firewall, Intersight and Hyperfabric agents answer; the Nexus
  Dashboard Agent still errors. The failed-agent tell is now the wording ("internal error", "failed lookup"), not a
  `<1s` chip (failures showed 13 to 22 s) [verified 2026-12-06].
- Partial-data footer: "Note: One data lookup did not complete during this request, so the answer above is based on
  incomplete evidence." [verified 2026-12-06].
- **Stuck UI:** after some answers the Stop button stays and the next send clears the box but creates no thread
  (probes 2, 4, 9, and one Hyperfabric send). Reload before each question and check the address changes to
  `/home/assistant/<id>` (A11) [verified 2026-12-06]. A stray "Response started" line can render inside finished
  answers.
- **AI access-check outage, 21:37 to at least 22:20** (A21, open; builder probes from fresh tabs at 21:57, 22:17,
  and 22:20 after signing out and back in all failed in about 3 s, so not one tab and not a stale session;
  likely service or tenant side, not verified). The job then treated the AI as down for the night and deferred every
  AI step to a later AI session. Details: every AI request in Canvas, Assistant (Default and
  Reasoning), an action follow-up, and (21:55, an explorer's log entry) the top-bar Assistant side panel opened from
  Nexus Dashboard failed in about 3 s with "I couldn't load your available tools right now because the access check
  didn't complete. No tools were loaded, so I can't answer this yet"; the Agents list and @ picker said "No agents are
  available.", Workflows "Could not load items. Try again.", Prompts "Unable to load the Prompt Library."; reload did
  not help; a fresh tab failed the same way at 21:57. On reload a saved failure shows only "Something went wrong"
  [verified 2026-12-06]. Notes given to the cloud-control-pitch job name access-check failures as a known issue (refresh,
  then escalate).
- **Reasoning mode:** no live run tonight (both tries hit the outage). A saved Reasoning board shows 1m 54s, a
  DeepAgent card, "Investigation limitations (3)", "Analysis status: Partial" [verified 2026-12-06]. Plan review
  ("You review the proposed plan before the investigation begins", S5) not seen [absent 2026-12-06 and 2026-09-24].
- **Product-side AI (2026-12-06):** Studio said it could not verify permissions (22:19, 22:22). Meraki, ThousandEyes,
  Collaboration Control Hub, and Catalyst Center results are in their `areas/` files.

**2026-12-07, Assistant and Canvas** (one question per new thread; full tables in the cloud-control-pitch job's
agent probe notes):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Inventory Agent (Default) | Which of my Catalyst switches have critical security advisories? | data: the two BLR-C3850 switches, 7 critical / 94 high; UAI card | 19 s (10:27) |
| none listed (Reasoning) | the same | data: the same, plus "8 Catalyst Center-managed switches at the Bangalore site", a recommendation, a scope note; DeepAgent card "Analysis status Complete", "Investigation limitations (1)" | "0 agents used, 10s"; under 37 s wall (10:28) |
| Network Platform (Canvas) | Mexico City health score | data: "92 (Fair), up 1 point", "last 2 hours"; bar-chart card added | 32 s (12:50) |
| Action composer, Deep Network Model + Workflows | interface and AP status on BLR-Access1 | error: "Deep Network Model could not complete its DTA call. Please retry." | none (12:54, 13:03) |
| Action composer, Workflows only | interface status on BLR-Access1 | declined: "the tools I have here only cover Meraki and Security-Sdwan" | none; about 18 s (13:39) |

- Never narrate the agent count: Reasoning said "0 agents used" while it searched inventory [verified 2026-12-07].
- The Agents list has no "Meraki Agent": the documented "@Meraki Agent and @ThousandEyes Agent" (S5) cannot be typed
  as written; Meraki answers come from Network Platform (likely) [verified 2026-12-07].
- Not asked in the 2026-12-07 day sessions: the two-agent Mexico City question, the Firewall, ThousandEyes and Nexus
  Dashboard agents, Inventory AI search, product-side AI (Meraki "Summarize this", ThousandEyes Summarize Event). The
  two-agent question and Inventory AI search were asked that evening (below).

**2026-12-07 evening (rc2, 22:38 to 22:56) and 2026-12-08 takes:**

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform + ThousandEyes, auto-routed | For the Mexico City site, check Meraki device status and ThousandEyes test alerts, and summarize both. | data, both halves; ends with the "One data lookup did not complete ... incomplete evidence" note. Meraki half is an org-wide 12-hour alert summary (unreachable-device alerts across Mexico City and Forde, no per-site count), health 90/100; ThousandEyes: two Minor active alerts incl. MEXICO-UPLINK-PUBLIC-Inet "Packet loss ≥ 10%" | "5 steps completed, 2 agents used, 50s"; 56 s wall, 71 s settled (22:38) |
| the same, agents picked with "@" | the same | data, same facts, no incomplete-evidence note; one card (Network Platform); the answer names a test after a person's email address | "3 steps completed, 2 agents used, 42s"; 48 s wall, 63 s settled (22:43) |
| the same, "@" (2026-12-08 take, third try) | the same | data: Meraki "There were 10 unreachable-device alerts ... The results don't say how many of the 10 are in Mexico City."; ThousandEyes MEXICO-UPLINK-PUBLIC-Inet packet-loss alert active since Dec 5. The first try had no ThousandEyes alert for Mexico City | "4 steps completed, 2 agents used, 42s" |
| none listed (Reasoning) | Which of my Catalyst switches have critical security advisories? | data: "2 of your 8 Catalyst switches", the BLR-C3850 pair, "managed through Catalyst Center", plan a software upgrade; DeepAgent card, Investigation limitations (1), "Analysis status: Complete" | "3 steps completed, 0 agents used, 9s"; 32 s wall (22:54) |
| none listed (Reasoning, 2026-12-08 take, second try) | the same | data: "2 of your 9 Catalyst switches (Bangalore site)", "Both switches are managed through Catalyst Center", "plan IOS-XE upgrades"; Investigation limitations: "Only advisory counts from the inventory summary were used. Individual advisory IDs were not retrieved, and only the Bangalore site was covered."; **Analysis status "Partial"**. A clarifying question came first and expired. The first try was incomplete (a Meraki two-organization lookup) | "3 steps completed, 0 agents used, 11s"; about 2 min 20 s of waiting with the card |
| Deep Network Model (action first open) | auto-started by Reset all on "Unreachable device" (C9200-Access-1) | error: "Deep Network Model could not complete its DTA call. Please retry." / "Internal Server Error" | none (22:48 to 22:49) |

- The two-agent answer's headline can overstate its body ("Meraki shows unreachable devices" over an alert summary
  with no per-site count): narrate the body, as recent alerts [verified 2026-12-07 and 2026-12-08].
- The Reasoning answer's switch scope, status (Complete or Partial) and limitation wording change between runs;
  read the card on the take [verified 2026-12-07 and 2026-12-08].
- No access-check wording all evening (A21 stayed clear) [verified 2026-12-07].

**2026-09-24, Assistant, Default mode** (one question per new thread; failures retried about 8 minutes later):

| Agent | Result | Time chip |
|---|---|---|
| Network Platform Agent (Meraki) | data | 24 to 46 s |
| ThousandEyes Agent | error, "tools are not available for this query category"; retry failed | <1 s |
| SD-WAN Agent | error, "returning an error for tunnel health and BFD session queries"; retry failed | <1 s |
| Nexus Dashboard Agent | error, "not accessible in this session" | <1 s |
| Intersight Agent | error; offered other tools | 1 s |
| Splunk Agent | error, "currently unavailable in this session" | <1 s |
| Firewall Agent | error, "availability error for this query category" | <1 s |
| Secure Access Agent (Beta), Hyperfabric Agent | error inside a multi-agent question | <1 s |

- The 2026-09-24 tell for a failed agent was a `<1s` or `1s` time chip (changed by 2026-12-06, above). Some error
  replies say they are "relaying this feedback to our development team"; keep those off camera.
- Reasoning mode reached ThousandEyes data once in rehearsal (1 min 52 s), then failed during recording (17 s)
  [verified 2026-09-24].
- A Reasoning run in a canvas showed no plan-review step, and the documented "Plan Review Required / Revise / Approve
  Plan" panel was not seen anywhere [absent 2026-09-24]. That run's answer had no "Investigation limitations"
  section; one other saved card ("Network & Datacenter Bottleneck Report") did have one [verified 2026-09-24].

**2026-10-02:** a broad Mexico City request across Meraki and ThousandEyes looped on a Meraki organization question
and was stopped. A narrower prompt naming the PseudoCo organization completed in 57 s (Network Platform Agent,
21 s). A ThousandEyes follow-up completed in 1 min 48 s, but its generated Mean Latency and Mean Packet Loss cards
showed `NaN` labels instead of a plot. Narrow questions with the organization named worked better.

**2026-11-16:** "What Splunk integrations are connected to this tenant?" ran the Splunk Cloud Platform Agent and
answered in about 20 s (answers varied run to run, L4). A question about Exchange workflows started by a webhook ran
the Workflows Agent (Beta label shown) in 29 to 38 s. That agent lists catalog items and quotes docs, but it could
not return workflow definitions (trigger, inputs, steps); the Workflows editor is the source (L86). A thread saved
earlier that day was gone by evening (L100).
