# WP-014 (part 1): legal status in Canada of a Flipper-type handheld (REV-001 F01 and F02)

- Work package: WP-014 part 1. Owner: compliance-engineer. Requested by: chief-architect, for Matthew.
- Date read: 2026-12-01. Every finding carries this date because the rules change. Re-check before relying on it.
- Scope: Canada only (AS-02, Q4 option a). The US (FCC) is not covered.
- Status: **research memo. This is not legal advice.** The compliance-engineer is not a lawyer. Section 10 lists the points where Matthew should get a Canadian lawyer's opinion.
- Result: **F01 is not yet cleared.** The statute text is read and the picture is favourable, but three primary sources could not be opened from this environment (section 1). Those three gaps decide whether the "hold" rows below can be released. Section 6 gives the exact checks.

## 0. Answer

Based on the statutes read, nothing in the Radiocommunication Act, its Regulations or Criminal Code s.333.2 makes it unlawful for Matthew to design a Flipper-type device, own one, and use it on things he owns or is authorised to test, and no provision found bars publishing a design. Three things limit this. (1) Radiocommunication Act s.4(5) bans making, importing, selling or possessing any apparatus, device or component that the Minister has specified by order under s.5.01(1); **no such order was found, but the Canada Gazette Part II and ISED's site could not be searched, so absence is unproven**, and s.5.01 limits any order to devices likely used to intercept radiocommunications. (2) Over-the-air transmission from **uncertified** radios has no cleared legal basis yet (s.4(1)); until it does, transmit only into a load (conducted). (3) Criminal Code s.333.2 needs a theft purpose (possession) or knowledge of theft use (making, distributing, "making available"), so lawful research does not commit it, but it is the main reason for the design rules in section 4 and for a lawyer's review before publishing radio transmit code. Selling or handing units to anyone else is **not allowed** until certification and legal advice. The "last amended 2026-11-01" date from REV-001 could **not** be reproduced (section 3).

## 1. Sources and what could not be opened

| ID | Source | How read | Date read |
|---|---|---|---|
| RA | Radiocommunication Act, R.S.C. 1985, c. R-2. Justice Canada consolidation XML `eng/acts/R-2.xml` (Act point-in-time 2024-06-20, consolidated 2025-07-24) | Justice Canada's own GitHub repository https://github.com/justicecanada/laws-lois-xml, clone at commit 855cdfc6 (Laws Site Update 2026-11-16). Canonical page https://laws-lois.justice.gc.ca/eng/acts/R-2/ **not opened** (proxy 403). | 2026-12-01 |
| RR | Radiocommunication Regulations SOR/96-484, `eng/regulations/SOR-96-484.xml` (point-in-time 2021-04-01) | same repository | 2026-12-01 |
| CC | Criminal Code R.S.C. 1985, c. C-46, `eng/acts/C-46.xml` (point-in-time 2026-07-18, consolidated 2026-07-21) | same repository | 2026-12-01 |
| C69 | S.C. 2024, c. 17 (Bill C-69), Divisions 35 and 36, ss. 368 to 382, 379, 384 | same repository, `annual-statutes-lois-annuelles/en/2024/2024-c17_E.xml` | 2026-12-01 |
| REV-001 | `docs/reviews/REV-001-requirements.md`, F01, F02, D2b | project file. It quotes the Justice Laws section pages, the Justice Division 36 explainer and ISED's certification Q&A (Q57, Q6, Q13). **I did not re-open those pages.** Statements resting only on REV-001 are marked "per REV-001". | 2026-12-01 |
| WEB | Web-search result titles and URLs (five queries) | pointers only; no page text was returned | 2026-12-01 |

**Not opened, and why it matters.** The proxy blocks `laws-lois.justice.gc.ca`, `canadagazette.gc.ca`, `ised-isde.canada.ca` and `canada.ca` (curl returned 403 or no connection), and the WebFetch permission request went unanswered. So these were **not** read, and everything that depends on them is marked ASSUMPTION or UNCONFIRMED:

