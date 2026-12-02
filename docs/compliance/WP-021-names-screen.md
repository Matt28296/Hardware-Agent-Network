# WP-021 part 1: screen of product-facing names and internal terms

- Work package: WP-021. Owner: compliance-engineer. Requested by: chief-architect. Inputs: `docs/requirements.md` v1.0 §5.1, REQ-412, 413, 421, O-4; REV-001 F12; method of `docs/compliance/codename-hardline.md` (WP-001).
- Date checked: 2026-12-02. Every finding carries this date. Trademark status changes; re-check before relying on it.
- Status: **preliminary screen. Not legal advice and not a clearance search.** I am not a lawyer. Section 6 says what a trademark agent or lawyer would add.

## 0. Answer

| Question | Answer |
|---|---|
| May the Capcom-derived internal terms (Navi, NetNavi, Battle Chip, PET, Jack in) appear in anything the user sees? | **No.** All five rate HIGH or MEDIUM below and REQ-412 and REQ-421 already bar them. Keep them in internal documents only. |
| Are the §5.1 proposals safe to use as UI wording? | **Mostly, as plain feature words.** "chip" with its kinds, "link chip" and "link up" showed no conflict that matters for a feature label. "companion" is fine as a generic UI word but must not become a brand, product or character name. "patch in" has no trademark problem found, but it collides with software patching; I suggest "link up". |
| Is any of them a product name? | **No.** None was screened or proposed as a brand. REQ-413 stands: product and model names come from the brand step (O-4) and need professional clearance. |
| How good is the evidence? | **Weak for Canada, partial for the US.** No official register could be queried (section 1). Canada is **unscreened** for every term, so every Canada rating is an inference from the US and from general trading signals. |

## 1. How this screen was done, and its limits

| Item | What happened |
|---|---|
| USPTO, CIPO search, EUIPO, WIPO Global Brand Database | **Unreachable.** `curl` to `tmsearch.uspto.gov`, `ised-isde.canada.ca/cipo/trademark-search/srch`, `euipo.europa.eu` and `branddb.wipo.int` returned no connection (HTTP code 000), as in WP-001. |
| Third-party mirrors | Justia, Markinton and TrademarkDir pages opened through the fetch tool, where the proxy allowed them. Secondary sources; they can lag the USPTO. `curl` to Justia search was refused (403) and several individual Justia pages failed (below). |
| CIPO by record number | **A CIPO record page can be opened if its application number is known** (three opened below), but CIPO's name search could not be run, and name-search results are not reachable. So no Canadian name search was done. |
| Search-hit titles | Some marks below are known only from a search-result title. They are marked **title only**: I did not open them, so I give no owner, class or status. |
| Pages refused or skipped (not retried) | `trademarks.justia.com/search?q=...` (proxy 403); Justia pages for MEGAMAN BATTLE NETWORK 76260326, NAVI 90532155 and NAVI 75467276 (fetch failed); Markinton pages for MEGA MAN BATTLE CHIP CHALLENGE 78308058 and MEGA MAN 76260326, the Wikipedia "Navi (disambiguation)" page, and the CIPO name-search URL (each waited on a permission that was not answered, so skipped). |
| Capcom coverage | Only two Justia pages of Capcom's US portfolio were read (owner 391635 page 6; owner 2455360 page 1). The portfolio runs to at least 12 pages. **"No NETNAVI mark seen" is not "no NETNAVI mark exists".** |
| Tool calls | About 50, over the 40 guideline, because the registers failed and records had to be opened one by one. |

## 2. Sources found (all opened 2026-12-02 unless marked title only)

### 2.1 Capcom and the game series

