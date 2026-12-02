# ISED enquiry: draft letter (WP-014 V6, open decision O-5)

- Owner: compliance-engineer. Drafted 2026-12-02. For Matthew to review, edit and send in his own name.
- Status: **draft, not sent. Not legal advice.** I am not a lawyer. An ISED reply is an administrative answer, not a legal opinion (**ASSUMPTION**: how binding an email reply is was not checked). The lawyer points in `WP-014-legal-status-canada.md` section 10 stand either way.
- Why now: the answer decides whether uncertified NFC, 125 kHz and Sub-GHz boards may be used over the air (REQ-417, F02 routes R3 and R4 in the WP-014 memo, section 8), and, from question 5 (added 2026-12-02, REV-003 R3-F05), whether antennas and coils can be measured with a network analyser outside a shielded enclosure. It is time-critical for EVT (REV-002 F47; risk R-13): until it arrives, every tag read, emulation or transmission test on those boards waits.
- Source for the exemption wording used below: ISED Certification and Engineering Bureau common questions and answers, https://ised-isde.canada.ca/site/certification-engineering-bureau/en/common-questions-and-answers, opened 2026-12-02. Q6 and Q13: equipment used "solely for the purpose of research and development, experimentation, demonstration or assessment of marketability" is exempt from certification and labelling "but may be subject to a developmental licence". Q57: such apparatus "shall not be leased, sold, or offered for sale in Canada". Q4: ICES-Gen section 3.8 sets special labelling for such equipment. The page links a "Developmental License Playbook" (not opened).

## The letter

Copy from the line below to the end of the signature block. Fill every `[ ... ]` first.

---

**To:** Innovation, Science and Economic Development Canada (ISED): Certification and Engineering Bureau, and Spectrum Management (licensing)
**From:** Matthew Thompson, [city, province], [email], [phone]
**Date:** [date sent]
**Subject:** Questions on R&D exemption, developmental licence and testing for a personal radio prototype

Hello,

I am an individual building a personal handheld electronic device in Canada as a hobby and engineering project. It is a battery-powered pocket tool with a small screen, a processor, and several short-range radio functions: a 13.56 MHz NFC reader, a 125 kHz RFID reader, and Sub-GHz transceivers for 315, 433 and 915 MHz. I am building it from development kits and then my own circuit boards, which means the NFC, 125 kHz and Sub-GHz parts will not be certified. I will use it only on equipment I own or am authorised to test. I have not sold, lent or given away any unit and will not: it stays with me. It will not include jamming, relay or rolling-code attack functions, and I do not plan to operate it in a way that causes interference. Over the next year I may build several versions of the boards, all kept by me. Until I have your answers, I am not operating any uncertified radio over the air; I am testing only with the radio output wired into a load, or using only certified modules within their grant. I have not connected any signal source or test instrument to an antenna or coil of the device.

I would be grateful for written answers to these questions.

1. **Research-and-development exemption.** Your certification questions and answers (Q6, Q13, Q57) say radio apparatus used solely for research and development, experimentation, demonstration or assessment of marketability is exempt from certification and labelling. Does that exemption cover a personal prototype of this kind, owned and used only by me, with no sale, lease or gift? Are there conditions I must meet (for example labelling under ICES-Gen section 3.8, a record to keep, or a limit on the number of units or board revisions)? Does the exemption cover importing the radio chips, modules and development kits I need to build it?

2. **Developmental licence.** For over-the-air tests of the uncertified front-ends listed above (13.56 MHz NFC, 125 kHz, and 315, 433 and 915 MHz Sub-GHz), do I need a developmental licence, or is a licence-exempt basis available if the measured emissions stay within the applicable licence-exempt standard? If a developmental licence is needed, how do I apply (form, office, fee, how long it takes, and whether an individual with no company may hold one)? Is there a power or duty-cycle limit I should plan for?

3. **Reading my own tags inside a shielded enclosure.** My NFC and 125 kHz readers create a magnetic field to read and write tags that I own. I plan to test them with the device and the tag inside a shielded metal enclosure, and to measure what leaks out. My proposed targets, which I have not yet verified by measurement, are no detectable carrier at 30 cm from the enclosure at 13.56 MHz and at 125 kHz. Does reading my own tags this way count as operation of radio apparatus or radiocommunication that needs authorisation or an exemption? If it does, would a measured leakage level (and what level) make it acceptable, or should I treat the developmental licence route as the only basis?

4. **Orders under Radiocommunication Act section 5.01.** Has the Minister made any order under section 5.01 that applies to a device of this kind (or to its components), including any list of devices incorporated by reference under section 5.02? If an order exists, does it reach a one-off personal prototype, and how would I ask for an exemption? If none exists, could you confirm that in writing?