1. Canada Gazette Parts I and II (any order under s.5.01).
2. Every ISED page: the 2024 consultation, ISED statements on Flipper-type devices, RSP-100, RSS-Gen, RSS-210, the Licence-exempt Radio Apparatus Standards List, the Certification and Engineering Bureau Q&A.
3. The Justice Laws "previous versions" comparison for 2026-11-01.

The consolidated XML is a convenience copy; the official text is the Statutes of Canada and the Justice Laws Website. A lawyer should work from the official version.

## 2. (a) Radiocommunication Act s.4(5) and s.5.01, and any order

**s.4(5)** (RA, read 2026-12-01; in force 2024-06-20 per the XML in-force date and C69 s.380): "Subject to subsection 5.01(2), no person shall manufacture, import, distribute, lease, offer for sale, sell or possess any radio apparatus, or equipment or device, or component of any equipment or device, or any class of radio apparatus, or equipment or device, or component of any equipment or device, specified by the Minister under subsection 5.01(1)."

**s.5.01, full text** (RA; C69 s.381; identical in both):
> (1) For the purposes of subsection 4(5), the Minister may, by order, specify any radio apparatus, or equipment or device, or component of any equipment or device, or any class of radio apparatus, or equipment or device, or component of any equipment or device, that the Minister is of the opinion, having regard to the circumstances, is likely used, or intended to be used, to intercept and make use of, or to intercept and divulge, any radiocommunication for a purpose that the Minister specifies in the order.
> (2) For the purposes of subsection 4(5), the Minister may also, by order, exempt any person, or class of persons, in whole or in part, on the conditions that the Minister may specify, from the application of that subsection.

**s.5.02** (RA): an order may incorporate documents by reference, "as it exists on a particular date or as it is amended from time to time" (5.02(1)). Incorporated documents need not be published in the Canada Gazette (5.02(4)), but must be accessible (5.02(2)), and nobody can be found guilty or penalised over an inaccessible incorporated document (5.02(3)). **Consequence: a device list could sit outside the Gazette, so a Gazette search alone cannot rule out an order. ISED's site must be checked as well.**

**What the text means.**
- An order can reach only apparatus the Minister thinks is "likely used, or intended to be used, to intercept and make use of, or ... divulge, any radiocommunication for a purpose" named in the order. It is a power over interception-linked devices, not a blanket ban on a product category. The Division 36 explainer says the purpose is fighting auto theft (per REV-001 F01).
- The Minister can exempt persons or classes of persons, with conditions (s.5.01(2)).
- Without an order, s.4(5) has no content. With one, it reaches `manufacture, import, distribute, lease, offer for sale, sell or possess`, and covers components and classes of devices.
- Penalty for contravening s.4(5): an administrative monetary penalty up to $25,000 for an individual ($50,000 for a subsequent contravention) under s.15.1 (as amended by C69 s.382). Separately, s.10(1)(a) makes contravening s.4 a summary-conviction offence (individual: fine up to $5,000, up to one year, or both). Which route applies is a point for the lawyer.

**Has the Minister made an order? UNCONFIRMED. None found.**

| Check | Result (2026-12-01) | Weight |
|---|---|---|
| All `eng/regulations/*.xml` in Justice Canada's consolidation searched for "subsection 5.01", "subsection 4(5)" and titles with radio, jammer, spectrum | No instrument under s.5.01. Only instruments found under the Act are the jammer exemption orders under s.4(4) (SOR/2019-269, SOR/2024-7, SOR/2024-94, SOR/2025-63) and older s.4(1)/9(1)(b) security exemption orders (SOR/2002-223 to SOR/2015-36) | Weak: ministerial orders may not be in this consolidation |
| Web search (2026-12-01) "order under subsection 5.01(1)", "Flipper ... ministerial order specified devices", "2026-11-01" | No result naming an order. Results were the Act, the jammer exemption orders, an ISED page "Jammers are Prohibited in Canada: That's the Law", and the ISED consultation page (below) | Weak: titles only, pages not opened |
| Canada Gazette Part II | **Not searched** | Gap |
| ISED spectrum site | **Not searched** | Gap |

