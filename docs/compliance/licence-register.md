# Licence register (REQ-411)

- Work package: WP-021 part 2. Owner: compliance-engineer. Started 2026-12-02. Phase 2.
- Rule (REQ-411): every third-party item (code, models, fonts, footprints, CAD, art) is listed with its licence and obligations. Each owner adds a row when they bring in an item; compliance-engineer checks the rows at each gate.
- Status: **not legal advice.** I am not a lawyer. Section 5 (GPL-3.0) is a reading of the licence text for a decision (O-6), not an opinion on how a court would read it.
- Evidence rule: a licence is "verified" only if I opened the licence text during this task. Everything else is marked ASSUMPTION.

## 1. State of the repo on 2026-12-02

| Check | Result |
|---|---|
| Repo licence chosen (REQ-414) | **No.** Interview: "Decide later" (`docs/requirements-interview.md` line 23). Until a licence file exists, the original files are all-rights-reserved by default (**ASSUMPTION**: general copyright rule, not checked against a source). Decide before Release or before any third-party-derived code is published, whichever comes first (REQ-414). |
| Third-party code or assets copied into the repo | **One item, added later on 2026-12-02: Monocypher 4.0.2 (L-11), vendored in `firmware/mcu/third_party/monocypher/`.** Nothing else found in the original survey below: the repo then held docs, a BOM (CSV and Markdown), agent definitions, seven JPG renders and a small build tool in `design/concepts/t1-concept/src`. No font, image, footprint, symbol, model or library file is vendored. `node_modules/` and `out/` are git-ignored there. |
| Hardware, firmware, linux, software folders | Not created yet. No KiCad libraries, no MCU code. |
| Method | Listed `design/`, `docs/`, `bom/`, `.claude/`; read `package.json`, `render.html`, `shoot.py`, `model.js`, `scene.js`, `textures.js`; opened each licence text below (2026-12-02). |

## 2. Register: items in the repo or its build today