5. **Low-level test-instrument signals into my own antennas and coils.** To tune the antennas and coils on my own boards, I plan to use a small vector network analyser: a bench instrument that sends a very low-power test signal, about [measured level, dBm] at its lowest setting, into an antenna or coil and measures what is reflected or coupled. I would use it at about 100 kHz to 1 GHz (including 125 kHz, 13.56 MHz and the 315, 433 and 915 MHz bands), with the circuit chips unpowered. (a) Does connecting such an instrument to my own antenna or coil in the open count as operating radio apparatus, or as radiocommunication, that needs authorisation or an exemption? (b) If it does, is it acceptable when the antenna or coil and the board are inside a shielded metal enclosure and I measure and record what leaks out? What leakage level would you accept? (c) Is there a power level below which no authorisation is needed, and does the test instrument itself need to be certified or exempt? (d) Do ordinary bench instruments that put a small test signal across a coil, such as an LCR meter, raise the same question? Until you answer, I will make these measurements only inside the shielded enclosure, or not at all.

I understand your reply will be general guidance and not legal advice. Please reply by email. If another office should answer any of these questions, please tell me which and I will send it there.

Thank you,

Matthew Thompson
[city, province] [email] [phone]

---

## Notes for Matthew (not part of the letter)

### How to send it

1. **Edit first.** Check each statement is true for you today; the letter leaves out Wi-Fi and Bluetooth on purpose (F48: the T1 microcontroller's built-in Bluetooth radio would be an uncertified transmitter, so say nothing about it until that is settled); delete anything you are not sure of. Two statements in the letter must be true on the day you send it: that no signal source or instrument has been connected to an antenna or coil, and that the VNA level in question 5 is one you have measured (write "not yet measured" if you have not). Do not add claims about certification you have not checked. Send it in your own name from your own email. Do not use the project codename or any third-party product name.
2. **Where.** Address found on a page I opened on 2026-12-02 (the Certification and Engineering Bureau Q&A page above):
   - Certification and Engineering Bureau: `certificationbureau-bureauhomologation@ised-isde.gc.ca` (listed at Q14; Q56 shows a mistyped copy of it, so use the Q14 form). The page also gives a General Inquiries Form: https://ised-isde.canada.ca/site/certification-engineering-bureau/en/general-inquiry
   - Spectrum Management (licensing): the same page lists `spectrumoperations-operationsduspectre@ised-isde.gc.ca` as the contact for licences (Q13). I did not open a spectrum-side page that confirms it is the right office for a developmental licence from an individual or for question 4.
   - **Not confirmed:** ISED's current spectrum contact page and postal address. The two contact pages I tried (spectrum "contact us" and CEB "contact us") would not open on 2026-12-02, and the spectrum home page I did open lists no email address. Postal address: **[placeholder: look up on the ISED contact page before posting a paper letter]**. Phone: **[placeholder, not found]**. Check each address on ISED's site on the day you send, because addresses change.
   - Suggested approach: send one email to the CEB address, copy the spectrum operations address, and say in the first line that the letter has two parts for two teams. If you prefer one office, send questions 1 and 3 to the CEB, and 2 and 4 to spectrum operations, in two emails.
3. **Keep records.** Save a dated copy of what you send (PDF or text) and the full reply with its headers in `docs/compliance/` (name it `ISED-reply-YYYY-MM-DD.md`), and tell the compliance-engineer. Any developmental licence number goes there too (WP-014 section 8, route R3).
4. **Waiting.** I found no published reply time (**ASSUMPTION**: replies may take weeks). If there is no reply in about three weeks, send a short follow-up quoting your original date. Do not treat silence as permission: until you have a written basis, no over-the-air use of uncertified radios (REQ-417).
5. **What the answers change.** Q1 and Q2 decide routes R3 and R4 in the WP-014 memo. Q5 answers the VNA ruling in WP-014 section 13: until it arrives, antenna and coil measurements are enclosed-only (conditions VN-1 to VN-8), and any open-air measurement waits. Q3 answers rf-plan DECISIONS 1 (`docs/hardware/rf-plan.md` section 6.3) and whether shielded-box reads can start on EVT. Q4 gives a written answer on check V1 and complements the dated V1b log. A "no" or "unclear" on Q3 sends EVT tag tests to route R2 (certified reader modules).
6. **Still a lawyer question.** This letter does not replace a Canadian lawyer's opinion before publishing RF firmware, giving a unit to anyone, or selling (WP-014 section 10; REQ-422).
7. **Privacy.** The letter carries your name and contact details by design. Nothing else about you or other projects belongs in it.