**If an order is found,** record: its title and registration number, the specified apparatus or class (by name, frequency or function), the "purpose" it names, its exemption terms and conditions, any incorporated list (5.02), and its date in force. Then re-run section 5 against it and send it to the lawyer.

## 3. (b) What changed on 2026-11-01

**Not reproduced. UNCONFIRMED.** REV-001 F01 reports the Justice Laws section 4 page as "current to 2026-11-12, last amended 2026-11-01". Evidence against a change to the Act's text:

- RA XML: Act-level `lastAmendedDate` 2024-06-20; s.4, s.5.01 and s.5.02 `lastAmendedDate` 2024-06-20; s.4(5) and s.5.01 wording matches the C69 s.380 and 381 enacted text.
- `eng/acts/R-2.xml` is unchanged in all 29 repository updates from 2026-02-03 to 2026-11-16 (history fetched to depth 30). The 2026-11-16 update post-dates 2026-11-01.
- A search-result title for the Justice Laws PDF reads "Current to October 19, 2026 Last amended on June 20, 2024" (WEB; page not opened).

**Reading (ASSUMPTION):** either the displayed date means something other than a change to this Act's text, or a change took effect between the 2026-11-16 mirror update and the page Matthew's reviewer saw, or it was a transcription slip. Nothing opened shows an amendment to s.4, s.5.01 or the penalties after 2024-06-20. The Criminal Code snapshot does match REV-001 (last amended 2026-07-18). **Check V2 in section 6 closes this.** Until then treat s.4(4), 4(5) and 5.01 as possibly changed.

## 4. (c) Criminal Code s.333.2

**Text** (CC, read 2026-12-01; in force 2024-07-20 per XML and C69 s.379, 30 days after royal assent):
- (1) "Everyone commits an offence who possesses an electronic device suitable for committing theft of a motor vehicle for the purpose of committing a motor vehicle theft offence."
- (2) "Everyone commits an offence who, without lawful excuse, makes, repairs, sells, offers for sale, imports into Canada, exports from Canada, distributes or makes available an electronic device suitable for committing theft of a motor vehicle, knowing that the device has been used or is intended to be used to commit a motor vehicle theft offence."
- (3) indictable, up to 10 years, or summary conviction. (4) the device may be forfeited. (5) no forfeiture of a non-party's property.

REV-001 F01 omits "repairs" and "exports from Canada" from the list; both are in the text.

| Element | Possession, s.333.2(1) | Making and supplying, s.333.2(2) |
|---|---|---|
| Object | "electronic device suitable for committing theft of a motor vehicle" | same |
| Mental element | **Purpose**: possessing it *for the purpose of* committing a motor vehicle theft offence | **Knowledge**: *knowing that the device has been used or is intended to be used* to commit one, and no "lawful excuse" |
| "Motor vehicle theft offence" | Not defined. It appears only in s.333.2 in the Code (searched). ASSUMPTION: theft where the property is a motor vehicle (s.333.1) and related offences | same |

**What this means for the project (my reading; lawyer to confirm):**
- **Building and owning.** A device built for research and used on property Matthew owns or may test has no theft purpose, so s.333.2(1) is not engaged. For s.333.2(2), "makes" requires knowledge of theft use or intent. Building for himself, with no intent or knowledge of that kind, does not meet it on the text. The risk is evidence that supplies the mental element: vehicle-entry features, vehicle-specific documentation, or contact with someone who says they will steal.
- **Publishing firmware and designs.** "distributes or makes available" is in the offence, so open publication is not outside the section by default. It still needs the knowledge element. Two open points: (i) "knowing that the device **has been used**" may be argued to capture a class of device known from news reports to have been used in thefts, or may be limited to the particular device; unresolved (ASSUMPTION); (ii) source code may not be an "electronic device". The Code shows Parliament includes programs when it means to: s.342.2(4)(b) says "device includes ... a computer program" and s.333.2 has no such wording. That supports the view that source code alone is outside s.333.2(2), but assembled hardware and, arguably, flashable builds are not. Lawyer question.
- **Not a defence:** "lawful excuse" is undefined here. Do not rely on it.

**Design rules that keep the project clearly outside s.333.2 (propose to security-engineer and firmware-engineer; they extend REQ-402):**