| ID | Item | Version | Where used | Licence (SPDX) | Copyright holder | Source opened (2026-12-02) | Obligations | In the repo? |
|---|---|---|---|---|---|---|---|---|
| L-01 | three.js (`three`), including `three/addons/environments/RoomEnvironment.js` | 0.170.0 (pinned in `package.json`) | `scene.js`, `model.js`, `textures.js` imports; render only | MIT | three.js authors | https://raw.githubusercontent.com/mrdoob/three.js/r170/LICENSE ("Copyright © 2010-2024 three.js authors") | Keep the copyright and permission notice in every copy or substantial portion that is distributed. Nothing for use. | **No.** Installed by `npm install`; not vendored. |
| L-02 | three-bvh-csg | 0.0.17 | `model.js` (CSG boolean operations) | MIT | Garrett Johnson (2022) | https://raw.githubusercontent.com/gkjohnson/three-bvh-csg/v0.0.17/LICENSE | Same as L-01. | **No.** |
| L-03 | three-mesh-bvh | 0.8.3 | pulled in by three-bvh-csg and named in `render.html`'s import map | MIT | Garrett Johnson (2018) | https://raw.githubusercontent.com/gkjohnson/three-mesh-bvh/v0.8.3/LICENSE | Same as L-01. | **No.** |
| L-04 | Playwright for Python | unpinned | `shoot.py` (drives headless Chrome for the renders) | Apache-2.0 | Microsoft | https://raw.githubusercontent.com/microsoft/playwright-python/main/LICENSE (current main; a pinned release was not checked) | Developer tool, not distributed. If ever bundled: licence text, change notices, NOTICE file if any. | **No.** |
| L-05 | Google Chrome (`/usr/bin/google-chrome`) and Node.js, Python 3, npm | not recorded | run the renders | not opened | not opened | not opened | **ASSUMPTION:** developer tools used on Matthew's machine, never distributed with the project. Chrome is proprietary freeware under Google's terms, which I did not read. Nothing to do while they are only used. | **No.** |
| L-06 | Inter (font family), named first in `FONT = 'Inter, "DejaVu Sans", sans-serif'` | whichever was installed on the render machine (not recorded) | glyphs drawn into the render textures and labels | OFL-1.1 | The Inter Project Authors, 2016 | https://raw.githubusercontent.com/rsms/inter/master/LICENSE.txt (header and text read; no Reserved Font Name is declared in the header) | Using the font to make images, as here, adds no obligation. If the font file is ever shipped (for example in the product UI): keep the copyright and licence with it, do not sell the font by itself, do not use a reserved name for a modified version. | **No font file.** Only rendered glyphs in JPGs. |
| L-07 | DejaVu Sans (fallback in the same font stack) | not recorded | same | Bitstream Vera licence plus public-domain DejaVu changes; some glyphs from Arev (Tavmjong Bah) under the same terms | Bitstream, Inc. (2003); Tavmjong Bah | https://raw.githubusercontent.com/dejavu-fonts/dejavu-fonts/master/LICENSE | Same shape as L-06: nothing for images. If the font is shipped: keep the copyright, trademark and permission notice in all copies; do not sell it alone; a modified font must not use "Bitstream" or "Vera" in its name. | **No font file.** |
| L-08 | Original code: `hardline/model.js`, `scene.js`, `textures.js`, `render.html`, `shoot.py`, `package.json` | n/a | concept renders | **None declared** | Written by the lead session for Matthew. `textures.js` line 1 says "All artwork is original." | files read | No third-party text was found in them. Copyright ownership of AI-assisted code is a legal question; **ASSUMPTION** Matthew is the owner for project purposes; confirm with a lawyer before selling (see section 3). | Yes |
| L-09 | Concept renders (`design/concepts/t1-concept/renders/*.jpg`, seven files) | n/a | portfolio and design discussion | None declared | As L-08 | README states the model is original; I did not inspect pixels | The renders embed the glyphs of L-06 or L-07 (no obligation) and carry the "Battle chip" wording flagged in `WP-021-names-screen.md` F-N1. No Capcom or Flipper art is drawn: `textures.js` line 52 says the Navi sprite is "an original geometric sprite" and `design/concepts/t1-concept/README.md` says no Capcom PET or Flipper shapes, logos or trade dress. I did not compare the renders to those products. | Yes |
| L-10 | Documentation text, BOM data, agent definitions (`docs/`, `bom/`, `.claude/`) | n/a | project | None declared | Project authors | read | Quoted facts from datasheets, distributor pages and licences are cited by URL. Prices and part numbers are facts, not copied pages. **ASSUMPTION:** nothing in `docs/` reproduces a datasheet page or a vendor image at length; no reproduction found in the files I read. If a datasheet PDF or image is ever committed, add a row. | Yes |
| L-11 | Monocypher (C cryptography library): `monocypher.c`, `monocypher.h`, `monocypher-ed25519.c`, `monocypher-ed25519.h`, `LICENCE.md` | 4.0.2 (git tag, per `docs/firmware/third-party.md`) | `firmware/mcu/third_party/monocypher/`; Ed25519, BLAKE2b, X25519 and XChaCha20-Poly1305 for the chip format library and its tests. Use on the target is a proposal; security-engineer has not audited it (WP-011) | **BSD-2-Clause OR CC0-1.0** (dual; `SPDX-License-Identifier: BSD-2-Clause OR CC0-1.0` in `monocypher.c` line 10). **Project elects BSD-2-Clause** and keeps the notice | Loup Vaillant (2017-2023), Michael Savage (2017-2019), Fabio Scotoni (2017-2023), per `LICENCE.md` | `firmware/mcu/third_party/monocypher/LICENCE.md` (BSD text, CC0 text and "Special notes" read, 2026-12-02); `monocypher.c` header read; SHA-256 of the five files recomputed 2026-12-02 and equal to the values in `docs/firmware/third-party.md` section 1 | Source form: keep the copyright notice, conditions and disclaimer. Binary form (firmware image given to anyone): reproduce them "in the documentation and/or other materials provided with the distribution" (BSD clause 2), which the on-device licence screen (WP-021) can do. Keep the files unmodified; a patch goes in a separate file with a note in `third-party.md` (its process rule 2). Nothing for private use. The CC0 alternative would need no notice, but the project has chosen to keep it. The `tests/externals/` files named in the "Special notes" are not vendored. | **Yes**, unmodified |