| # | Finding | Source |
|---|---|---|
| C1 | Mega Man Battle Network: Capcom's series, first release 2001-03-21 (Game Boy Advance); Legacy Collection 2023-04-14. The article describes "NetNavis (Network Navigators)", the "PET (PErsonal information Terminal)", "Battle Chips" and "jack in". It names Capcom as developer and publisher but does not state who owns the franchise. Note: our glossary spells it "PErsonal Terminal"; the source says "PErsonal information Terminal". | https://en.wikipedia.org/wiki/Mega_Man_Battle_Network |
| C2 | US application **MEGA MAN BATTLE CHIP CHALLENGE**, serial 78308058, filed 2003-10-01, owner Capcom. Status, class and disclaimer not obtained. The only Capcom mark seen that contains the words BATTLE CHIP. | https://trademarks.justia.com/owners/capcom-co-ltd-2455360 |
| C3 | US application **MEGAMAN BATTLE NETWORK**, serial 76260326, filed 2001-05-21, owner Capcom. Status and class not shown on the page that listed it. | https://trademarks.justia.com/owners/capcom-co-ltd-391635/page6 |
| C4 | No mark containing NAVI, NETNAVI, PET, EXE or ROCKMAN appeared on the two Capcom pages read. Coverage is partial (see section 1). | same two pages |
| C5 | Capcom does file in Canada: RESIDENT EVIL REVELATIONS is registered (TMA939176, classes 9 and 28); LEON SCOTT KENNEDY was abandoned 2025-01-03. These show Capcom uses CIPO; they say nothing about the terms screened here. | https://ised-isde.canada.ca/cipo/trademark-search/pdf/1704764?lang=eng ; https://ised-isde.canada.ca/cipo/trademark-search/pdf/2216228?lang=eng |
| C6 | **Title only:** a US mark BATTLECHIPZ (serial 85546592) appeared in search for "battle chip". Owner and field unknown. | https://trademark.justia.com/855/46/battlechipz-85546592.html (not opened) |

### 2.2 NAVI in the US (Class 9 first)

| # | Mark | Owner | Class and goods | Status | Source |
|---|---|---|---|---|---|
| N1 | NAVI, Reg. 5242302 (serial 86870308) | NAVIGATORSRVS, INC., Seattle | 9 and 42; full goods text not on the page | **Live**: registered 2017-07-11; §8 and §15 accepted 2024-01-05 | https://markinton.com/trademark/navi-86870308 |
| N2 | NAVI, Reg. 8227502 (serial 99052086) | Mindly Co, Las Vegas | 9: downloadable mental-wellness apps | **Registered** 2026-04-28 | https://trademarkdir.com/trademark/navi-99052086 |
| N3 | NAVI, serial 99798637 | Thalassic Corporation, St. Petersburg FL | 9: day and night vision systems; multifunction electronic devices for copying, printing, scanning, capturing video | **Pending**, filed 2026-04-30 | https://markinton.com/trademark/navi-99798637 |
| N4 | NAVI, serial 99482543 | Navi Medical Technologies Pty Ltd | 9 and 10: ECG catheter-placement devices and software | **Pending**, non-final action 2026-03-18 | https://markinton.com/trademark/navi-99482543 |
| N5 | NAVI NATUS VINCERE THE MULTIGAMING TEAM (design mark with words), serial 79287178, IR 1534955 | Natus Vincere Esport CY Ltd | 9 (downloadable game software, gaming accessories), 25, 35, 41 | **Pending, suspended** (status entry 2021-08-23) | https://trademarks.justia.com/792/87/navi-natus-vincere-the-multigaming-79287178.html |
| N6 | NAVI, serial 97014379 | N. Trehan | 9 | **Dead**: abandoned 2022-05-05 | https://markinton.com/trademark/navi-97014379 |
| N7 | NAVI, serial 78788083 | Xact Communications | 9: compact global navigation system with MP3, photo and satellite radio | **Dead**: abandoned 2006-12-12 | https://markinton.com/trademark/navi-78788083 |
| N8 | **Title only:** NAVI-PLANNER 87534464, NAVI LITE 77177381, NAVI GUIDE 85925071, NAVIHAWK 74514119, and further NAVI serials 99052091, 77842702, 75467276, 90532155 | not opened | not opened | not opened | search hits for "NAVI" class 9 |

### 2.3 Other facts

| # | Finding | Source |
|---|---|---|
| X1 | "Navi" is also AMD's GPU architecture name (the article lists "Navi 10" and "Navi 12"). It states no trademark on the name. | https://www.tomshardware.com/news/nvidia-amd-navi-3080-4080-5080-trademarks,39435.html |
| X2 | Canada: application 2504468, a **design mark with no word element**, owner Sesame AI, Inc. (San Francisco), filed 2026-09-30, awaiting examination. Class 9 covers AI chatbot, digital assistant and **companion** software, APIs, OS software and wearable devices (smartwatches, smart rings); class 42 covers SaaS and AI-as-a-service. It does not itself protect the word "companion", but it shows an AI firm claiming that product space in Canada. | https://ised-isde.canada.ca/cipo/trademark-search/pdf/2504468?lang=eng |
| X3 | **Title only:** US marks with COMPANION in class 9 or AI use: COMPANION 98345437, 98337925, 99381041; COMPANION AI 98924453; COMPANION TECH 99156664; COMPANION INTELLIGENCE 98859484; COMPANION FRAMEWORK 99206283. Not opened, so owners, goods and status are unknown. | search hits, e.g. https://trademarks.justia.com/983/45/companion-98345437.html |
| X4 | **Title only:** many PATCH marks (e.g. 97379416, 97458116, 88068923) and SHARD marks (e.g. SHARD STUDIOS 86829445, SHARDBOUND 97838187, shard 87846401). Not opened. | search hits, e.g. https://trademarks.justia.com/973/79/patch-97379416.html |
| X5 | **ASSUMPTION (not opened):** Nintendo's "Navi" fairy in The Legend of Zelda is a well-known character and name. I did not open a source or a Nintendo registration. |  |