| # | Rule | Closes |
|---|---|---|
| D1 | A capture that matches any rolling-code, hopping-code or encrypted key protocol is view-only. It can never be retransmitted in any build (REV-001 F03) | rolling-code replay, "RollJam" style attacks |
| D2 | No vehicle make or model key-fob protocol database, no "unlock a vehicle" feature, no immobiliser or key-programming over vehicle buses | vehicle-specific tooling |
| D3 | No relay or range-extension mode on any band (LF wake-up, UHF, 13.56 MHz, BLE, UWB), for vehicles or cards | relay attacks on passive keyless entry |
| D4 | Replay only of a signal the owner captured from equipment they own, fixed-code only, on channels from the TX limits table, behind the confirm gate (REQ-159), logged | untargeted replay |
| D5 | No continuous-wave or swept transmit mode over the air. The lab test mode (REQ-405) works only into a load and times out (REV-001 F19) | jamming, s.4(4) (below) |
| D6 | Public documentation states the lawful purpose in plain words, contains no vehicle-theft how-to, and has a lawful-use notice. Do not market the device as a car-key tool | knowledge element |
| D7 | If anyone tells Matthew they intend vehicle theft, no further help or supply. Record the notice and the date | knowledge element |

**Related offences read for context (CC, 2026-12-01):** s.342.01 (instruments for copying credit card data: "makes, repairs, buys, sells ... or possesses" knowing use or adaptation for copying); s.342.1(1)(b) and 342.2 (intercepting computer system functions; devices primarily designed for it, where "device" includes programs); s.184 (knowingly intercepting a private communication by any electro-magnetic or other device); s.191 (device whose design renders it primarily useful for surreptitious interception). They support the charter's existing bans on card cloning and relay and the rule that receive features never capture third parties' private traffic.

**Jammer risk to the test mode (RA s.4(4), read 2026-12-01).** "No person shall install, use, possess, manufacture, import, distribute, lease, offer for sale or sell a jammer." A jammer is any device that transmits "and that is designed to cause, causes or is capable of causing interference or obstruction to radiocommunication, other than a device ... for which standards have been established under paragraph 5(1)(d) or 6(1)(a) or for which a radio authorization has been issued" (RA s.2). **On a literal reading, an uncertified prototype that can emit a continuous carrier is "capable of causing interference".** Whether ISED applies it to development hardware is unknown (ASSUMPTION). Treat as a lawyer point and obey D5.

## 5. (d) ISED's position since February 2024

**Only secondary and indirect evidence was available. ISED's current position is UNCONFIRMED.**