L-11 notes (2026-12-02):
- Compatibility: **ASSUMPTION** that BSD-2-Clause code can sit inside a GPL-3.0 work (FSF list not opened). It matters only if O-6 goes to GPL reuse (section 5.3); BSD-2-Clause is also fine inside a permissively licensed firmware.
- BSD-2-Clause has no express patent grant; the CC0 text opened says no patent rights of the affirmer are waived. Patents on the algorithms were not studied.
- The firmware-engineer log (`docs/firmware/third-party.md`) is the working list; this row is the compliance record. Section 1 of that file also lists dev-only `cryptography` (Python, licence unverified) and candidate RTOS, HAL and radio-driver code (section 2 there). None of those is in the tree, so none has a row yet. The ST25R3916 RFAL and CC1101 driver terms are unread and need a check before Phase 4.

Transitive npm dependencies were not enumerated: `node_modules/` does not exist here. **ASSUMPTION:** the three packages above bring no further runtime dependencies. After `npm install`, run `npm ls --all` and a licence listing, and add any extra rows.

## 3. Open points on the repo's own licence (REQ-414)

| Point | What to know | Who |
|---|---|---|
| Choice | Not made. The brief suggests MIT or Apache-2.0 for software and CERN-OHL for hardware (`docs/PROJECT_BRIEF.md` line 60; CERN-OHL text not opened). | Matthew, at or before Release |
| Dependence on O-6 | If any GPL-3.0 Flipper code is reused in the MCU firmware, `firmware/mcu/` must be GPL-3.0 as a whole (section 5.3). Pick the repo licence after O-6. | chief-architect, firmware-engineer |
| MIT and similar code inside a GPL-3.0 work | **ASSUMPTION:** permissive MIT code can be combined into a GPL-3.0 work. The FSF compatibility list was not opened. | compliance-engineer to verify |
| Public portfolio | Matthew's GitHub is a public portfolio. With no licence, public visitors may view but have no stated right to reuse (**ASSUMPTION**, GitHub terms not opened). A permissive licence on the concept tooling would be harmless if wanted. | Matthew |
| AI-assisted authorship | Whether code and images written by an AI agent attract copyright, and who owns it, is unsettled in several jurisdictions (**ASSUMPTION**; no source opened). A lawyer should answer before the project sells anything or relies on ownership. | Matthew with a lawyer |

## 4. Items expected soon (not in the repo, not verified)

Each row needs its own check when the item arrives. These are prompts, not findings.

| Expected item | Added by | What to check |
|---|---|---|
| KiCad symbol, footprint and 3D libraries | pcb-layout-engineer, electrical-lead | Library licence and its exception for use in designs (not opened). Footprints from vendors (SnapEDA, Ultra Librarian, LCSC) carry their own terms, often not open-source. Record each source. |
| Manufacturer reference designs and evaluation board schematics | electrical-lead, rf-engineer | Reuse terms differ by vendor. Many allow use for products built with their chips. Read before copying. |
| Linux kernel, bootloader, vendor board-support package for the compute module | embedded-linux-engineer | Kernel is GPL-2.0 (**ASSUMPTION**, not opened). Vendor BSPs often add proprietary blobs (Wi-Fi, GPU, NPU firmware). List each with its redistribution terms. |
| Radio module firmware (Wi-Fi, Bluetooth, NFC front-end, Sub-GHz) | rf-engineer, firmware-engineer | Pre-certified modules ship vendor firmware under vendor terms. Modifying it may void the module's certification (REQ-419). |
| On-device AI models and weights, tokenisers, voice and wake-word data | edge-ai-engineer | Each model has its own licence, some with use restrictions or attribution. Record licence, version, and whether the weights may be redistributed in an open-source repo. |
| Fonts and icon sets for the real UI | ui-engineer | Use fonts under OFL or similar; no Flipper or Capcom icon art (REQ-412). |
| Mechanical CAD, screws, inserts, enclosure models from vendors | mechanical-engineer | Vendor STEP files usually permit design use; check redistribution before publishing them in the repo. |
| Datasheets, application notes and vendor images | datasheet-researcher | Do not commit vendor PDFs or images without checking terms. Cite by URL. |

## 5. GPL-3.0 if Flipper Zero firmware were reused (O-6)

### 5.1 What I read