## 3. Risk scale

Rated as the name of a **product or feature that the user sees**, for goods and services like ours (a handheld device with software, an AI companion, NFC tokens).

- **HIGH**: a registration, pending application or well-known use in the same field, or the term is the Capcom franchise's own vocabulary. Do not use.
- **MEDIUM**: a weaker or indirect conflict, or association with the franchise. Avoid unless there is a reason.
- **LOW**: an ordinary word, no conflict found, used descriptively. Acceptable for wording, not for a brand.

Canada ratings are **inferred** (no CIPO name search). They are never better than the US rating in this table.

## 4. Internal working terms (these must not reach the user)

| Term | What it is | Found | Canada | US | Recommendation |
|---|---|---|---|---|---|
| **Navi** | Our AI-partner character (from "NetNavi") | Five NAVI filings in class 9 in the US, two live or registered (N1, N2), two pending (N3, N4), one suspended design mark (N5); AMD Navi (X1); the Capcom term (C1); Zelda character (X5, assumption). | HIGH (inferred) | **HIGH** | Internal term only, as REQ-412 says. The character's own name (REQ-168) gets its own screen when Matthew picks it. Not as the name of the character, a feature or a file type. |
| **NetNavi** | Capcom's term for the character type | Series vocabulary since 2001 (C1). No registration seen, but Capcom coverage was partial (C4). | HIGH (inferred) | **HIGH** | Never use outside factual documentation. It points straight at Capcom's franchise. |
| **Battle Chip** | Our NFC token | Capcom's own term (C1); Capcom application with BATTLE CHIP in the mark (C2); BATTLECHIPZ title only (C6). | HIGH (inferred) | **HIGH** | Internal term only. Proposals in section 5 replace it. REQ-211 already bars Capcom chip names and art. |
| **PET** | The device as a whole | Capcom's term (C1). No registration found. A very common word (pet, and PET plastic and PET scan), so it would also be a weak and crowded mark. Not searched in the registers. | HIGH (inferred) | **HIGH** | Do not use. The product name comes from the brand step (REQ-413). Fix the glossary's expansion to match the source if the term stays in the docs. |
| **Jack in** | The Navi using a tool | Used in the series (C1). "Jack in" is also a common idiom. **Title only** hit: JACKED IN, serial 75719248 (not opened). No mark found for the phrase itself. | MEDIUM (inferred) | **MEDIUM** | Not as a UI term: franchise association and REQ-412. Candidate words below. |
| **Hardline** | Codename | Screened in WP-001: LOW as a codename, HIGH as a brand. Not repeated here. | see WP-001 | see WP-001 | Unchanged. |

## 5. Proposed product-facing names (§5.1)

None of these was found in the Capcom pages read (C4). "Not searched" means no register hit was looked for beyond the sources above.