| Date | Item | Source | Status |
|---|---|---|---|
| 2024-02 | Government announced a ban on Flipper Zero-type devices | `docs/requirements.md` §8.9 note on REQ-404 (brief BR-R3) | Not re-opened |
| 2024-02-29 | Report that legitimate users could seek exemptions ("licensed, not banned") | The Logic, https://thelogic.co/briefing/flipper-zeros-to-be-licensed-not-banned-says-francois-philippe-champagne/ (REV-001 D2b, confirmed there) | Not re-opened |
| 2024-03 | Narrowed to illegitimate use | requirements.md §8.9 note | Not re-opened |
| 2024-06-20 | Parliament enacted a power to specify devices **by order, with an exemption power** (RA s.4(5), 5.01) in place of a statutory ban, and criminalised possession or supply of theft devices (CC s.333.2, in force 2024-07-20) | RA, CC, C69 (opened) | Confirmed. This matches the narrowing: targeted by order and exemption, not a flat ban |
| 2024 (date not read) | ISED "Consultation Relating to the Use of Radiocommunication Devices in Auto Theft" | https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/node/2103 (WEB title only) | **Not opened.** Its scope, closing date and any "what we heard" report are unknown |
| 2024 onward | Related pointers returned by search: ISED Question Period Note ISI-2024-QP-00053 "Prevention of auto theft" (https://search.open.canada.ca/qpnotes/record/ic%2CISI-2024-QP-00053); Senate committee follow-up brief SM-C-69 (https://sencanada.ca/Content/Sen/Committee/441/NFFN/briefs/SM-C-69_Follow-up_ISED_b.pdf); ISED forward regulatory plan, spectrum and telecommunications (https://ised-isde.canada.ca/site/acts-regulations/en/forward-regulatory-plan/spectrum-and-telecommunications-sector) | WEB titles only | **Not opened** |
| after the consultation | Any order, guidance or announcement | none found | **Gap** (section 6, V1 and V3) |

## 6. Open checks that decide F01

Someone with browser access to Canadian government sites does these (the lead, or Matthew). None needs a lawyer. Record each result in this file.

| # | Check | Where | Releases |
|---|---|---|---|
| V1 | Any order under RA s.5.01(1) or (2): search Canada Gazette Part II and Part I from 2024-06-20 to date for "5.01", "Radiocommunication Act" and "specify"; check ISED spectrum management site for orders and incorporated device lists | https://gazette.gc.ca/ and https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en | RF purchases (hold rows 3 to 5, 9) |
| V2 | Compare Radiocommunication Act current text with the 2024-06-20 version; identify the 2026-11-01 change | https://laws-lois.justice.gc.ca/eng/acts/R-2/section-4.html and https://laws-lois.justice.gc.ca/eng/acts/r-2/section-4-20240620.html (previous version) | section 3 |
| V3 | Open the ISED consultation page and any "what we heard" or follow-up; any ISED statement on Flipper-type devices | URL in section 5 | section 5 |
| V4 | Open RSP-100 and RSS-Gen sections on R&D, experimentation and demonstration exemptions, and the developmental licence process (form, fee, whether it is needed in licence-exempt bands). Open ISED certification Q&A Q57, Q6, Q13 that REV-001 quotes | https://ised-isde.canada.ca/site/certification-engineering-bureau/en/common-questions-and-answers | F02 route 3 |
| V5 | Open the Licence-exempt Radio Apparatus Standards List (RR s.15) and RSS-210 and RSS-Gen limits for 125 kHz, 13.56 MHz and Sub-GHz | ISED Spectrum Management site | TX limits table (WP-014 part 2) |
| V6 | Write to ISED (Spectrum Management or the Certification and Engineering Bureau) asking: does the R&D exemption cover a personal prototype; is a developmental licence needed for ISM-band tests; has an order been made under s.5.01 | ISED | F02 route 3, F01 |

**Fallback if V1 cannot be done before baseline:** follow REV-001's own fallback. Baseline REQ-404 as an explicit legal hold on all Proto-A RF purchases and transmit features.

## 7. Activity table (Canada, personal prototype, lawful use on things Matthew owns or is authorised to test)

Status values: allowed, allowed with conditions, hold, not allowed. "Hold" means do not do it until the named check is closed. ASSUMPTION marks where the basis rests on an unopened ISED document.

| # | Activity | Status | Basis and conditions |
|---|---|---|---|
| 1 | Buy non-radio parts: IR LEDs and receivers, iButton contact, MCU, display, battery, GPIO | **Allowed** | IR is outside "radiocommunication", which is limited to waves "lower than 3 000 GHz" (RA s.2). iButton is contact-only. Battery rules are separate (power-engineer) |
| 2 | Buy receive-only RF parts (an RTL-SDR-type receiver) | **Allowed with conditions** | s.4(5) could reach "component[s]" if specified (V1). Possession of radio apparatus needs authorisation unless exempt (RA s.4(1), RR s.15). ASSUMPTION: receive-only devices meet ISED's receiver rules (RSS-Gen, V5) |
| 3 | Buy Sub-GHz, NFC 13.56 MHz or 125 kHz transceiver ICs, modules or dev kits | **Hold** until V1 | s.4(5) covers "import ... possess" and components; no order found; V1 and V3 open. Expected outcome: allowed with conditions. Prefer parts with ISED or FCC certification |
| 4 | Build, assemble and own the prototype | **Allowed with conditions** | No provision found that bars it; RA s.4(2) and (3) restrict "manufacture" of apparatus needing certification or meeting standards, and whether a one-off personal build counts is a lawyer point. Conditions: no OTA transmission from uncertified radios (row 7), rules D1 to D7, RF purchases per row 3 |
| 5 | Possess the finished prototype | **Allowed with conditions** | RA s.4(1) (licence or exemption), s.4(4) jammer definition (section 4), s.4(5) (V1), CC s.333.2(1) (purpose) |
| 6 | Transmit conducted: radio output wired into a load or attenuator in a shielded enclosure | **Allowed with conditions** | "Radiocommunication" means propagation "in space without artificial guide" (RA s.2). A wired path into a load is not that on the text. ASSUMPTION: leakage is negligible. Measure it. Minimum power, time-limited |
| 7 | Transmit over the air from an **uncertified** radio on any band | **Hold** | RA s.4(1) bars operating radio apparatus without authorisation unless exempt. No legal basis recorded yet (route in section 8). Until then, row 6 only |
| 8 | Transmit over the air from a **certified module** inside its grant (Wi-Fi, Bluetooth, cellular) | **Allowed with conditions** | RA s.4(2), RR s.21 (TAC for Category I). ASSUMPTION on grant terms (RSS-Gen modular rules, V5). Must not change RF settings or identifiers (REQ-406) |
| 9 | Sub-GHz over-the-air TX (315, 433, 868, 915 MHz bands per REQ-050) | **Hold** | Rows 3 and 7. 868 MHz is a European band; ASSUMPTION it is not licence-exempt in Canada (V5), so RX-only for the Canada region until shown otherwise |
| 10 | NFC 13.56 MHz and 125 kHz: reading, writing, emulating own tags | **Hold** for uncertified hardware; **allowed with conditions** for certified reader modules within grant | A reader emits an RF field, so it is **not** receive-only. Own or authorised tags only. No payment-card cloning, emulation or relay (charter; CC s.342.01) |
| 11 | Transmit any rolling-code, hopping-code, encrypted or vehicle-key protocol | **Not allowed** | Charter bar and REQ-402; CC s.333.2; s.4(5) risk. Rule D1 |
| 12 | Jam, send continuous or swept carriers over the air, or flood | **Not allowed** | RA s.4(4); s.9(1)(b) (interfering with radiocommunication "without lawful excuse"); charter |
| 13 | IR transmit and iButton emulate on equipment owned or authorised | **Allowed** | Not radiocommunication (RA s.2). CC s.342.1 and 430 apply only to misuse |
| 14 | Receive and record signals (any band), decode, save | **Allowed with conditions** | RA s.9(2): no one may "intercept and make use of, or intercept and divulge, any radiocommunication" unless permitted by the originator or intended recipient; s.9(3) excludes broadcasting; RR s.54 lists prescribed exceptions. CC s.184, 191, 342.1(1)(b). Conditions: record only own equipment, broadcast or public-by-design signals, or with consent. Never use or share third-party private traffic. Raw capture (REQ-050) and packet capture (REQ-113, 114) stay local and off by default |
| 15 | Publish non-RF material (docs, CAD, PCB, UI code) | **Allowed with conditions** | Licence register and trademark rules (REQ-411 to 413) |
| 16 | Publish RF firmware and schematics, including capture and replay code | **Hold** until rules D1 to D7 are built into the firmware and a lawyer has reviewed the first release | CC s.333.2(2) "distributes or makes available"; source code arguably not a "device" (s.342.2(4)(b) contrast); s.4(5) V1. Add the lawful-use notice and the GPL-3.0 position (REQ-411, F22) |
| 17 | Give, lend or lease a unit to anyone else | **Not allowed** | RA s.4(2), (3) and (5) list "distribute, lease"; CC s.333.2(2). Until certification and legal advice |
| 18 | Sell or offer for sale | **Not allowed** | Same, plus certification, labelling, RF exposure (REQ-407), trademark (REQ-413). Lawyer required |

## 8. (e) F02: lawful route for over-the-air transmission from uncertified radios

**Statute and regulation points read (RA and RR, 2026-12-01):**
- RA s.4(1): no one may "install, operate or possess radio apparatus" except under a radio authorization, other than apparatus exempted by regulations under s.6(1)(m), or apparatus capable only of reception of broadcasting. "Radio apparatus" means a device "intended for, or capable of being used for, radiocommunication", so receivers count.
- RR s.15: apparatus that is in, and meets a standard in, the Licence-exempt Radio Apparatus Standards List (the Regulations name the April 2020 edition) is exempt from the licence requirement of s.4(1). The List was not opened.
- RR s.3(a)(iv) and s.7: a radio licence can authorise the **developmental service**, defined as research and development, experimentation or demonstration of radio apparatus; use is "restricted to experiments, tests, research or demonstrations".
- RR s.21: Category I equipment needs a technical acceptance certificate (TAC) unless certified by a recognised body; Category II needs none (s.21(5)).
- RA s.4(2) and (3): no one may manufacture, import, distribute, lease, offer for sale or sell apparatus needing a TAC, or subject to technical standards, unless it is certified or complies.
- Per REV-001 F02 (ISED certification Q&A Q57, Q6, Q13; not re-opened): apparatus used "solely for the purpose of research and development, experimentation, demonstration" is exempt from certification and labelling "but may be subject to a developmental licence".

| Route | Fits | Basis | Status |
|---|---|---|---|
| R1. Conducted-only test into a load or attenuator, shielded | all uncertified radios, Proto-A and EVT/DVT front-ends | RA s.2 definition of "radiocommunication" (artificial guide); ASSUMPTION on leakage | **Use now.** Measure leakage with a receiver or spectrum analyser; record power and duration |
| R2. Certified radio modules used within their grant | Wi-Fi, Bluetooth, cellular, any pre-certified Sub-GHz or NFC module | RA s.4(2), RR s.15 and s.21; ASSUMPTION on modular terms (V5) | **Preferred for Proto-A.** Never reconfigure outside the grant |
| R3. R&D exemption from certification plus, where ISED requires, a developmental licence | uncertified custom front-ends used OTA for tests | RR s.3(a)(iv), s.7 (opened); RSP-100 and Q&A per REV-001 (not opened) | **Hold** until V4 and V6. Ask ISED in writing. Record the licence number or ISED reply in `docs/compliance/` |
| R4. Licence-exempt low-power operation | a prototype whose measured emissions meet the licence-exempt standard | RR s.15; standard not opened (V5). A claim of compliance needs measurement | **Hold.** Do not assume. RA s.4(2) and (3) still apply to "manufacture" |
| R5. Accredited lab or chamber | pre-compliance, final certification | lab's own authority | At DVT and before any sale |

**Receive-only use.** Under s.4(1) a receiver is still "radio apparatus"; the broadcasting-only exemption covers only broadcast reception, so other receivers rely on RR s.15 (ASSUMPTION, V5). On the interception side see table row 14. **NFC and 125 kHz "reading" is not receive-only:** the reader emits a field, so it follows routes R1 to R4. A transceiver chip used only in receive mode is still transmit-capable apparatus; for early work prefer true receive-only hardware.

## 9. Recommended changes

These are proposals for the chief-architect. I have not edited `docs/requirements.md`.

**REQ-404 (rewrite, closes F01).**
> No Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware shall be bought, and no transmit feature on those radios shall be enabled, until (a) compliance-engineer's WP-014 memo records checks V1 to V3 as closed with no applicable order under Radiocommunication Act s.5.01 (or the order's terms recorded and a lawyer's written view obtained), and (b) Matthew has signed off. Transmission of any rolling-code, hopping-code, encrypted or vehicle-key protocol, relay, and continuous or swept carriers are barred in every build and band, not only on "vehicle or access-control bands". Verification: I, T (negative tests per REQ-402).

Reason: the law targets device classes and functions, not bands. "Vehicle or access-control bands" is undefined and does not govern purchase, possession or publication.

**New requirement (closes F02), Must, all tiers.**
> No over-the-air transmission from any radio that has no ISED certification, or outside the grant of a certified module, until compliance-engineer has recorded the legal basis (RR route R2, R3 or R4 in WP-014 section 8). Until then radio tests are conducted only, into a load or attenuator in a shielded enclosure, with measured leakage recorded.

**New requirement (receive features), Must.** Raw capture, packet capture and monitor mode (REQ-050, 113, 114) work only on the owner's equipment, broadcast or public-by-design signals, or with consent; are off by default; and keep captures on the device (RA s.9(2), CC s.184).

**REQ-405 (amend).** The lab test mode is conducted-only, owner action plus the confirm gate, time-limited, logged (REV-001 F19), because a continuous carrier fits the RA s.4(4) jammer definition.

**§8.9 note on REQ-404 (replace).** Add RA s.4(5) and s.5.01(1) and (2); CC s.333.2(1) and (2); the 2024-06-20 and 2024-07-20 in-force dates; "no order found, Gazette Part II and ISED site not yet searched"; the unreproduced 2026-11-01 date.

**TX limits approach.**
1. **Default deny.** Firmware transmits only on channels listed in the TX limits table. No user-tunable transmit frequency. Receive tuning is free, subject to row 14.
2. **Table columns.** Add to the planned columns (band, region, maximum power, duty cycle, source section): legal basis (certified module grant, licence-exempt standard, developmental licence, conducted only), OTA status per phase (barred, conducted only, permitted), and protocol class (fixed-code replayable; rolling, hopping or encrypted view-only).
3. **Limits come from ISED documents (RSS-Gen, RSS-210) that have not been opened.** WP-014 part 2 fills the numbers after V5. No power or duty-cycle figure should be quoted from this memo.
4. **Watch list for the table.** 125 kHz, 13.56 MHz, and the Sub-GHz bands in REQ-050 are the frequencies commonly used by access cards, vehicle immobilisers and keyless entry (ASSUMPTION: general knowledge, no source opened). These bands get conducted-only status in Proto-A until V1, V4 and V5 close.
5. **Enforcement point.** The tool radios connect only to the MCU, which holds the limits and the confirm button (REV-001 F04). The region lock and rules D1 to D7 cannot be bypassed from Linux.
6. **REQ-050's 868 MHz** is a European band. Mark it receive-only, or absent, for the Canada region until V5 shows it is lawful to transmit there.

## 10. Where Matthew should get a lawyer's opinion

Use a Canadian lawyer with telecommunications or criminal-law experience. Ask in writing.

1. **s.5.01 order and exemption.** Whether any order exists; whether Matthew's device or parts fall in it; how to apply for an exemption under s.5.01(2).
2. **"Manufacture" and "import" for a personal build.** Whether building one prototype, or ordering parts from abroad, engages RA s.4(2), (3) or (5).
3. **Jammer definition (s.4(4)).** Whether an uncertified prototype that can emit a carrier is a "jammer", and whether a developmental licence is the right cover.
4. **CC s.333.2 and open publication.** Whether "makes available" reaches publishing source code and designs; whether "knowing that the device has been used" attaches to the class of device; what notices, scope limits and removals reduce risk; whether code is an "electronic device".
5. **Interception.** How RA s.9(2), CC s.184 and s.342.1(1)(b) apply to receive, raw-capture and packet-capture features (REQ-050, 113, 114).
6. **Before giving a unit to anyone, or selling.** All of the above, plus certification route, labelling, trademark clearance (see `docs/compliance/codename-hardline.md`), product liability and battery shipping.
7. **GPL-3.0 reuse** (F22) and the repo licence (REQ-414): a separate licensing opinion if Flipper firmware is reused.

## 11. Compliance sign-off (input to the Phase 1 gate and REV-002)

| Finding | Status | Condition to close |
|---|---|---|
| F01 (blocker) | **Not cleared.** Statute analysis done; no order found; three sources unopened | V1, V2, V3 closed; REQ-404 rewritten; or REQ-404 baselined as an explicit legal hold on all RF purchases and transmit features |
| F02 (major) | **Route defined.** R1 usable now; R2 preferred; R3 and R4 on hold | New REQ added; V4 and V6 answered before any OTA test from an uncertified radio |

Findings in this file are drawn from statute text read in Justice Canada's consolidation, plus unopened web-search pointers. They are not legal advice and do not authorise any purchase or transmission.