- `https://raw.githubusercontent.com/flipperdevices/flipperzero-firmware/dev/LICENSE`, fetched 2026-12-02: **GNU General Public License, version 3, 29 June 2007**. I read §0, §1, §2, §5, §6, §7 (list of permitted extra terms), §10 and §11 in that text.
- `https://raw.githubusercontent.com/flipperdevices/flipperzero-firmware/dev/ReadMe.md` line 36: contributions must be "compatible with our Project License".
- `https://raw.githubusercontent.com/flipperdevices/flipperzero-firmware/dev/.gitmodules`: the tree pulls in other projects as submodules (mlib, nanopb, FreeRTOS-Kernel, mbedtls, microtar, libusb_stm32, heatshrink, ST's cmsis and HAL drivers, flipperdevices/stm32wb_copro, doxygen-awesome-css and others). Their licences are **not** GPL-3.0 by default and I opened none of them.
- The GitHub API for the repo was refused (the session has no access to it), so I did not read the repo's file tree, headers, or any licence beyond the top-level file. **ASSUMPTION:** every file under the top-level GPL-3.0 text follows it unless it carries its own header. firmware-engineer's WP-020 note (`docs/firmware/o6-flipper-reuse-options.md`) did not exist when I finished; if it appears, check that its file inventory matches this section.

GPL-3.0 text, quoted or closely paraphrased, with the section for each claim:

| Point | Text |
|---|---|
| Running and private modification | §2: "You may make, run and propagate covered works that you do not convey, without conditions so long as your license otherwise remains in force." |
| What triggers duties | §0: to "convey" is "any kind of propagation that enables other parties to make or receive copies"; "Mere interaction with a user through a computer network, with no transfer of a copy, is not conveying." |
| Modified copies | §5(a) to (d): prominent notice of modification and date; licence "the entire work, as a whole, under this License to anyone who comes into possession of a copy". |
| Object code in a product | §6: convey it "accompanied by the Corresponding Source" (physical medium), or a written offer valid at least three years and as long as spare parts or support are offered, or an equivalent network offer. |
| Locked devices | §6: for a "User Product" (a "consumer product"), when the "right of possession and use" is transferred "in perpetuity or for a fixed term (regardless of how the transaction is characterized)", the source must come "accompanied by the Installation Information": "any methods, procedures, authorization keys, or other information required to install and execute modified versions". Exception: not required "if neither you nor any third party retains the ability to install modified object code on the User Product". |
| Recipients | §10: each recipient "automatically receives a license"; "You may not impose any further restrictions on the exercise of the rights granted". |
| Patents | §11: each contributor grants a patent licence; §10 bars suing recipients over patents on the Program. |
| Trademarks | §7: additional terms may include "declining to grant rights under trademark law for use of some trade names, trademarks, or service marks". |

### 5.2 Personal device that is never given to anyone

- Reuse and private modification are allowed with **no conditions** (§2). The source can stay private. Nothing needs to be published, and no key rules apply.
- Duties begin at the first copy that leaves Matthew's control. That is the moment to re-check.
- This is the position under AS-01 (Matthew is the only user). It holds only while no copy of the firmware, source or binary goes to another person.
- A contractor who works only for Matthew, on his behalf, is covered by the §2 clause on "exclusively on your behalf": check the full clause first.

### 5.3 Publishing the source (open-source Release, REQ-511)

Putting the firmware source on GitHub lets others make copies, so it is **conveying**.

- All of the derived MCU firmware must be offered under GPL-3.0 "as a whole" (§5(c)): not just the Flipper files, but the whole work based on them. `firmware/mcu/` would be GPL-3.0. The repo licence decision for that directory is then made (REQ-414).
- Keep every upstream copyright and licence notice; add a prominent notice of each modification and its date (§5(a)).
- Files from the submodules and any third-party code keep their own licences. Each must be listed in this register and be compatible with GPL-3.0 (**ASSUMPTION** on compatibility; check each).
- A GPL-3.0 licence **does not grant** Flipper's names or marks. Flipper Devices Inc. has US applications FLIPPER, FLIPPER ZERO and an image mark, all filed 2020-08-18 (https://trademarks.justia.com/owners/flipper-devices-inc-4497304, 2026-12-02; status not shown). Flipper strings, icons, the dolphin and animations in the upstream assets must be removed or replaced (REQ-412). **ASSUMPTION:** those assets are not all under the same licence as the code; the repo's asset folders were not opened.
- Separation: the Linux domain on T2 and T3 is another processor and another program talking over a defined protocol. §5 says that combining a covered work "with other separate and independent works" in an aggregate does not make the other parts GPL. Whether the Navi software on Linux counts as separate from the MCU firmware is a legal judgement; the architecture keeps them apart (REQ-419). **ASSUMPTION:** a documented, narrow protocol between them supports separation. Ask a lawyer before relying on it.
- Radio code is gated anyway: RF firmware, schematics and layout are not published until REQ-422 and a Canadian lawyer's review (WP-014 C5, REQ-511).

### 5.4 Giving, lending or selling a unit

If the unit contains GPL-3.0 firmware and goes to another person:

1. **Corresponding Source** must go with it or be offered for at least three years (§6): the full source for the firmware as shipped, including build scripts needed to produce the binary (§1).
2. **Installation Information** is required for a consumer product when possession transfers, **including a loan for a fixed term** (§6): the owner must be able to install their own modified firmware and keep the device working. Our REQ-455 says Matthew holds the signing keys. Since F22, REQ-455 also says each owner can enrol their own signing key. That is the right direction, but it must be real: the recipient must be able to run modified firmware without Matthew's help, and the device must keep functioning (§6: continued functioning must "in no case" be prevented "solely because modification has been made").
3. **No further restrictions** (§10): no licence fee on the firmware, no ban on modification or resale, no end-user terms that cut these rights.
4. **A tension to take to a lawyer, not resolved here:** the region lock and power limits are enforced in firmware (CLAUDE.md, REQ-400, 419). If a recipient can install modified firmware, they can remove the lock. Regulators may look at what a seller does to keep a certified radio within its limits, and GPL-3.0 requires the owner be able to modify. **ASSUMPTION:** ISED and FCC rules on software-controlled radios and on modifying certified devices are relevant. I have not opened them for this task. The WP-014 route (certified modules within their grant, REQ-419) reduces the problem because the radio's own firmware and limits sit in the module.
5. **Selling anything** also needs ISED certification and legal advice (WP-014 section 10, REQ-422); GPL compliance is one of several gates, not the main one.
6. Any text the user sees must include the GPL notices the licence requires where there is an interactive interface (§0 "Appropriate Legal Notices", §5(d)): a menu item that shows the copyright, the no-warranty statement and where to read the licence.

### 5.5 Reuse effects on Hardline's requirements

| Area | Effect |
|---|---|
| REQ-411, 414 | The firmware licence follows from the reuse decision. |
| REQ-455, 456, 465 | Key handling must allow an owner to enrol their own key (done in v1.0) and a documented install path before any transfer. |
| REQ-504 (third-party apps on the API) | A third-party app that links into the covered firmware could become a "work based on" it. Keep the app boundary a documented API or process boundary. **ASSUMPTION** that this is enough; ask a lawyer before offering a plugin API. |
| REQ-402, 084, 420 (barred features) | **ASSUMPTION:** the upstream tree includes receive and emulation code for rolling-code protocols and similar. Reuse would mean finding and removing all of it, not just not shipping the app. firmware-engineer to check and report. |
| REQ-412 | Strip Flipper names, icons, animations and strings from anything reused. |
| Patents | §11 gives a patent licence from contributors to the code; it does not cover third-party patents on the radio protocols or on NFC. Not studied. |

### 5.6 Compliance view of O-6 (not a recommendation on engineering)

| Option | For a personal device | If published | If given or sold |
|---|---|---|---|
| (a) Reuse Flipper firmware | No duties (§2) | MCU firmware becomes GPL-3.0 as a whole; trademarks and assets stripped; every submodule licence listed | Source and installation information with each unit; owners can load their own firmware; the region-lock problem in 5.4(4) must be solved with a lawyer first |
| (b) Original firmware written from datasheets and compatibly licensed reference code | No duties | Free to choose the licence (REQ-414), subject to each reference-code licence | No installation-information duty from this code; each part's own licence still applies; certification rules still apply |

**What changes the picture:** the answer to O-6 is cheap to keep open while Matthew is the only user. It gets expensive the day a unit leaves his hands. Option (b) keeps the later selling path simpler on licensing grounds; it costs engineering time that firmware-engineer must estimate. Matthew and the architect decide.

## 6. Review checklist (each gate)

- Every new dependency, font, library, footprint, model or asset has a row, with the licence text opened and linked.
- No row has an incompatible or unknown licence in a directory that will be published.
- No Capcom or Flipper name, logo, character, art or string in the product (REQ-412); report hits to the owner.
- `package.json` or other lock files match the versions in the table.
- Date and re-check this register: licences change between releases.