| Proposal | Replaces | Found | Canada | US | Recommendation |
|---|---|---|---|---|---|
| **companion** (for example "Companion memory") | Navi, as a generic UI word | X2 (Canada, design mark only, AI companion software), X3 (title only, many COMPANION marks in the US). An ordinary English word. | LOW as a feature word; **HIGH** as a brand, character or product name | LOW as a feature word; **HIGH** as a brand | Use only as plain wording. Never as the Navi's name or a product name. Keep each use descriptive (a lower-case noun in a sentence), not a stylised label. |
| **partner**, **familiar** | alternatives for the above | Not searched. Ordinary words. **ASSUMPTION:** "Familiar" was also the name of a Linux distribution for handhelds; not opened. | LOW (assumed) | LOW (assumed) | Acceptable as wording. If "familiar" is picked, check it before it becomes a label. |
| **chip**, with **tool chip, profile chip, ability chip, key chip, link chip** | Battle chip | Not searched beyond C2, C6. "Chip" is generic for a small token or a semiconductor, and it avoids the franchise words "battle" and "Navi". The idea of a token that loads a preset is not a trademark matter. | LOW | LOW | **Recommended.** Usability note for ui-engineer, not a legal one: "chip" also means integrated circuit, so UI text should say "tool chip" or "chip slot", never bare "chip" next to hardware terms. |
| **cart** | alternative to chip | Not searched. Generic for cartridge in games. | LOW (assumed) | LOW (assumed) | Fine as an alternative. |
| **shard** | alternative to chip | X4 (title only): many SHARD marks. | LOW as a lower-case noun; MEDIUM as a label with a capital letter or a logo | same | Not preferred. It would invite trademark friction if it ever became a brand word. |
| **link chip** | Navi link chip | Not searched. Generic. | LOW | LOW | Recommended. Drop "Navi" from the name. |
| **bond chip** | alternative to link chip | Not searched. | LOW (assumed) | LOW (assumed) | Acceptable. |
| **patch in** | Jack in | X4 (title only): many PATCH marks. "Patch" is also the normal word for a software update (REQ-500 series), so a tool action named "patch in" would collide with update text. | LOW | LOW | **Not recommended on usability grounds.** Prefer **link up**. |
| **link up**, **dive** | alternatives to Jack in | Not searched. "Link up" is ordinary wording; "dive" is a common game word. | LOW (assumed) | LOW (assumed) | **Link up** suggested: it is ordinary, descriptive and matches "link chip". Matthew picks at the brand step. |
| **T1 Tools, T2 Partner, T3 Full** | Model names | Internal tier labels. Not screened as brands (REQ-413). | n/a | n/a | Not product names. They come from the brand step. |

The ratings say these are ordinary words with no conflict found. They do not say the words are free to register or to own: ordinary descriptive words are weak marks and cannot be protected as a brand.

## 6. What professional clearance would add

A trademark agent or lawyer would:

- Search CIPO, the USPTO and the EUIPO directly, with status, goods and owner for every hit, including common-law use that no register shows (this screen cannot see it).
- Cover phonetic and visual variants (NAVY, NAVVI, NAVEE; BATTLECHIP as one word), translations and French equivalents for Canada.
- Search by class and by related goods (9, 28, 38, 41, 42), not by word alone, and read the disclaimers.
- Judge confusion: whether a hit is close enough in sound, look and meaning, and for goods near ours. I have only listed hits.
- Judge the Capcom risk (copyright in the franchise's expressions, passing off, and the effect on commercial sale of a product that uses its vocabulary). I can only say the vocabulary is Capcom's.
- Advise on coexistence or consent agreements, on filing, and on a brand strategy for three tiers.

**Not needed now:** while this is a personal prototype with internal documents using the working terms, no clearance is required (REQ-413 keeps the clearance for before launch or sale).

## 7. Checks Matthew can run in a browser (about 20 minutes)

Search each of: NAVI, NETNAVI, NET NAVI, BATTLE CHIP, BATTLECHIP, PET (class 9 only), JACK IN, COMPANION (classes 9, 42), CHIP (class 9, with "link", "tool", "profile").

1. CIPO: https://ised-isde.canada.ca/cipo/trademark-search/srch (word search, then the status and class columns).
2. USPTO: https://tmsearch.uspto.gov/ (status "live", classes 9, 28, 41, 42).
3. EUIPO and WIPO: https://euipo.europa.eu/eSearch/ and https://branddb.wipo.int/ (also shows Madrid designations).
4. Record the date, the search term, the number of live hits in class 9 and the names of the owners, and attach the screenshots to this folder.
5. Open the Capcom entries C2 and C3 on the USPTO to read status, class and any disclaimer of "BATTLE CHIP".

## 8. Findings for other owners

| # | Finding | Owner |
|---|---|---|
| F-N1 | The concept renders carry the term in labels the viewer sees: "Battle chip", "Battle-chip slot" and "slide a battle chip into the slot" (`design/concepts/t1-concept/src/hardline/scene.js` lines 214, 360 and 406), and the T2 menu tile "Chips" (`textures.js` line 125). They are concept art, and REQ-412 allows factual references in documentation, but the repo is a public portfolio. Relabel to "chip" in the next render pass, before any publication. | industrial-designer (concept owner is the lead session) |
| F-N2 | `requirements.md` §5 glossary expands PET as "PErsonal Terminal"; the source reads "PErsonal information Terminal". Cosmetic. | chief-architect |
| F-N3 | Section 5 usability notes ("chip" meaning IC, "patch in" meaning update) go to ui-engineer when UI strings start (REQ-421). | ui-engineer |

## 9. Not covered

French-language terms; any name for the Navi itself (REQ-168) or for the product (O-4); design marks, logos and colour (REQ-357); EU and UK for the names; domain and handle availability; trade dress.
