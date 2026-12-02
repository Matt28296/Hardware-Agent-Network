# WP-014 (part 1): legal status in Canada of a Flipper-type handheld (REV-001 F01 and F02)

- Work package: WP-014 part 1. Owner: compliance-engineer. Requested by: chief-architect, for Matthew.
- Date read: 2026-12-01. Updated the same day to fold in checks V1 to V3, which the main session opened (section 1, E1 to E8). Every finding carries this date because the rules change. Re-check before relying on it.
- Scope: Canada only (AS-02, Q4 option a). The US (FCC) is not covered.
- Status: **research memo. This is not legal advice.** The compliance-engineer is not a lawyer. Section 10 lists the points where Matthew should get a Canadian lawyer's opinion.
- Result: **F01 can now be marked cleared with conditions** (section 0, C1 to C6): V2 closed (the 2026-11-01 change is the repeal of s.12, ticket offences); V3 closed as far as sources allow (latest government status, April 2026: still examining options); V1 substantially closed (no order found by four routes), with residual check V1b (Gazette's own index and ISED site for orders after 2026-09-21). F02 is unchanged. V4 to V6 remain open.

## 0. Answer

**Update 2026-12-01: checks V1 to V3 folded in. F01 can be marked cleared with conditions.** This is a project-gate recommendation, not a legal opinion.

Based on the statutes read, nothing in the Radiocommunication Act, its Regulations or Criminal Code s.333.2 makes it unlawful for Matthew to design a Flipper-type device, own one, and use it on things he owns or is authorised to test, and no provision found bars publishing a design. Three things limit this.

1. **Radiocommunication Act s.4(5)** bans making, importing, selling or possessing any apparatus, device or component that the Minister has specified by order under s.5.01(1). **No such order was found** by four routes (section 2): the statute, ISED's forward regulatory plan (E5), the national action plan page (E6: in April 2026 ISED was still "examining options" and using existing powers) and a Gazette-targeted search (E7). This is evidence of absence, not proof: the Gazette's own index was not searched, nothing after 2026-09-21 was checked, and an order may incorporate a device list outside the Gazette (s.5.02). s.5.01 also limits any order to devices likely used to intercept radiocommunications.
2. Over-the-air transmission from **uncertified** radios has no cleared legal basis yet (s.4(1)); until it does (F02, V4, V6), transmit only into a load (conducted) or use certified modules within their grant.
3. Criminal Code s.333.2 needs a theft purpose (possession) or knowledge of theft use (making, distributing, "making available"), so lawful research does not commit it. It is the main reason for rules D1 to D7 in section 4 and for a lawyer's review before publishing radio transmit code.

**The "last amended 2026-11-01" date is explained (V2):** it is the repeal of s.12 (ticket offences), not a change to s.4, s.5.01 or s.10, which are unchanged since 2024-06-20 (section 3).

**F01 conditions.**
- C1. Residual check V1b: search the Gazette's own index and ISED's orders list for any order under s.5.01 dated after 2026-09-21. Log the date and result in this file on the day any RF purchase is approved. If an order appears, F01 re-opens and section 7 row 3 returns to Hold.
- C2. REQ-404 rewritten per section 9 (hard bars on rolling-code, relay, continuous-carrier transmit in all builds and bands).
- C3. Rules D1 to D7 adopted by security-engineer and firmware-engineer (D2 tightened, section 9).
- C4. F02 stays open: no over-the-air transmit from uncertified radios until V4 and V6. Clearing F01 buys parts; it does not enable transmitting.
- C5. A Canadian lawyer reviews before publishing RF firmware or schematics, giving a unit to anyone, or selling (section 10).
- C6. Re-run V1b at each phase gate.

**Selling or handing units to anyone else is not allowed** until certification and legal advice.

## 1. Sources and what could not be opened

| ID | Source | How read | Date read |
|---|---|---|---|
| RA | Radiocommunication Act, R.S.C. 1985, c. R-2. Justice Canada consolidation XML `eng/acts/R-2.xml` (Act point-in-time 2024-06-20, consolidated 2025-07-24) | Justice Canada's own GitHub repository https://github.com/justicecanada/laws-lois-xml, clone at commit 855cdfc6 (Laws Site Update 2026-11-16). Canonical page https://laws-lois.justice.gc.ca/eng/acts/R-2/ **not opened** (proxy 403). | 2026-12-01 |
| RR | Radiocommunication Regulations SOR/96-484, `eng/regulations/SOR-96-484.xml` (point-in-time 2021-04-01) | same repository | 2026-12-01 |
| CC | Criminal Code R.S.C. 1985, c. C-46, `eng/acts/C-46.xml` (point-in-time 2026-07-18, consolidated 2026-07-21) | same repository | 2026-12-01 |
| C69 | S.C. 2024, c. 17 (Bill C-69), Divisions 35 and 36, ss. 368 to 382, 379, 384 | same repository, `annual-statutes-lois-annuelles/en/2024/2024-c17_E.xml` | 2026-12-01 |
| REV-001 | `docs/reviews/REV-001-requirements.md`, F01, F02, D2b | project file. It quotes the Justice Laws section pages, the Justice Division 36 explainer and ISED's certification Q&A (Q57, Q6, Q13). **I did not re-open those pages.** Statements resting only on REV-001 are marked "per REV-001". | 2026-12-01 |
| WEB | Web-search result titles and URLs (five queries) | pointers only; no page text was returned | 2026-12-01 |
| E1 | Radiocommunication Act, Justice Laws main page https://laws-lois.justice.gc.ca/eng/acts/R-2/ | opened by the main session, 2026-12-01. "Act current to 2026-11-12", last amended 2026-11-01. Amendments table: 1992, c. 47, s. 84 (Sch., s. 14) dated 2026-11-01; 2024, c. 17 dated 2024-06-20 | 2026-12-01 |
| E2 | Point-in-time index https://laws-lois.justice.gc.ca/eng/acts/R-2/PITIndex.html | opened by the main session, 2026-12-01. Versions 2026-11-01 to 2026-11-12 and 2024-06-20 to 2026-10-31 | 2026-12-01 |
| E3 | Full text https://laws.justice.gc.ca/eng/acts/r-2/fulltext.html | opened by the main session, 2026-12-01. s.12 reads "[Repealed, 1992, c. 47, s. 84 (Sch., s. 14)]". History: s.4 last amended 2024, c. 17, s. 380; s.5.01 2024, c. 17, s. 381; s.10 2014, c. 39, s. 180 | 2026-12-01 |
| E4 | Justice Laws "amendments not in force" page (as of 2026-06-14) and the Act PDF table of provisions | **search-result snippets only, not opened.** Lists 1992, c. 47, s. 84 (Sch., s. 14), "Section 12 is repealed"; s.12 titled "Ticket offences". Corroborated by my own XML copy (section 3) | 2026-12-01 |
| E5 | ISED forward regulatory plan, spectrum and telecommunications sector https://ised-isde.canada.ca/site/acts-regulations/en/forward-regulatory-plan/spectrum-and-telecommunications-sector (modified 2026-03-31) | opened by the main session, 2026-12-01 | 2026-12-01 |
| E6 | National action plan on combatting auto theft https://www.publicsafety.gc.ca/cnt/cntrng-crm/autothft-cntrvhcls/ctn-pln-en.aspx (modified 2026-09-21) | opened by the main session, 2026-12-01 | 2026-12-01 |
| E7 | Site-restricted web search (gazette.gc.ca, ised-isde.canada.ca, canada.ca), Radiocommunication Act orders 2026 | search-engine check by the main session, 2026-12-01; not the Gazette's own index | 2026-12-01 |
| E8 | ISED "Consultation Relating to the Use of Radiocommunication Devices in Auto Theft" https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/learn-more/key-documents/consultations/consultation-relating-use-radiocommunication-devices-auto-theft | **search snippet only, not opened** | 2026-12-01 |

**Not opened by anyone, as of 2026-12-01.** The proxy blocks me from `laws-lois.justice.gc.ca`, `canadagazette.gc.ca`, `ised-isde.canada.ca` and `canada.ca` (403 or no connection), so I did not re-fetch. Items E1 to E8 below were opened by the main session through WebFetch on 2026-12-01 and reported to me; I cite them as "opened by the main session, 2026-12-01" and have not seen the pages myself. Still unread by anyone:

1. The Canada Gazette's own Part I and Part II index (V1b).
2. The ISED consultation page itself and any "what we heard" report; RSP-100, RSS-Gen, RSS-210, the Licence-exempt Radio Apparatus Standards List; the Certification and Engineering Bureau Q&A (V4, V5).
3. Any ISED page written after 2026-09-21 on this subject.

The consolidated XML is a convenience copy and lags the official site (section 3); the official text is the Statutes of Canada and the Justice Laws Website. A lawyer should work from the official version.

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

**Has the Minister made an order? None found as of 2026-12-01 (V1 substantially closed). Absence is not proven; residual check V1b is open.**

| Check | Result (2026-12-01) | Weight |
|---|---|---|
| Justice Canada consolidation: all `eng/regulations/*.xml` searched for "subsection 5.01", "subsection 4(4)", "subsection 4(5)" and titles with radio, jammer, spectrum (my own, first pass) | No instrument under s.5.01. Only instruments found under the Act are the jammer exemption orders (SOR/2019-269, SOR/2024-7, SOR/2024-94, SOR/2025-63; these exempt from s.4(4) and are made under s.14(1), which I misdescribed in the first pass as under s.4(4)) and older s.4(1)/9(1)(b) security exemption orders (SOR/2002-223 to SOR/2015-36) | Weak: the mirror lags the official site (section 3) and ministerial orders may not be in it |
| ISED forward regulatory plan, spectrum and telecommunications sector, modified 2026-03-31 (E5, opened by the main session 2026-12-01) | Three planned initiatives: amendments to the Radiocommunication Regulations (clarity and accuracy), a jammer exemption order for certain law enforcement agencies, and a jammer exemption order for suppliers (both under s.14(1)). None concerns s.5.01, s.4(5), auto-theft devices or Flipper-type devices | Moderate: a plan of intended instruments; it does not prove none was made outside the plan |
| National action plan on combatting auto theft, ISED commitment, modified 2026-09-21 (E6, opened by the main session 2026-12-01) | Amendments to the Act completed June 2024. April 2026: ISED "continues to examine options to introduce new measures" and uses existing powers meanwhile. No order described as made or in force; s.5.01 and s.4(5) never mentioned | **Strongest item.** It is the department that would make the order, describing its own status as of April 2026 on a page last modified 2026-09-21, about ten weeks before this memo. Still an inference from silence |
| Site-restricted web search of gazette.gc.ca, ised-isde.canada.ca and canada.ca for Radiocommunication Act orders in 2026 (E7, main session 2026-12-01) | Returned the Part I pre-publication of the Jammer Exemption Order (Certain Law Enforcement Agencies), 2026-10-10, and a Part I notice SMSE-012-26 (2026-11-07). No order under s.5.01 | Weak to moderate: search-engine check, not the Gazette's own index. The jammer item shows the search does surface 2026 Gazette orders |
| Web search, first pass (me) | No result naming an order | Weak: titles only |
| Canada Gazette Part II index, searched directly | **Not done** | Residual gap (V1b) |
| ISED spectrum site orders list, read directly | **Not done** | Residual gap (V1b) |

**Judgment.** Four routes agree that no order was made by April 2026 (ISED's own status) and none shows on pages modified up to 2026-09-21 or in the Gazette search (E7): the statute (no content without an order), the department's own plan, the forward plan, and the Gazette search. The gap is the ten weeks after 2026-09-21 and the lack of a direct index check. This is enough to clear F01 with the conditions in section 0; it is not enough to treat the position as permanent. s.5.02 incorporation (above) is why the Gazette check alone could never be conclusive and why the ISED site and V6 matter.

**If an order is found,** record: its title and registration number, the specified apparatus or class (by name, frequency or function), the "purpose" it names, its exemption terms and conditions, any incorporated list (5.02), and its date in force. Then re-run section 5 against it and send it to the lawyer.

## 3. (b) What changed on 2026-11-01

**Resolved 2026-12-01 (check V2).** REV-001 F01 reports the Justice Laws page as "current to 2026-11-12, last amended 2026-11-01". The main session opened the Justice Laws pages (E1 to E3) and the change is **not** to s.4, s.5.01 or the penalties.

- The amendments table lists two entries: 1992, c. 47, s. 84 (Sch., s. 14), dated 2026-11-01, and 2024, c. 17, dated 2024-06-20 (E1). Point-in-time versions are 2024-06-20 to 2026-10-31 and 2026-11-01 to 2026-11-12 (E2).
- Full text: section 12 now reads "[Repealed, 1992, c. 47, s. 84 (Sch., s. 14)]". History notes: s.4 last amended 2024, c. 17, s. 380; s.5.01 by s. 381; s.10 in 2014 (E3).
- My own copy of the Act (Justice Canada's XML, consolidated 2025-07-24) lists "1992, c. 47, s. 84 (Sch., s. 14)" under "Amendments not in force" with the text "Section 12 is repealed", and s.12 there is headed "Ticket offences". So the 2026-11-01 event is that deferred repeal coming into force. It matches E4 and was checked in a file I opened.
- Effect on this project: **none identified.** Section 12 let the Governor in Council designate offences for ticketing (ticket summonses). It is not part of s.4(5), s.5.01, s.10 or s.15.1. ASSUMPTION: no effect on how the s.10 offences or the s.15.1 penalties are enforced; lawyer point 1 covers it if it matters.
- The text of s.4(4), s.4(5), s.5.01 and s.10 that I analysed is the text still in force. The 2024-06-20 version was in force until 2026-10-31 (E2), and the only later amendment is the s.12 repeal (E1).

**Correction to my first-pass reasoning.** I had found `eng/acts/R-2.xml` unchanged across 29 mirror updates up to 2026-11-16 and read that as no change. The mirror is a lagging copy: its Act-level consolidation date is 2025-07-24 and it still shows s.12 in force. So the mirror cannot show 2026-11-01 changes, and my regulation-search result in section 2 (mirror only) is weaker than I rated it. The official Justice Laws pages (E1 to E3) govern. The "Current to October 19, 2026 / Last amended June 20, 2024" PDF title I saw in search results was an older snapshot, before 2026-11-01.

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

**Update 2026-12-01: the most recent government status found is E6 (April 2026): ISED is still examining options and relies on existing powers. No statement naming Flipper-type devices was found. This is indirect evidence, so treat the position as "no order, no new ban, still under review", not as a guarantee.**

| Date | Item | Source | Status |
|---|---|---|---|
| 2024-02 | Government announced a ban on Flipper Zero-type devices | `docs/requirements.md` §8.9 note on REQ-404 (brief BR-R3) | Not re-opened |
| 2024-02-29 | Report that legitimate users could seek exemptions ("licensed, not banned") | The Logic, https://thelogic.co/briefing/flipper-zeros-to-be-licensed-not-banned-says-francois-philippe-champagne/ (REV-001 D2b, confirmed there) | Not re-opened |
| 2024-03 | Narrowed to illegitimate use | requirements.md §8.9 note | Not re-opened |
| 2024-06-20 | Parliament enacted a power to specify devices **by order, with an exemption power** (RA s.4(5), 5.01) in place of a statutory ban, and criminalised possession or supply of theft devices (CC s.333.2, in force 2024-07-20) | RA, CC, C69 (opened) | Confirmed. This matches the narrowing: targeted by order and exemption, not a flat ban |
| 2024 (date not read) | ISED "Consultation Relating to the Use of Radiocommunication Devices in Auto Theft" | https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/learn-more/key-documents/consultations/consultation-relating-use-radiocommunication-devices-auto-theft (E8) | **Page not opened.** A search snippet says it targets code or crypto grabbers, keyless relay attack units, keyless repeaters and programmable non-OEM keys. Closing date and any "what we heard" report unknown. Per E6, comments were accepted until 2024-08-12 |
| 2024-06 to 2026-09-21 | National action plan on combatting auto theft, ISED commitment (E6, opened by the main session, 2026-12-01, page modified 2026-09-21). Amendments to the Act completed June 2024. Consultation comments accepted until 2024-08-12; November 2024 input under review; May 2025 still examining comments and evaluating approaches; **April 2026: ISED "continues to examine options to introduce new measures"** and meanwhile uses existing powers (seizing uncertified equipment, asking retailers to pull certain devices, penalties for prohibited devices) | https://www.publicsafety.gc.ca/cnt/cntrng-crm/autothft-cntrvhcls/ctn-pln-en.aspx | **Opened (by the main session).** Latest government position found. The page never mentions s.5.01 or s.4(5) and describes no order as made or in force |
| 2024 onward | Pointers returned by search, not opened: ISED Question Period Note ISI-2024-QP-00053 (https://search.open.canada.ca/qpnotes/record/ic%2CISI-2024-QP-00053); Senate committee follow-up brief SM-C-69 (https://sencanada.ca/Content/Sen/Committee/441/NFFN/briefs/SM-C-69_Follow-up_ISED_b.pdf). The ISED forward regulatory plan was opened by the main session (E5): no s.5.01, s.4(5), auto-theft or Flipper-type item | as listed | Pointers: **not opened**. E5: opened |
| after the consultation | Any order, guidance or announcement specific to Flipper-type devices | none found (E5, E6, E7) | **Residual gap:** nothing checked after 2026-09-21 (V1b). ISED's stated approach to date is existing powers, not a new order or a product-category ban |

## 6. Open checks that decide F01 and F02

Someone with browser access to Canadian government sites does these (the lead, or Matthew). None needs a lawyer. Record each result in this file. V1 to V3 were opened by the main session on 2026-12-01 and are folded in below.

| # | Check | Status 2026-12-01 | Result and what remains |
|---|---|---|---|
| V1 | Any order under RA s.5.01(1) or (2) | **Substantially closed. Residual check V1b open** | No order found. ISED's forward regulatory plan (E5, modified 2026-03-31) lists three initiatives, none under s.5.01. The national action plan page (E6, modified 2026-09-21) says ISED is still examining options as of April 2026 and uses existing powers; it names no s.5.01 order. A site-restricted web search (E7) returned no order. **Remains (V1b):** search the Gazette's own Part II and Part I index for "5.01", "Radiocommunication Act" and "specify" from 2024-06-20 to date, and read ISED's spectrum site orders list, for anything after 2026-09-21 (E7 was a search-engine check, not the index). Repeat on the day any purchase is approved. https://gazette.gc.ca/ and https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en |
| V2 | Identify the 2026-11-01 change to the Radiocommunication Act | **Closed** | The change is the coming into force of 1992, c. 47, s. 84 (Sch., s. 14): section 12 (ticket offences) repealed (E1, E3; E4 snippet; and my own Justice Canada XML copy lists exactly this item under "Amendments not in force" with the text "Section 12 is repealed"). Section 4 last amended 2024, c. 17, s. 380; s.5.01 by s. 381; s.10 in 2014 (E3). The amendments table shows no other change since 2024-06-20 (E1). Section 3 |
| V3 | ISED consultation, "what we heard", and any ISED statement on Flipper-type devices | **Closed as far as sources allow; limits recorded** | The latest government status is E6 (April 2026). ISED consulted on code or crypto grabbers, keyless relay attack units, keyless repeaters and programmable non-OEM keys (E8, search snippet only). No ISED statement naming Flipper-type devices was found, and no "what we heard" report. The consultation page itself was not opened by anyone. Section 5 |
| V4 | Open RSP-100 and RSS-Gen sections on R&D, experimentation and demonstration exemptions, and the developmental licence process (form, fee, whether it is needed in licence-exempt bands). Open ISED certification Q&A Q57, Q6, Q13 that REV-001 quotes | **Open** | Gates F02 route R3. https://ised-isde.canada.ca/site/certification-engineering-bureau/en/common-questions-and-answers |
| V5 | Open the Licence-exempt Radio Apparatus Standards List (RR s.15) and RSS-210 and RSS-Gen limits for 125 kHz, 13.56 MHz and Sub-GHz | **Open** | Gates the TX limits table (WP-014 part 2) and rows 9 and 10 |
| V6 | Write to ISED (Spectrum Management or the Certification and Engineering Bureau) asking: does the R&D exemption cover a personal prototype; is a developmental licence needed for ISM-band tests; has an order been made under s.5.01 | **Open** | Gates F02 route R3. The third question also gives a written answer on V1 |

**Fallback.** If V1b finds an order, or cannot be done before the purchase approval, revert to REV-001's own fallback: baseline REQ-404 as an explicit legal hold on all RF purchases and transmit features.

## 7. Activity table (Canada, personal prototype, lawful use on things Matthew owns or is authorised to test)

Status values: allowed, allowed with conditions, hold, not allowed. "Hold" means do not do it until the named check is closed. ASSUMPTION marks where the basis rests on an unopened ISED document.

**Changes in the 2026-12-01 update:** row 3 moves from Hold to Allowed with conditions. Row 9 stays on Hold but its gate changes from V1 to row 7 and V5. Rows 2, 4, 5 and 16 keep their status; their basis now says "no order found". Rows 7, 10, 16, 17 and 18 are unchanged in status.

| # | Activity | Status | Basis and conditions |
|---|---|---|---|
| 1 | Buy non-radio parts: IR LEDs and receivers, iButton contact, MCU, display, battery, GPIO | **Allowed** | IR is outside "radiocommunication", which is limited to waves "lower than 3 000 GHz" (RA s.2). iButton is contact-only. Battery rules are separate (power-engineer) |
| 2 | Buy receive-only RF parts (an RTL-SDR-type receiver) | **Allowed with conditions** | s.4(5) could reach "component[s]" if specified (no order found, section 2). Possession of radio apparatus needs authorisation unless exempt (RA s.4(1), RR s.15). ASSUMPTION: receive-only devices meet ISED's receiver rules (RSS-Gen, V5) |
| 3 | Buy Sub-GHz, NFC 13.56 MHz or 125 kHz transceiver ICs, modules or dev kits | **Allowed with conditions** (was Hold until V1) | s.4(5) covers "import ... possess" and components, but without an order it has no content; none found (section 2). Conditions: (1) check V1b logged on the day of the purchase approval; (2) prefer ISED or FCC certified modules and parts stocked in Canada, which limits the "import" question (lawyer point 2); (3) Matthew approves each purchase; (4) buying does **not** release over-the-air use (rows 7, 9, 10). If an order appears, this row returns to Hold
| 4 | Build, assemble and own the prototype | **Allowed with conditions** | No provision found that bars it; RA s.4(2) and (3) restrict "manufacture" of apparatus needing certification or meeting standards, and whether a one-off personal build counts is a lawyer point. Conditions: no OTA transmission from uncertified radios (row 7), rules D1 to D7, RF purchases per row 3 |
| 5 | Possess the finished prototype | **Allowed with conditions** | RA s.4(1) (licence or exemption), s.4(4) jammer definition (section 4), s.4(5) (no order found, re-check V1b), CC s.333.2(1) (purpose) |
| 6 | Transmit conducted: radio output wired into a load or attenuator in a shielded enclosure | **Allowed with conditions** | "Radiocommunication" means propagation "in space without artificial guide" (RA s.2). A wired path into a load is not that on the text. ASSUMPTION: leakage is negligible. Measure it. Minimum power, time-limited |
| 6a | Low-level VNA or signal-generator stimulus into an NFC coil, 125 kHz coil or Sub-GHz antenna of Matthew's own boards, and coupled measurements between them (added 2026-12-02, REV-003 R3-F05) | **Allowed with conditions inside the shielded enclosure only; Hold in open air** | Interim ruling in section 13. Treated as emission from the instrument plus the antenna, not as "no TX". ASSUMPTION on the legal characterisation; question 5 of the ISED letter asks. Buying the VNA is separate: REQ-404 (V1b on the day, Matthew's approval) |
| 7 | Transmit over the air from an **uncertified** radio on any band | **Hold** | RA s.4(1) bars operating radio apparatus without authorisation unless exempt. No legal basis recorded yet (route in section 8). Until then, row 6 only |
| 8 | Transmit over the air from a **certified module** inside its grant (Wi-Fi, Bluetooth, cellular) | **Allowed with conditions** | RA s.4(2), RR s.21 (TAC for Category I). ASSUMPTION on grant terms (RSS-Gen modular rules, V5). Must not change RF settings or identifiers (REQ-406) |
| 9 | Sub-GHz over-the-air TX (315, 433, 868, 915 MHz bands per REQ-050) | **Hold** (reason changed: was V1, now row 7 and V5) | V1 no longer gates this row. It stays on hold because the radios are uncertified (row 7, F02: V4, V6) unless a certified module is used within its grant (row 8), and because 868 MHz is a European band; ASSUMPTION it is not licence-exempt in Canada (V5), so RX-only for the Canada region until shown otherwise |
| 10 | NFC 13.56 MHz and 125 kHz: reading, writing, emulating own tags | **Hold** for uncertified hardware; **allowed with conditions** for certified reader modules within grant | A reader emits an RF field, so it is **not** receive-only. Own or authorised tags only. No payment-card cloning, emulation or relay (charter; CC s.342.01) |
| 11 | Transmit any rolling-code, hopping-code, encrypted or vehicle-key protocol | **Not allowed** | Charter bar and REQ-402; CC s.333.2; s.4(5) risk. Rule D1 |
| 12 | Jam, send continuous or swept carriers over the air, or flood | **Not allowed** | RA s.4(4); s.9(1)(b) (interfering with radiocommunication "without lawful excuse"); charter |
| 13 | IR transmit and iButton emulate on equipment owned or authorised | **Allowed** | Not radiocommunication (RA s.2). CC s.342.1 and 430 apply only to misuse |
| 14 | Receive and record signals (any band), decode, save | **Allowed with conditions** | RA s.9(2): no one may "intercept and make use of, or intercept and divulge, any radiocommunication" unless permitted by the originator or intended recipient; s.9(3) excludes broadcasting; RR s.54 lists prescribed exceptions. CC s.184, 191, 342.1(1)(b). Conditions: record only own equipment, broadcast or public-by-design signals, or with consent. Never use or share third-party private traffic. Raw capture (REQ-050) and packet capture (REQ-113, 114) stay local and off by default |
| 15 | Publish non-RF material (docs, CAD, PCB, UI code) | **Allowed with conditions** | Licence register and trademark rules (REQ-411 to 413) |
| 16 | Publish RF firmware and schematics, including capture and replay code | **Hold** until rules D1 to D7 are built into the firmware and a lawyer has reviewed the first release | CC s.333.2(2) "distributes or makes available"; source code arguably not a "device" (s.342.2(4)(b) contrast); s.4(5) (no order found, V1b). Add the lawful-use notice and the GPL-3.0 position (REQ-411, F22) |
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
> No Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware shall be bought, and no transmit feature on those radios shall be enabled, until (a) compliance-engineer's WP-014 memo records, as of the purchase date, that no order under Radiocommunication Act s.5.01 applies (check V1b logged), or, if an order exists, its terms are recorded and a lawyer's written view is obtained, and (b) Matthew has signed off. Over-the-air transmission on those radios is further gated by the new F02 requirement below. Transmission of any rolling-code, hopping-code, encrypted or vehicle-key protocol, relay, and continuous or swept carriers are barred in every build and band, not only on "vehicle or access-control bands". Verification: I, T (negative tests per REQ-402).

Reason: the law targets device classes and functions, not bands. "Vehicle or access-control bands" is undefined and does not govern purchase, possession or publication.

**New requirement (closes F02), Must, all tiers.**
> No over-the-air transmission from any radio that has no ISED certification, or outside the grant of a certified module, until compliance-engineer has recorded the legal basis (RR route R2, R3 or R4 in WP-014 section 8). Until then radio tests are conducted only, into a load or attenuator in a shielded enclosure, with measured leakage recorded.

**New requirement (receive features), Must.** Raw capture, packet capture and monitor mode (REQ-050, 113, 114) work only on the owner's equipment, broadcast or public-by-design signals, or with consent; are off by default; and keep captures on the device (RA s.9(2), CC s.184).

**REQ-405 (amend).** The lab test mode is conducted-only, owner action plus the confirm gate, time-limited, logged (REV-001 F19), because a continuous carrier fits the RA s.4(4) jammer definition.

**§8.9 note on REQ-404 (replace).** Add RA s.4(5) and s.5.01(1) and (2); CC s.333.2(1) and (2); the 2024-06-20 and 2024-07-20 in-force dates; "no order under s.5.01 found as of 2026-12-01 (Justice Laws, ISED action-plan page and Gazette search, section 2); Gazette Part II index not yet searched directly for orders after 2026-09-21". Replace the "last amended 2026-11-01" wording with: the 2026-11-01 change is the repeal of RA s.12 (ticket offences); s.4, s.5.01 and s.10 unchanged since 2024-06-20 (section 3).

**Align D2 with ISED's stated targets (proposal to security-engineer).** ISED's consultation lists code or crypto grabbers, keyless relay attack units, keyless repeaters and programmable non-OEM keys (E8, search snippet only). Rules D1 to D3 already exclude the first three. Add to D2: no feature that stores a key-fob signal and re-emits it for a vehicle, and no key-programming, so the device is not a "programmable non-OEM key". D4 replay must not be offered for any vehicle-entry band profile.

**TX limits approach.**
1. **Default deny.** Firmware transmits only on channels listed in the TX limits table. No user-tunable transmit frequency. Receive tuning is free, subject to row 14.
2. **Table columns.** Add to the planned columns (band, region, maximum power, duty cycle, source section): legal basis (certified module grant, licence-exempt standard, developmental licence, conducted only), OTA status per phase (barred, conducted only, permitted), and protocol class (fixed-code replayable; rolling, hopping or encrypted view-only).
3. **Limits come from ISED documents (RSS-Gen, RSS-210) that have not been opened.** WP-014 part 2 fills the numbers after V5. No power or duty-cycle figure should be quoted from this memo.
4. **Watch list for the table.** 125 kHz, 13.56 MHz, and the Sub-GHz bands in REQ-050 are the frequencies commonly used by access cards, vehicle immobilisers and keyless entry (ASSUMPTION: general knowledge, no source opened). These bands get conducted-only status in Proto-A until V1, V4 and V5 close.
5. **Enforcement point.** The tool radios connect only to the MCU, which holds the limits and the confirm button (REV-001 F04). The region lock and rules D1 to D7 cannot be bypassed from Linux.
6. **REQ-050's 868 MHz** is a European band. Mark it receive-only, or absent, for the Canada region until V5 shows it is lawful to transmit there.

## 10. Where Matthew should get a lawyer's opinion

Use a Canadian lawyer with telecommunications or criminal-law experience. Ask in writing.

1. **s.5.01 order and exemption.** Whether any order exists; whether Matthew's device or parts fall in it; how to apply for an exemption under s.5.01(2). Ask also whether an order or incorporated device list (s.5.02) could exist that is not in the Gazette, since the V1 evidence is indirect (section 2).
2. **"Manufacture" and "import" for a personal build.** Whether building one prototype, or ordering parts from abroad, engages RA s.4(2), (3) or (5).
3. **Jammer definition (s.4(4)).** Whether an uncertified prototype that can emit a carrier is a "jammer", and whether a developmental licence is the right cover.
4. **CC s.333.2 and open publication.** Whether "makes available" reaches publishing source code and designs; whether "knowing that the device has been used" attaches to the class of device; what notices, scope limits and removals reduce risk; whether code is an "electronic device".
5. **Interception.** How RA s.9(2), CC s.184 and s.342.1(1)(b) apply to receive, raw-capture and packet-capture features (REQ-050, 113, 114).
6. **Before giving a unit to anyone, or selling.** All of the above, plus certification route, labelling, trademark clearance (see `docs/compliance/codename-hardline.md`), product liability and battery shipping.
7. **GPL-3.0 reuse** (F22) and the repo licence (REQ-414): a separate licensing opinion if Flipper firmware is reused.
8. **Test-instrument stimulus (added 2026-12-02).** Whether a low-level vector network analyser signal into one's own antenna or coil, inside a shielded enclosure or in the open, is "radiocommunication" or the operation of "radio apparatus" under RA s.2 and s.4(1), and whether the instrument itself needs authorisation (section 13).

## 11. Compliance sign-off (input to the Phase 1 gate and REV-002)

Updated 2026-12-01 after checks V1 to V3 were folded in (evidence opened by the main session, section 1). This is the compliance-engineer's recommendation to Matthew. It is not legal advice and Matthew decides.

| Finding | Status | Basis | Conditions and what stays open |
|---|---|---|---|
| F01 (blocker) | **Cleared with conditions** (was: not cleared) | No order under RA s.5.01 found by four routes (section 2). The 2026-11-01 change is the repeal of s.12, not s.4 or s.5.01 (section 3). The latest government status (April 2026) says ISED is still examining options (section 5). | C1 to C6 in section 0. Residual check **V1b** (Gazette's own index and ISED site for orders after 2026-09-21) is logged on the day of any purchase approval. Re-open F01 at once if an order appears |
| F02 (major) | **Route defined; unchanged.** R1 usable now; R2 preferred; R3 and R4 on hold | Not touched by V1 to V3 | New REQ added; V4 and V6 answered before any OTA test from an uncertified radio |
| Lawyer points (section 10) | **Seven stand; an eighth added 2026-12-02** (test-instrument stimulus) | V1 to V3 do not answer them | Lawyer before publishing RF firmware, giving or selling a unit |
| REV-003 R3-F05 (VNA into antennas) | **Interim ruling given 2026-12-02** (section 13): allowed inside the shielded enclosure with recorded leakage and the VNA at its lowest output; Hold in open air | Statute text read 2026-12-01; no ISED document opened that settles it (ASSUMPTION) | Question 5 added to the ISED letter. Buying the VNA still needs V1b on the day and Matthew's approval |
| REV-003 R3-F06 (V1b at G2) | **Complete for G2 with two named residuals** (section 12, second entry) | Justice Laws list of regulations under the Act, Gazette Part II issue indexes to 2026-11-18, ISED Act overview page | Residuals: no ISED orders listing found; 2026-12-02 Gazette issue not yet listed. Full re-run on the purchase day |

**Still open after this update:** V1b (residual Gazette and ISED check); V4 (RSP-100, RSS-Gen R&D exemption and developmental licence); V5 (Licence-exempt standards list, RSS-210, RSS-Gen limits, needed for the TX limits table); V6 (written question to ISED). Nothing here releases over-the-air transmission from uncertified radios, publication of RF firmware, or any transfer or sale.

Findings in this file are drawn from statute text read in Justice Canada's consolidation, government pages opened by the main session on 2026-12-01 (reported to me, not opened by me), and unopened web-search pointers. They are not legal advice and do not authorise any purchase or transmission. Nothing is bought without Matthew's approval.

## 12. Check log (V1b)

Entries are dated and added at the foot; earlier sections are not edited. V1b is defined in section 6 (row V1) and conditions C1 and C6 in section 0.

### 2026-12-02: V1b run at the G2 gate (architecture gate)

- **Run by:** the lead session (main session), 2026-12-02, for the G2 gate. **Logged by:** compliance-engineer. I did not open these pages myself for this entry; the evidence is as recorded in `docs/STATUS.md` ("Check V1b at the G2 gate"), and I cite it as reported.
- **Result:** no order under Radiocommunication Act s.5.01 found.
- **Evidence:**
  1. Canada Gazette Part II consolidated index to 2026-06-30 lists only Radiocommunication Act exemption orders and the section 12 commencement order (https://gazette.gc.ca/rp-pr/p2/2026/2026-06-30-c2/pdf/g2-160c2-eng.pdf, a search extract rather than the whole file).
  2. The indexes of the five Part II issues after 2026-09-21 (2026-09-23, 2026-10-07, 2026-10-21, 2026-11-04 and 2026-11-18, listed at https://gazette.gc.ca/rp-pr/p2/2026/index-eng.html) contain no instrument under the Radiocommunication Act.
- **Stated gaps (not checked):**
  1. ISED's own list of orders.
  2. A device list incorporated by reference (s.5.02), which would not appear in the Gazette index.
  3. The 2026-12-02 Gazette issue, if one was published that day.
  4. My own observations, not in the lead's list: the 2026-06-30 index is a search extract; Gazette Part I (proposed instruments) is not mentioned; no Part II issue is named between 2026-06-30 and 2026-09-21 apart from the consolidated index; and the 2026-12-02 evidence names no source later than the 2026-11-18 issue.
- **Effect on conditions:** the gaps in 1 to 3 are the same residual gaps section 2 already records (ISED site orders list; s.5.02). C1 asks for the ISED orders list as well as the Gazette, so this run is a **partial** V1b: it narrows the ten-week gap after 2026-09-21 to the Gazette side only. F01 stays cleared with conditions; it does not re-open. A complete V1b, including the ISED orders list, is still to be logged on the day any RF purchase is approved (PR-002 Part B, which also waits for O-1 and O-5).
- **Not legal advice.** Absence of an order in these indexes is not proof that none exists; ISED's written answer to question 4 of `docs/compliance/ISED-enquiry-draft.md` would give a direct answer.

### 2026-12-02, second entry: V1b completed for G2 with new evidence (REV-003 R3-F06)

- **Run by:** the lead session opened the Justice Laws page (E9, as reported to me); compliance-engineer then opened the pages E9 to E11 itself through WebFetch on 2026-12-02 and logs the result. WebFetch returns a small model's reading of the page, not the raw text, so list contents below are as that tool returned them; Matthew or the lead should eyeball E9 on the purchase day.
- **E9, Radiocommunication Act, Justice Laws main page** https://laws-lois.justice.gc.ca/eng/acts/R-2/ ("Act current to 2026-11-12"). The "regulations made under this Act" list shows **18 in force and 2 repealed**, matching the lead's count. As returned to me: 12 exemption orders under s.4(1) and para. 9(1)(b) (SOR/2002-223, 2002-224, 2004-284, 2007-193, 2008-292, 2009-67, 2010-29, 2010-52, 2010-116, 2010-135, 2010-156, 2012-34); 2 under para. 9(1)(c) (SOR/2001-206, 2002-16); 3 jammer exemption orders (SOR/2024-7, 2024-94, 2025-63); the Radiocommunication Regulations SOR/96-484 (12 + 2 + 3 + 1 = 18). Repealed: SOR/2015-36 (the only title naming s.4(4)) and SOR/2019-269 (a jammer order). **Difference from the lead's summary:** the lead lists s.4(4) among in-force exemption orders; the page as I read it shows s.4(4) only in the repealed SOR/2015-36. It does not change the result. **None of the 18 is an order under s.5.01 or one specifying devices for s.4(5).** With no such order, no device list can be incorporated by reference under s.5.02 (an incorporated list needs an order to attach to).
- **E10, Gazette Part II 2026 index page** https://gazette.gc.ca/rp-pr/p2/2026/index-eng.html (my fetch, 2026-12-02): 24 issues, newest **2026-11-18**; **no 2026-12-02 issue listed at the time of my fetch**, though the every-second-Wednesday schedule makes one due that day. The page lists registration numbers only, so it cannot identify a Radiocommunication Act instrument by itself; the title-level reading of the five post-2026-09-21 issues is the lead's entry above, cited as reported.
- **E11, ISED "Overview of the Radiocommunication Act"** https://ised-isde.canada.ca/site/ised/en/overview-radiocommunication-act-rsc-1985-c-r-2 (page dated 2026-08-04, my fetch): mentions no s.5.01, no s.4(5) and no list of orders; it refers only to exemption orders for the RCMP and National Defence, without a list. **E12:** one site-restricted search of ised-isde.canada.ca for an orders list returned no page that lists orders, and a general search returned only the Division 36 explainer, Justice Laws pages and the known jammer orders (SOR/2024-7, 2024-94, 2025-63; Gazette Part I pre-publication 2026-10-10).
- **Reasoning.** An s.5.01 order made as a regulation would be registered as an SOR and appear in E9's list; one registered as another statutory instrument would appear in the Gazette Part II issue indexes the lead read. Neither source shows one. ASSUMPTION: that those two registration routes cover a ministerial order under s.5.01 (the Statutory Instruments Act was not opened). What would settle it: ISED's written answer to question 4 of `docs/compliance/ISED-enquiry-draft.md`.
- **Still not checked:** (1) **ISED's own web listing of orders:** none found (E11, E12). This records "none found", not "none exists"; I cannot say ISED keeps such a page. (2) **The 2026-12-02 Gazette Part II issue:** not listed at my fetch; re-check later today or on the purchase day. (3) Gazette Part I (proposed instruments) was not searched systematically; an order need not be pre-published. (4) The page texts came through a summarising fetch tool (above).
- **Can V1b be recorded as complete for G2?** **Yes, with the residuals above named, and this is my recommendation to Matthew, who decides.** Basis: every source that would carry a ministerial order under s.5.01 and that could be opened (Justice Laws list, Gazette Part II indexes to 2026-11-18, ISED's Act overview) shows none, and the ten-week gap after 2026-09-21 is closed on the Gazette side. C1 asked for "ISED's orders list": no such list was found, so the strictest reading of C1 is met only as "searched, none found". It is **not** a full V1b for a purchase: C1 and C6 still require a re-run, with E9 and E10 re-opened and the 2026-12-02 issue checked, on the day any RF purchase (including the VNA, section 13) is approved. F01 stays cleared with conditions. The lead session needs to commit this entry and update architecture §12.1 and plan.md before G2 sign-off (those files are not mine).
- **Not legal advice.**

## 13. WP-014 part 2: scope (FU-08) and the interim ruling on VNA stimulus into antennas and coils (REV-003 R3-F05)

Added 2026-12-02. Earlier sections are not edited. Not legal advice.

### 13.1 Part 2 scope, as of 2026-12-02

1. TX limits table: band, region, maximum power, duty cycle, source section, plus the columns in section 9 (V5).
2. Check V4 (R&D exemption, developmental licence) and V6 (letter to ISED, `docs/compliance/ISED-enquiry-draft.md`, now five questions).
3. Leakage level in REQ-417: confirm or replace the interim [A] value from RSS-Gen after V5.
4. Shielded-box view for tag reads (letter question 3); tag reads on uncertified hardware stay on Hold (row 10) and are **not** covered by item 7.
5. View on the interlock as REQ-420's enforcement.
6. Licence-register rows (Monocypher 4.0.2; X-25 candidates).
7. **New: ruling on VNA and signal-generator stimulus into the NFC coil, the 125 kHz coil and the Sub-GHz antenna (sections 13.2 to 13.5).** Interim ruling delivered 2026-12-02; final basis waits for the ISED reply to question 5.
8. V1b at G2 (done, section 12) and on each purchase day.

### 13.2 The question and the answer

**Question.** The plan measures the NFC coil, the 125 kHz coil and the Sub-GHz antenna with a VNA: a low-level signal into the antenna, S11, and coupled measurements (rf-plan M1, M2, M4, M12; ADR-0015 "conducted S11"; FU-03). Is that over-the-air transmission from uncertified apparatus under REQ-417?

**Answer (interim).** **For gating, yes: treat it as emission, not as "no TX".** The VNA and the antenna together are the emitter, so M12's "no TX" and ADR-0015's "conducted" describe it wrongly. Reasons:

- RA s.2 (read 2026-12-01, section 1): "radiocommunication" covers emission "by means of electromagnetic waves of frequencies lower than 3 000 GHz propagated in space without artificial guide". The coax is an artificial guide; the antenna or coil is the part that launches waves into space. A VNA connected to an antenna is "radio apparatus" as defined (a device "capable of being used for radiocommunication").
- REQ-417 already defines "conducted only" by a leakage level (at most -70 dBm EIRP at 1 m in any 1 kHz bandwidth for Sub-GHz; no carrier detectable at 30 cm at 13.56 MHz and 125 kHz) [A]. A VNA driving a bare antenna in free air is not into a load, so it fails REQ-417's own test unless something proves the level.
- **Not adopted:** the view that a very low-power or near-field-only stimulus (125 kHz and 13.56 MHz coils) is not "propagated in space" or is de minimis. ASSUMPTION: no regulation text or ISED document I opened supports a de minimis level. NanoVNA-class output levels are also unverified (instrument specification not opened); measure them (VN-3).
- ASSUMPTION: the instrument itself (an uncertified hobby VNA) is not separately a certification problem when used only as lab test equipment; that is part of question 5(c) to ISED.

### 13.3 Interim ruling: when it can proceed now

Route "R1-enclosed" (an extension of route R1, section 8): the antenna or coil is stimulated only inside the shielded enclosure of REQ-417, with leakage recorded. Allowed now, **all** conditions, for Matthew's own boards only:

| # | Condition |
|---|---|
| VN-1 | The VNA, shielded enclosure and leakage receiver are bought only under REQ-404 (V1b re-run on the day, section 12) and with Matthew's approval. This ruling does not release any purchase |
| VN-2 | The coil, antenna or fixture under test is entirely inside the enclosure; the VNA is outside and connects through shielded coax and a bulkhead connector. No antenna outside the enclosure is ever connected to the VNA |
| VN-3 | VNA at the lowest output setting that gives a usable trace. Before first use, measure its actual output conducted (spectrum analyser or power meter through attenuators) and record it. Add a fixed pad at the VNA port if dynamic range allows, and calibrate with it in place |
| VN-4 | Leakage is measured and recorded against REQ-417's criterion with the VNA running the session's settings, before the first session and again after any change of lid, seam or feedthrough. **First test (bootstrap):** the stimulus is held low enough that even with no shielding the EIRP would be at or below -70 dBm at 1 m (conducted level at most -70 dBm minus the antenna's gain in dBi, with coil and small antenna gains taken from rf-engineer; ASSUMPTION about gain), verified conducted into a load first. rf-engineer states the measurement margin that level allows; if it cannot show the threshold, add attenuation, not power |
| VN-5 | The DUT chips are unpowered and their field-on and TX enables are held off, so the VNA is the only emitter in the box |
| VN-6 | Sweep only the span needed; no continuous-wave dwell, no fixed-frequency generator mode, no use of the generator to key a signal on a TX-table channel; sessions of at most 10 minutes [A, matching REQ-420's timeout] |
| VN-7 | Per-session record in `docs/test/`: date, instrument and firmware, output setting and measured level, span, duration, leakage result with noise floor, operator. test-engineer keeps it; compliance-engineer reviews at each gate |
| VN-8 | Coupled-coil measurements (FU-03, X-12, X-18) are allowed only if the fixture fits the enclosure. rf-engineer states the enclosure size needed before FU-03 starts |

### 13.4 What is not allowed now

- Any measurement with the antenna or coil outside the enclosure, including the assembled device in its housing at DVT: **Hold** until ISED answers question 5 or route R3 (developmental licence) or R5 (accredited lab) applies.
- Tag reads, field-on tests and any powered radio chip: unchanged (rows 6, 7, 10). A VNA signal is far below a reader field, but this ruling does not stretch to reads.
- Receive-only monitoring (SDR, spectrum analyser) is not affected by this ruling; row 14 applies.
- A bench LCR meter or DC resistance reading of a coil is ordinary instrument use. ASSUMPTION that it is not radiocommunication; it is added to question 5(d) so ISED can say.

### 13.5 What stays open for ISED, and what would settle it

| Open point | Settled by |
|---|---|
| Does a low-level instrument signal into one's own antenna or coil, in the open, count as operating radio apparatus or radiocommunication? Is there a level below which no authorisation is needed? | ISED written answer to **question 5(a), (c)** |
| Is an enclosed test with recorded leakage acceptable, and at what level? | Question 5(b) and question 3; REQ-417's -70 dBm figure is an [A] until RSS-Gen is opened (V5) |
| Does the test instrument itself need authorisation or certification? | Question 5(c); RSP-100 and RSS-Gen text (V4, V5) |
| Does the answer hold in law | A Canadian lawyer (section 10, item 8) |

Until the reply arrives this ruling stands as an interim compliance-engineer recommendation under REQ-417's own wording ("until WP-014 records a legal basis for that use"); Matthew accepts the risk or does not. If ISED says no or unclear on question 5(b), VN-1 to VN-8 stop and measurements move to an accredited lab (R5) or a developmental licence (R3).

### 13.6 Effects on other owners' files (flagged, not edited)

- **plan.md (program-manager):** record that FU-03 starts only after Matthew accepts this ruling and VN-1 is met (box, receiver and VNA approved, V1b re-run). Plan B's deferral of the VNA to EVT needs a decision: without a VNA before EVT freeze, FU-04 takes the worst case.
- **rf-engineer:** rename ADR-0015's acceptance and M1, M2, M4 and M12 to "antenna S11 on the VNA, inside the enclosure (WP-014 section 13)"; state the enclosure size and the VN-4 margin.
- **PR-002 (program-manager):** route R2 (a certified reader for over-the-air chip work, for example the module in rf-plan section 13) is still not priced. A certified reader cannot measure the board's own coil, so it does not replace this ruling.
