# Month 5 — October 2026: WhatsApp Is the Clinic

**Theme:** Production WhatsApp Business launch. The frame is bigger than a feature ship — WhatsApp is where Indian healthcare actually happens, and we made the AI live there.
**Anchor posts:** Post 3 (Mon Oct 5) — teaser. Post 8 (Mon Oct 12) — launch-day single image. Post 18 (Mon Oct 26) — data-drop single image.
**Volume:** 22 posts on Shailesh's account (launch peak — highest of the year), 10 brand-page re-amplifications.
**Cadence:** Mon long-form/anchor • Tue Decoded (single image) • Wed Build Log • Thu Ask PrakritGPT / Family CTO • Fri Founder Note / Midnight Report / Stethoscope. Launch week (Oct 12–16) runs the full 5-day cadence. **All graphics are single 1080×1080 images — no carousels, no video.**

---

## Schedule

| # | Date | Day | Series | Format | Title |
|---|---|---|---|---|---|
| 1 | Oct 1 | Thu | Ask PrakritGPT #1 | Single image | 10 questions from the last sandbox week |
| 2 | Oct 2 | Fri | Other Side of the Stethoscope | Single image | The GP on why families miss follow-ups |
| 3 | Oct 5 | Mon | Founder POV (ANCHOR 1 — Teaser) | Single image | We're moving to a verified WhatsApp Business number |
| 4 | Oct 6 | Tue | Decoded | Single image | Ferritin |
| 5 | Oct 7 | Wed | Build Log | Single image | What "production WhatsApp" actually means |
| 6 | Oct 8 | Thu | Family CTO | Single image | The WhatsApp thread is the medical record |
| 7 | Oct 9 | Fri | Founder Note | Single image | The conversation that changed how I think about this product |
| 8 | Oct 12 | Mon | Founder Note (ANCHOR 2 — Launch day) | Single image | Walking through PrakritGPT on the production number |
| 9 | Oct 13 | Tue | Decoded | Single image | PSA (Prostate-Specific Antigen) |
| 10 | Oct 14 | Wed | Build Log | Single image | The cutover — Twilio sandbox to Meta-verified WABA |
| 11 | Oct 15 | Thu | Ask PrakritGPT #2 | Single image | 48 hours on the production number |
| 12 | Oct 16 | Fri | Midnight Reports | Single image | 2:14am in Hyderabad |
| 13 | Oct 19 | Mon | Founder POV | Single image | The clinic was never a building |
| 14 | Oct 20 | Tue | Decoded | Single image | Folate |
| 15 | Oct 21 | Wed | Build Log | Single image | OTP-verified linking is live |
| 16 | Oct 22 | Thu | Ask PrakritGPT #3 | Single image | What the production data is telling us |
| 17 | Oct 23 | Fri | Lost in Translation | Single image | "Borderline" |
| 18 | Oct 26 | Mon | Data-to-claim (ANCHOR 3 — Data drop) | Single image | What we learned in 14 days on the production number |
| 19 | Oct 27 | Tue | Decoded | Single image | Prolactin |
| 20 | Oct 28 | Wed | Build Log | Single image | "Add Atorvastatin 10mg to my dad" — conversational write actions on WhatsApp |
| 21 | Oct 29 | Thu | Ask PrakritGPT #4 | Single image | A month on WhatsApp — patterns we'll carry into November |
| 22 | Oct 30 | Fri | Midnight Reports | Single image | 11:38pm in Indore |

**Post times:** Mon/Wed/Thu — 7:45am IST. Tue (Decoded) — 8:30am IST (peak save window). Fri Founder Note / Midnight Report — 6:30pm IST. Launch day (Oct 12) — 8:15am IST (catches the commute scroll). Anchor 3 data drop (Oct 26) — 8:30am IST.

---

## Production checklist (lock before Oct 1)

- [ ] Meta-verified WhatsApp Business number provisioned and tested with internal team
- [ ] Cutover plan locked: sandbox stays live for existing demo users for 72 hours after production cutover, then deprecated
- [ ] OTP-verified linking flow shipped and load-tested (replaces bare-email `link your@email.com` for production)
- [ ] Webhook scaling validated against bursty load (assume 10× sandbox peak)
- [ ] Conversational write actions ("add this medication", "log this reading") gated behind feature flag, ready for Wed Oct 28 build log
- [ ] Launch-day single image (Post 8) finalised on the production number's verified branding — clean 1080×1080, no demo data shown
- [ ] Single-image master templates (STAT / LIST / QUOTE) carried over from Months 1–4 — no redesign this month
- [ ] PSA tile reviewed by **two clinical reviewers** — this is the first men's-health Decoded; ranges and the active-surveillance framing need to be tight
- [ ] Stats vetting on file:
  - "Iron deficiency 40–50% in Indian women of reproductive age" (NFHS-5)
  - Indian PSA reference ranges by decade — use Indian urology association guidance, not US-only NCCN
  - Folate deficiency prevalence in Indian women of reproductive age (ICMR / NIN data)
  - Prolactin reference ranges — male vs. female vs. pregnancy
  - Message volume number cited in Anchor 3 — pull from `whatsapp_conversations` and confirm with engineering before publish
- [ ] Brand page primed to re-amplify Posts 3, 4, 6, 8, 9, 11, 12, 16, 18, 22 (10 strongest pieces)
- [ ] First-comment text drafted for each post — no URLs in bodies
- [ ] Press list pre-warmed for launch day: 4–5 health journalists DM'd Oct 9 with embargoed heads-up on Oct 12 launch
- [ ] Customer support coverage extended for launch week — assume DM volume spikes 3–5×

---

> **Format (updated):** Every post ships as a single **1080×1080 image** — no carousels, no video/Reels. Each post below shows its **On-graphic copy** (the exact text on the tile) alongside the hook, body, CTA, hashtags, and production notes. (Former carousels are now single hero tiles; the former native videos — Posts 7 and 8 — are now founder pull-quote / launch tiles, and the Stethoscope video, Post 2, is a doctor pull-quote tile.) **Each post's graphic is named by its number:** Post _N_ → `graphics/Post-NN.png` (ready-to-post image) + `graphics/Post-NN.html` (editable source) — e.g. Post 4 = `Post-04.png`. Browse them all in `graphics/index.html`.

---

### Post 1 — Thu Oct 1 — Ask PrakritGPT #1 (pre-launch)
**Series:** Ask PrakritGPT • **Pillar:** PrakritGPT in the Wild • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> 10 questions families asked PrakritGPT on the sandbox number this week. Next week we move to a verified production number — and a lot more of these conversations will start happening.

**Body:**

Anonymised — patterns, never people. Ten questions families asked PrakritGPT this week, on WhatsApp:

→ "Is 18 ng/mL Vitamin D too low for my 9-year-old?"
→ "Mom's BP was 158/96 this morning — should I take her in?"
→ "Can my dad take Pantoprazole and Ecosprin together?"
→ "What does 'mild fatty liver, grade 1' mean?"
→ "My wife's TSH was 5.8 last year, now 7.4. Is this worse?"
→ "Translate this discharge summary into Hindi for my mother-in-law."
→ "Why is my dad's HbA1c 7.2 if he's on Metformin?"
→ "Is creatinine 1.3 dangerous for a 67-year-old man?"
→ "What's the difference between Folate and Folic Acid on the bottle?"
→ "I'm pregnant, ferritin is 9, doctor said 'eat well'. Is that enough?"

The pattern this week: 7 of 10 are about a family member, not the asker. The Family CTO thesis keeps holding.

All of this is on the sandbox number — the one with a join code. Next week it moves to a verified WhatsApp Business number. Same AI. Different door.

**CTA:**
> Save this. Send it to someone who's been meaning to try PrakritGPT. The new number ships next week.

**On-graphic (single image):**

> **Questions families asked this week — on WhatsApp.**
> **10** real, anonymised questions from the sandbox number — and 7 of 10 were about a family member, not the asker. Next week, it moves to a verified production number.
>
> *Footer: Ask PrakritGPT · Prakrit AI*

**Hashtags:** `#PrakritGPT #AIHealth #PrakritAI #WhatsAppHealth #FamilyHealth`

**Production notes:**
- Pull the 10 questions from `whatsapp_conversations` for the last 7 days. Anonymise — strip names, locations, identifiable detail.
- The "different door" line is the bridge to the teaser anchor on Mon Oct 5. Don't over-tease — restraint is the brand.
- No URL in body. First-comment: `prakrit.ai`.

---

### Post 2 — Fri Oct 2 — Other Side of the Stethoscope
**Series:** Other Side of the Stethoscope • **Pillar:** Founder Notes / Doctor credibility • **Format:** Single image • **Slot:** 6:30pm IST

**Hook:**
> A GP from Pune on the one thing families almost always miss after a doctor visit.

**Body:**

The Other Side of the Stethoscope — practising doctors on what families miss. Today: Dr. K., GP, Pune, 22 years in practice.

Her frame is blunt: most families don't lose the diagnosis. They lose the follow-up.

The example she keeps seeing: a patient told to retest TSH in 6 weeks. The 6 weeks become 6 months become a year. The medicine never gets titrated. The number drifts the whole time.

"It isn't carelessness," she says. "It's that the follow-up date lives in one person's head — usually a daughter or a wife — and her head already has 30 other things in it."

Her close is the part that stays with you: "When the follow-up sits inside the family's WhatsApp instead of inside her head, things change. That's a small thing that turns into a big thing."

**CTA:**
> What did your family lose track of after the last doctor visit — the diagnosis, or the follow-up? Honest answers welcome.

**On-graphic (single image):**

> "Most families don't lose the diagnosis. **They lose the follow-up.**"
> — Dr. K., GP, Pune · 22 years in practice
>
> *Footer: The Stethoscope · Prakrit AI*

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-02.png`). Sand background, Terracotta accent.
- Pre-clear the quote with Dr. K. before publish. Get written consent for attribution + tagging.
- The pull-quote on the tile is the load-bearing line; the body carries the fuller story.
- (Optional later: could also be filmed as a 60–80s doctor clip — but the published asset for this slot is the image.)

**Hashtags:** `#PrakritAI #FamilyHealth #IndianHealthcare #PrakritGPT`

---

### Post 3 — Mon Oct 5 — ANCHOR 1 — Founder POV (Teaser)
**Series:** Founder POV / Anchor • **Pillar:** Founder Notes • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> Next week, Prakrit AI moves to a verified WhatsApp Business number. No join code. No sandbox. Just a number you save to your contacts and start using. Here's why that's a bigger deal than it sounds.

**Body:**

Next week, Prakrit AI moves to a verified WhatsApp Business number.

No join code. No sandbox. No "send this exact message to opt in." Just a number you save to your contacts, and start using.

This sounds like a small change. It isn't.

For six months we've been running PrakritGPT on a Twilio sandbox. The sandbox was correct for the build phase — it let us test the AI, the family context, the document handling, the voice, the failure modes — with families who had explicitly opted in. We learned more in that sandbox than we would have any other way.

But a sandbox is a building with one door, and a sign on it that says "only people who already know we exist are allowed in."

A verified WhatsApp Business number is something else.

It's the same door every Indian family already walks through 100 times a day. It's the door that already has their school's parent group, their housing society's broadcast, their kid's tuition teacher, their gas booking, their courier, their bank's OTP, their mother-in-law's "good morning" forward.

We are not adding a channel. We are walking into the room where Indian healthcare actually happens.

Almost everything important about a family's health already lives in WhatsApp:
→ The lab report a daughter forwarded to her brother at 9pm
→ The prescription the doctor's clinic sent on Tuesday
→ The voice note from a worried parent
→ The blood pressure photo from the chemist's BP machine
→ The discharge summary at 1am

For a decade the industry has tried to pull this data out of WhatsApp into a separate app. Indian families never agreed. They kept the data right where it was. We're not arguing with them anymore.

What launches next week:

→ A verified business number, Meta-approved, available to anyone in India
→ Account linking via OTP — your number, your consent, no shared passwords
→ The same family-context AI we've been building, now reachable without an app
→ Read AND write — soon, you'll be able to say "add Atorvastatin 10mg to Dad's medications" in a WhatsApp message, and it lands in his profile

I'm writing this on a Monday. The number ships next Monday. I'll show you the actual walkthrough then.

Until then — if you've been waiting for the moment Prakrit AI stops being something you have to download and starts being a number you message, that moment is one week away.

— Shailesh

**CTA:**
> If your family runs on WhatsApp — which it does — what's the one thing you'd want a health assistant inside it to do first? Genuinely asking.

**On-graphic (single image):**

> **We're moving to a verified WhatsApp Business number.**
> No join code. No sandbox. Just a number you save to your contacts and start using. **We're not adding a channel — we're walking into the room where Indian healthcare actually happens.**
>
> *Footer: Founder POV · ships next week · Prakrit AI*

**Hashtags:** `#PrakritAI #WhatsAppHealth #FamilyHealth #IndianHealthcare #FounderJourney`

**Production notes:**
- Single 1080×1080 Anchor tile (`Post-03.png`). Terracotta background (anchor series), Forest accent.
- This is anchor 1 of 3. Keep it measured — no countdown emojis, no "ARRIVING SOON" energy. The voice is dignified.
- Pin to profile for the week.
- First-comment URL: `prakrit.ai`.
- Brand page re-amplifies within 4 hours, Shailesh tagged.
- Small paid boost (₹3,000–5,000) — this is the post that primes the launch.

---

### Post 4 — Tue Oct 6 — Decoded — Ferritin
**Series:** Decoded • **Pillar:** Decoded • **Format:** Single image • **Slot:** 8:30am IST

**Hook:**
> Your hemoglobin can be "normal" while your iron stores are empty. Ferritin is the number most Indian women never get tested — and the one that explains the tiredness.

**Body:**

Ferritin is the protein that stores iron inside your cells. Hemoglobin tells you how much iron is in your blood right now; ferritin tells you how much you have in reserve. Run out of reserve and your Hb hasn't dropped yet — but you're already exhausted.

The ranges: adult women 15–150 ng/mL is the standard "reference range," adult men 30–300. The catch: many Indian women run 8–20. Inside the lab's "normal" — clinically depleted. For energy, hair, and brain fog, optimal is often 50–80 ng/mL. 15 is not the floor of fine. It's the ceiling of deficiency.

What low ferritin looks like: fatigue that survives sleep, hair shedding 3–4 months after a stressful season, brain fog from 3pm onwards, restless legs at night, a pale inner eyelid, breathlessness on a staircase you used to walk up easily, heavy periods that make it worse — a loop.

Why Indian women especially: plant-based diets (non-heme iron absorbs ~3× less than heme iron), tea/coffee within an hour of meals (tannins block absorption), calcium supplements at the wrong time of day (competing with iron), monthly losses plus pregnancy and breastfeeding draws, and decades of "feeling tired is normal" — culturally normalised, biologically not.

Three questions worth asking your doctor: can we test ferritin AND CBC together, not just Hb? If ferritin is below 30, what's the next step — diet, oral iron, or IV? What's causing the loss — periods, gut absorption, or both?

**CTA:**
> Save this. Forward it to a woman in your life who's "just tired." Track it on Prakrit AI. Decoded — every Tuesday.

**On-graphic (single image):**

> **Ferritin, decoded.**
> **15–150** ng/mL is the lab's "normal" range for women — but many Indian women run 8–20. Inside the range, *clinically depleted.* Your hemoglobin can be "normal" while your iron stores are empty.
>
> *Footer: Decoded · every Tuesday · Prakrit AI*

**Hashtags:** `#Ferritin #IronDeficiency #WomensHealth #PrakritAI #HealthLiteracy`

**Production notes:**
- Pairs with the Hemoglobin Decoded from Month 1 — frame this in first-comment as "the partner post to the June Hb tile."
- Clinical reviewer confirms the 50–80 "optimal" framing — defensible per AAFP / Indian gyn practice, but worth a second pass.
- Strong save candidate. Brand page re-amplifies.

---

### Post 5 — Wed Oct 7 — Build Log #1 (production WhatsApp prep)
**Series:** Build Log • **Pillar:** Build Log • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> "Production WhatsApp" sounds like a checkbox. It isn't. Here's what actually had to be true before we could move PrakritGPT off the sandbox.

**Body:**

"Production WhatsApp" sounds like a checkbox. It isn't.

This week's build log: the actual gate list we had to clear before the WhatsApp Business API number could go live next Monday.

1. **Meta business verification.** Company registration documents, working URL, working privacy policy, working terms — all reviewed, all approved. Took longer than I expected. Took less than I feared.

2. **Display name and brand-name approval.** "Prakrit AI" as the WhatsApp Business display name had to clear Meta's review. Names that mention "AI" or "health" get extra scrutiny — we expected this, planned for it.

3. **Phone number provisioning.** We're using a hosted number through our BSP. Different number from the sandbox. New QR card, new contact, new everything for downstream comms.

4. **Webhook re-pointing.** Every message that hits the production number routes through a webhook that has to be alive in two regions, idempotent, and 200 OK in <5 seconds — Meta will retry aggressively and eventually disable webhooks that don't respond.

5. **Rate-limit handling.** Sandbox traffic was bursty but small. Production assumes we get hit by 10× peak when launch lands. Backoff, queueing, and dead-letter routing all had to work, not just exist.

6. **OTP linking.** The bare-email `link your@email.com` flow that was fine for demos is not fine for production. OTP-verified linking ships alongside the production number — Wednesday Oct 21 build log will go deeper on that.

7. **Audit and consent logging.** Every linked WhatsApp number has a consent record, a timestamp, and a kill switch. If a family member wants out, one message unlinks them. No support ticket required.

8. **Read-only by default, write actions feature-flagged.** The first day on the production number, PrakritGPT can read your family context. Writing — "add Atorvastatin 10mg to Dad" — is behind a flag and rolls out gradually. Confidence is earned, not assumed.

This list looks like infrastructure work. It is. But "production WhatsApp" is the difference between a sandbox that 200 families opted into and a number that any Indian family can save to their contacts and start using.

That difference is the entire point of next Monday.

— Shailesh

**CTA:**
> If you've shipped on the WhatsApp Business API — what bit you that you weren't expecting? Honest answers welcome.

**On-graphic (single image):**

> **What "production WhatsApp" actually means.**
> → Meta business + brand-name verification
> → A hosted production number via our BSP
> → Webhooks live in two regions, 200 OK in <5s
> → Rate-limit handling for 10× sandbox peak
> → OTP linking, consent logging, a kill switch
> → Read-only by default — writes feature-flagged
>
> *Footer: Build Log · every Wednesday · Prakrit AI*

**Hashtags:** `#BuildInPublic #PrakritAI #WhatsAppHealth #StartupIndia #AIInHealthcare`

**Production notes:**
- Single 1080×1080 list tile (`Post-05.png`). Sand background, Terracotta accents.
- This is the most-developer-engagement post of the month. Have Shailesh available to reply in the first 2 hours.
- No URL in body.

---

### Post 6 — Thu Oct 8 — Family CTO
**Series:** The Family CTO • **Pillar:** Family CTO • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> The WhatsApp thread is already the family's medical record. Most families just don't know it. Here's what a typical Family CTO's WhatsApp looks like, and what changes when you make it readable.

**Body:**

Open the WhatsApp of any Family CTO in India. Scroll the "Family" group. You will find a medical record. Most families don't know that's what it is.

What's already there: lab report PDFs forwarded between sisters, prescription photos from this week's GP visit, a voice note from Dad describing a chest tightness, a BP photo from the chemist's machine, a discharge summary at 1am. All sitting in the thread. All unindexed.

What it costs her: she is the index. "Where's Dad's last lipid report?" — in her head. "When did Mom start the new BP tablet?" — in her head. "Which doctor wrote that script?" — in her head. The thread is the data. She is the database.

What goes wrong: she forwards Dad's report to the cardiologist, forgets which version was the latest, and the cardiologist reads the September one, not the October one. A medication gets repeated. This is not a rare story.

What changes with a linked WhatsApp: the same thread, same files — now indexed. "Show me Dad's last 3 lipid reports" — answered in 4 seconds. "Which medicines is Mom on right now?" — answered. "Translate this discharge summary into Hindi for Aaji" — done. She stops being the database. She becomes the editor.

Why WhatsApp, not an app: she isn't downloading an app to manage her family's health. She'd have to convince 5 people to download it too — and that conversation never ends well. WhatsApp is the one app everyone in her family already uses. Meet her there. Not somewhere else.

**CTA:**
> Are you the Family CTO? Open your WhatsApp. Count the medical files in your "Family" group. Then ask why none of them are searchable.

**On-graphic (single image):**

> **The WhatsApp thread is already the medical record.**
> → Lab report PDFs forwarded between sisters
> → Prescription photos from this week's GP visit
> → A voice note from Dad describing chest tightness
> → A BP photo from the chemist's machine
> → A discharge summary at 1am — all unindexed
>
> *Footer: The Family CTO · Prakrit AI*

**Hashtags:** `#FamilyCTO #PrakritAI #WhatsAppHealth #WomensHealth #FamilyHealth`

**Production notes:**
- Single 1080×1080 list tile (`Post-06.png`). Terracotta background (Family CTO series), Sand accents.
- Connects last month's Family Health OS thesis to this month's WhatsApp launch — the bridge post.
- Brand page re-amplifies.

---

### Post 7 — Fri Oct 9 — Founder Note (pre-launch)
**Series:** Founder Note / Founder voice • **Pillar:** Founder Notes • **Format:** Single image • **Slot:** 6:30pm IST

**Hook:**
> The WhatsApp conversation that changed how I think about this product.

**Body:**

A few weeks ago a user — with permission — let me read a thread between her and PrakritGPT.

Her father had a fall. She wasn't sure if his BP medicine made the dizziness worse. She didn't ask Google. She didn't call the hospital. She forwarded his prescription to PrakritGPT and asked the question.

The reply she got referenced the exact two medicines on the prescription, the known interaction risk, and a specific question for the doctor — by name.

I'd written that prompt myself. I'd seen the demo a hundred times. But seeing it inside her actual WhatsApp, in her actual conversation — that was when I understood we weren't building an app. We were building a contact in everyone's phone.

Monday, that contact becomes verified. I'll show you the walkthrough then.

— Shailesh

**CTA:**
> What's the one conversation that made a product click for you — not the demo, the real thing? Curious.

**On-graphic (single image):**

> "We weren't building an app. **We were building a contact in everyone's phone.**"
> — Shailesh, on the conversation that changed how he sees the product
>
> *Footer: Founder Voice · Prakrit AI*

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-07.png`). Forest background, Terracotta accent.
- Bridges to the launch-day post on Monday. Same colour family on Oct 12 (visual continuity).
- (Optional later: could also be filmed as a 60–80s founder Reel — but the published asset for this slot is the image.)

**Hashtags:** `#PrakritAI #WhatsAppHealth #FamilyHealth #FounderJourney`

---

### Post 8 — Mon Oct 12 — ANCHOR 2 — Launch day
**Series:** Founder Note / Anchor / Launch • **Pillar:** Founder Notes / Build Log • **Format:** Single image • **Slot:** 8:15am IST

**Hook:**
> Prakrit AI is live on a verified WhatsApp Business number. Here's a real conversation with it on the production number — no demo data, no edits.

**Body:**

Today, Prakrit AI moves to a verified WhatsApp Business number. The sandbox is retiring. This is a real conversation on the production number — right now, on my phone. No demo data. No edits.

Open WhatsApp and the verified green tick sits next to "Prakrit AI" in the contact header.

→ Ask "What's my dad's last lipid report?" and PrakritGPT replies with a summary — total cholesterol, LDL, HDL, triglycerides, the date, and the comparison to the previous report.
→ Send a lab report PDF (sample data, clearly labelled — not a real patient) and it returns a plain-English summary, flags one out-of-range value, and suggests two questions for the doctor.
→ Send a voice note — "What time should I give Mom her diabetes medicine if she ate dinner at 9?" — and it replies in text, with the option to reply in voice.

Four exchanges, one thread. That's the actual rhythm of the product.

This is what we've been building for. The conversation is the product. The number is in the first comment. Save it. Send a message. See what your family's WhatsApp looks like when it can finally answer questions.

— Shailesh

**CTA:**
> Save the number (first comment). Send "hi." Then tell me what your family's WhatsApp looks like when it can finally answer questions.

**On-graphic (single image):**

> **We're live.**
> Prakrit AI is now on a **verified WhatsApp Business number.** A real conversation on the production number — no demo data, no edits. Save the number. Send a message. See what your family's WhatsApp can answer.
>
> *Footer: Launch day · number in first comment · Prakrit AI*

**Production notes:**
- Single 1080×1080 Anchor / launch tile (`Post-08.png`). Terracotta background (anchor series), Forest accent.
- **Critical:** any family data referenced is sample data only. Real family context in PrakritGPT is private — never show real patient data on the tile or in any paired asset.
- The credibility comes from it being real, not from production polish.
- First-comment: the verified WhatsApp number + a one-line "save this contact, message hi" instruction.
- Brand page re-amplifies within 30 minutes — fastest re-share of the year.
- Paid boost: ₹15,000–20,000 over 72 hours (largest single boost of the 6 months).
- Press DMs go out at the same time as the post lands.

**Hashtags:** `#PrakritAI #WhatsAppHealth #FamilyHealth #IndianHealthcare #PrakritGPT`

---

### Post 9 — Tue Oct 13 — Decoded — PSA (Prostate-Specific Antigen)
**Series:** Decoded • **Pillar:** Decoded • **Format:** Single image • **Slot:** 8:30am IST

**Hook:**
> Most adult daughters don't know their father's PSA number. Most fathers don't either. This is the marker that decides whether prostate cancer is caught at 60 or at 67.

**Body:**

PSA — Prostate-Specific Antigen — is a protein made only by the prostate gland. It's released into the blood in small amounts normally, and rises when something inflames, enlarges, or transforms the prostate. The test is a single blood draw; the number is in ng/mL.

The ranges, age-adjusted (Indian context): age 40–49 <2.5 ng/mL, 50–59 <3.5, 60–69 <4.5, 70+ <6.5. The catch: PSA is a signal, not a verdict. A "high" PSA can be inflammation, infection, or even a recent ride on a bicycle. A trend over time matters more than a single number.

What a high PSA can mean — and what it doesn't: benign enlargement (BPH, very common after 50), prostatitis (inflammation/infection), or prostate cancer — but most elevated PSAs are NOT cancer. What matters is the rate of rise (PSA velocity) and the ratio of free to total PSA. Acting on a single number alone misleads in both directions.

Why Indian families miss this: men's health isn't part of the family health conversation. Fathers don't share their reports with their daughters. Daughters don't ask. Sons don't either. GP visits for "men over 50" rarely include a PSA in India unless the man asks for it. The Family CTO is usually managing her father's BP and sugar — the PSA is the report nobody requests.

What to ask your father's doctor: should he have a baseline PSA at this age? (Most Indian urologists say yes from age 50, age 45 if there's family history.) If PSA is borderline, can we test free PSA % and recheck in 6 weeks? Is a DRE (digital rectal exam) part of this assessment?

**CTA:**
> Save this. Send it to your father — or to the daughter or son who manages his health. The PSA conversation does not start itself. Decoded — every Tuesday.

**On-graphic (single image):**

> **PSA, decoded.**
> **<4.5** ng/mL is the rough reference for a man in his 60s. But *PSA is a signal, not a verdict* — the trend over time matters more than a single number. Most adult children don't know their father's PSA. Most fathers don't either.
>
> *Footer: Decoded · every Tuesday · Prakrit AI*

**Hashtags:** `#PSA #MensHealth #ProstateHealth #PrakritAI #HealthLiteracy`

**Production notes:**
- Two clinical reviewers required — this is the first men's-health Decoded and the first where the marker connects to a cancer screening conversation. Ranges, free-PSA framing, and biopsy-or-not framing must all be defensible.
- Use Indian urology association reference ranges, not US-only NCCN.
- Frame slide 5 carefully — "adult daughter managing father's prostate health" is the Family CTO thesis from the other direction, but don't overplay it. Let the data carry it.
- Brand page re-amplifies.

---

### Post 10 — Wed Oct 14 — Build Log #2 (the cutover)
**Series:** Build Log • **Pillar:** Build Log • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> Yesterday we moved every existing user off the Twilio sandbox and onto the production WhatsApp number. Here's what happened in the 4 hours that mattered.

**Body:**

Yesterday we moved every existing user off the Twilio sandbox and onto the production WhatsApp number.

Here's what happened in the 4 hours that mattered.

**T-minus 1 hour.** Final webhook smoke test on the production endpoint. Send 50 synthetic messages from 5 internal numbers. All 50 return 200. Latency p95 ~140ms. Good.

**T-0.** Production number goes live. We post the launch announcement. The first inbound message from an actual user lands 19 seconds later. (We watched it happen on a dashboard. There was a small cheer in the office. Yes, it was a Monday morning. Yes, we cheered.)

**T+12 minutes.** The first edge case. A user who'd linked their account in the sandbox sends a message to the production number. The number doesn't recognise them — different identity. They're treated as a fresh, unlinked user. They get the "send `link your-email` to connect your Prakrit account" reply. They write back, slightly confused, because they linked weeks ago.

We had planned for this. The migration was *not* automatic. We didn't want to silently inherit consent across phone identities. We sent every existing sandbox user an in-app and email note 48 hours earlier: re-link the new number, via OTP this time.

About 60% of users re-linked in the first 24 hours. The other 40% are getting a gentle nudge over the next 7 days.

**T+45 minutes.** First volume spike. About 9× our sandbox baseline. Webhook handlers stay green. The auto-scaler adds workers. The DLQ stays empty.

**T+2 hours.** First PDF upload from the production number. Pre-launch we'd specifically hardened PDF and image handling — Twilio's media URLs had been a source of trouble. This time, the file lands, gets parsed, gets summarised. The user replies "thanks." That's the whole exchange. It's also the whole product.

**T+3 hours.** First multilingual conversation. User sends in Hinglish ("Mummy ka sugar 280 hai, kya karein?"). PrakritGPT replies in clear, calm Hinglish. We did not engineer this for launch day. It's been working for months. But seeing it in production traffic on day one made the team smile.

**T+4 hours.** Stability hold. No incidents. No rollbacks. Volume settling into a new baseline ~6× sandbox.

What I'm taking away on day two:

1. The slowest part of launch was not the infrastructure. It was the consent re-link. Identity is the hard problem in any platform migration. Plan for it; don't engineer around it.

2. The production number got messages from numbers we'd never seen. Word travels fast in WhatsApp. The viral coefficient of a verified business number in India is higher than any acquisition channel we've ever paid for.

3. The team had three different runbooks open. None of them got used. Things mostly worked. Boring is good on launch day.

— Shailesh

**CTA:**
> If you've cut over a platform from sandbox to production — what's the part you forgot to plan for? Honest war stories welcome.

**On-graphic (single image):**

> "The first inbound message landed **19 seconds** after we went live. The slowest part of launch wasn't the infrastructure — it was the consent re-link."
> — Shailesh, Twilio sandbox → Meta-verified WABA
>
> *Footer: Build Log · every Wednesday · Prakrit AI*

**Hashtags:** `#BuildInPublic #PrakritAI #WhatsAppHealth #StartupIndia #AIInHealthcare`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-10.png`). Sand background, Terracotta accent.
- This is engineering-credibility content. Will trigger replies from infra/devtools people. Reply substantively within 90 minutes.
- Brand page re-amplifies.

---

### Post 11 — Thu Oct 15 — Ask PrakritGPT #2 (48 hours in)
**Series:** Ask PrakritGPT • **Pillar:** PrakritGPT in the Wild • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> 48 hours on the production WhatsApp number. 10 questions that arrived in the first 48 hours. (Anonymised. Patterns, not people.)

**Body:**

Ten questions that landed in the first 48 hours on the production number:

→ "Is fatty liver grade 2 reversible?"
→ "My 4-year-old has fever 102 for 2 days, paracetamol every 6 hours — what do I watch for?"
→ "Dad's PSA is 5.8. Doctor said 'come back in 3 months.' Should we push for more?"
→ "What does 'mild concentric LVH' on echo mean?"
→ "I'm 32, ferritin 12, doctor said it's fine. Is it?"
→ "Translate this radiology report into Marathi for my mother."
→ "Dad's eGFR went from 78 to 65 in a year. Should we see a nephrologist?"
→ "Can my MIL take Cetirizine if she's on Telmisartan?"
→ "Forgot if my husband took his statin last night — should he take today's or skip?"
→ "My father is 67, BP 152/94 this morning, no chest pain. Is this an ER moment?"

A new pattern in 48 hours: for the first time, decision questions outnumber explanation questions. People aren't asking "what does this mean?" They're asking "what do I do?"

Why the shift? On the sandbox, users were learning the product. On the production number, they're using it. A learning user explains. A using user decides. This is the difference we'd hoped for.

**CTA:**
> Save the WhatsApp number (in the first comment). Send a message. Ask the question that's been sitting in your head.

**On-graphic (single image):**

> **48 hours on the production number.**
> **48h** in, and a new pattern: for the first time, *decision questions outnumber explanation questions.* A learning user explains. A using user decides.
>
> *Footer: Ask PrakritGPT · Prakrit AI*

**Hashtags:** `#PrakritGPT #AIHealth #PrakritAI #WhatsAppHealth #FamilyHealth`

**Production notes:**
- Pull all 10 from `whatsapp_conversations` for Oct 12–13. Anonymise fully.
- First-comment: the verified WhatsApp number.
- Brand page re-amplifies.

---

### Post 12 — Fri Oct 16 — Midnight Reports
**Series:** Midnight Reports • **Pillar:** Family CTO + PrakritGPT in the Wild • **Format:** Single image • **Slot:** 6:30pm IST

**Hook:**
> 2:14am in Hyderabad. A son had just helped his father out of the bathroom after a near-faint. He didn't call an ambulance. He sent a WhatsApp.

**Body:**

2:14am, Hyderabad.

A son in his 30s had just helped his 71-year-old father out of the bathroom. His father had felt dizzy, gripped the doorframe, hadn't fallen — but had nearly. He was now lying on his bed, water in his hand, the son sitting next to him.

He didn't call an ambulance. He didn't wake his mother. He didn't Google.

He sent a WhatsApp.

To Prakrit AI's production number — five days old.

He typed three things:
→ His father's age and existing conditions (hypertension, controlled diabetes).
→ His father's morning BP (138/86) and his evening BP (118/72 — the BP he'd taken on the chemist's machine on the way home from work).
→ The fact that his father takes his BP medicine at 9pm, dinner at 9:30, water sparingly through the evening.

By 2:17, he had:
→ A plain-English read of the BP drop pattern (likely orthostatic, given the timing and the water intake).
→ Three signs that meant "go now" (chest pain, slurred speech, persistent vomiting, repeated faints).
→ A list of three questions for the morning GP call.
→ A specific instruction: water now, sit up slowly when he gets up next time, do not skip tomorrow's dose without doctor input.

He didn't sleep at 2am because the dizziness ended. He slept at 2am because he wasn't carrying the decision alone.

His father was fine the next morning. The GP confirmed the orthostatic-drop reading and adjusted the timing of the BP medicine. The episode didn't recur.

This is the fourth Midnight Report. The first one on the production number.

The number is five days old. Almost every Midnight Report from here onwards will be from WhatsApp — because that's where this product lives now.

We did not build a hospital. We built a contact in a son's phone, who at 2:14am gave him something useful to do other than panic.

That, increasingly, is the job.

— Shailesh

*(Detail shared with consent. Names, location specifics, and timing-of-day shifted enough to protect identity. Clinical details intact.)*

**CTA:**
> If a Midnight Report has happened in your family this year — tell us in the comments. No names, no identifying detail. Just the shape of the moment.

**On-graphic (single image):**

> "He slept at 2am not because the dizziness ended — **but because he wasn't carrying the decision alone.**"
> — 2:14am, Hyderabad · the production number, five days old
>
> *Footer: Midnight Reports · Prakrit AI*

**Hashtags:** `#PrakritAI #MidnightReports #FamilyHealth #PrakritGPT #WhatsAppHealth`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-12.png`). Forest background, Terracotta accent.
- Consent line is non-negotiable. If consent can't be secured for this exact story, reframe explicitly as a composite of the patterns seen in the first week.
- Brand page re-amplifies 4 hours later.

---

### Post 13 — Mon Oct 19 — Founder POV
**Series:** Founder POV • **Pillar:** Founder Notes • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> The clinic was never a building. Indian healthcare figured this out years before the industry did. We're just catching up.

**Body:**

The clinic was never a building.

Indian families have known this for years.

Look at where health decisions actually get made in an Indian home:
→ The kitchen, while cooking.
→ The car, on the way home from a doctor's visit.
→ The living room, after a report arrives by email.
→ The school carpool, between a chemist call and a follow-up.
→ WhatsApp, at 11pm, when someone forwards a photo of a pill bottle.

These are the rooms where the work happens. The clinic is not where the clinic is.

For two decades, India's health tech industry has tried to pretend otherwise. We built apps that wanted to be the new clinic — download this, log in here, enter your records there. The apps were beautiful. The download numbers were respectable. The retention numbers were terrible.

Why?

Because the apps were asking the Family CTO to leave the rooms where the work actually happens, and come to a new room — built for her, but not where she lived. Indian families never agreed to relocate.

We didn't.

We walked into WhatsApp because that's where the clinic already is. A verified business number is not a feature — it's a relocation. Of ours, not of theirs.

A week into the production number, I'm watching message traffic at 6am (the morning BP check), at 11am (the lab report opened on a desk), at 4pm (the school doctor's note), at 11pm (the worried parent), at 2am (the discharge summary).

Five clinics. Same family. None of them are buildings.

This is what we mean when we say "WhatsApp is the clinic."

It's not a marketing line. It's a description of what Indian healthcare has already been doing — invisibly, manually, exhaustingly — for years.

The job from here is to make that clinic less invisible, less manual, and less exhausting.

— Shailesh

**CTA:**
> Where in your home or your phone does your family's health actually happen? Genuine question — would love to read the patterns.

**On-graphic (single image):**

> "The clinic was never a building. **WhatsApp is the clinic.**"
> — Shailesh, on where Indian healthcare actually happens
>
> *Footer: Founder POV · Prakrit AI*

**Hashtags:** `#PrakritAI #IndianHealthcare #FamilyHealth #WhatsAppHealth #FounderJourney`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-13.png`). Forest background, Terracotta accent.
- Category-definition post. The "WhatsApp is the clinic" frame should travel beyond this post. Tag a few healthtech founders in comments where natural.
- No URL in body.
- Brand page re-amplifies.

---

### Post 14 — Tue Oct 20 — Decoded — Folate
**Series:** Decoded • **Pillar:** Decoded • **Format:** Single image • **Slot:** 8:30am IST

**Hook:**
> Folate is the marker most reproductive-age women in India are never told to test. It's also the one whose deficiency damages a pregnancy in week 4 — before most women know they're pregnant.

**Body:**

Folate is vitamin B9. Your body needs it to build DNA — every time a cell divides. In a developing baby, the fastest-dividing cells are forming the brain and spinal cord. The window is weeks 0 to 6 of pregnancy, and low folate in that window raises the risk of neural tube defects. Most women don't know they're pregnant in week 4.

The ranges: serum folate (the most common test) — deficient <3 ng/mL, borderline 3–5.9, adequate >6. Red Blood Cell folate (a better long-term measure) — adequate >280 ng/mL. For women planning a pregnancy, target the higher end of "adequate."

What low folate looks like outside pregnancy: fatigue overlapping with iron deficiency, a sore tongue or recurring mouth ulcers, pale skin, hair fall. It's often missed because it walks alongside low B12 and low ferritin — the trio Indian women carry without knowing.

Why Indian women especially: cooked-to-death greens lose folate fast (it's water-soluble and heat-sensitive), pregnancies are often unplanned (so folate isn't started in time), folic-acid fortification of staples is inconsistent across India, and long-term use of certain medications (anti-epileptics, some PCOS protocols) can deplete it. "I'll start the supplement when I'm pregnant" is already too late for the window that matters.

What to ask your doctor: if I'm planning a pregnancy in the next year, when should I start folic acid? Should we test folate AND B12 together, not just one? Is 400 mcg the right dose for me, or do I need more (5mg for some conditions)?

**CTA:**
> Save this. Send it to any woman in her reproductive years who hasn't been told. Folate is a marker, not a moment. Decoded — every Tuesday.

**On-graphic (single image):**

> **Folate, decoded.**
> **Week 4** is when folate deficiency damages a pregnancy — and *most women don't know they're pregnant in week 4.* It's the marker most reproductive-age Indian women are never told to test.
>
> *Footer: Decoded · every Tuesday · Prakrit AI*

**Hashtags:** `#Folate #WomensHealth #Pregnancy #PrakritAI #HealthLiteracy`

**Production notes:**
- Clinical reviewer confirms the "5mg dose for some conditions" line — refers to MTHFR variants, women on anti-epileptics, prior NTD pregnancy. Keep specific examples out of the slide to avoid drift; reviewers can sign off on the general statement.
- ICMR folate prevalence data — confirm latest figure before publish if cited in caption.
- Brand page re-amplifies.

---

### Post 15 — Wed Oct 21 — Build Log #3 (OTP-verified linking)
**Series:** Build Log • **Pillar:** Build Log • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> Bare-email account linking was correct for demos. Wrong for production. Here's the OTP-verified flow that shipped with the launch — and the one design call I'm still going back and forth on.

**Body:**

For six months in the sandbox, linking a WhatsApp number to a Prakrit account looked like this:

```
You: link priya@example.com
PrakritGPT: ✅ linked.
```

That flow was correct for demos. It was wrong for production. Anyone who knew your email could claim your account. Fine when 200 people in a sandbox are friends-of-the-team. Catastrophic for anyone else.

So the production cutover shipped with OTP-verified linking.

**The flow that's live as of this week:**

1. User sends `link priya@example.com` to the production number.
2. PrakritGPT replies: *"To link priya@example.com to this WhatsApp number, we'll send a 6-digit code to that email. Send 'send code' to receive it."*
3. User sends `send code`. Code dispatched via email.
4. User receives the code in their inbox, sends it back on WhatsApp.
5. We verify, link the phone number to the account, log the consent record with timestamp, IP, and device fingerprint.
6. If three codes fail or 10 minutes pass, the request expires. Clean.

The user-facing change: linking now takes 30–60 seconds instead of 5. The tradeoff is intentional — friction in proportion to the data on the other side. PrakritGPT has access to lab reports, prescriptions, allergies. The gate had to grow up.

The thing I'm still going back and forth on:

**Whether to use SMS OTP or email OTP as the default.**

- SMS OTP is faster and feels more "WhatsApp-native." But it ties identity to a phone number — which is fragile in India (numbers change, dual-SIM households share numbers, parents and adult children share phones).
- Email OTP is slower and feels more bureaucratic. But it ties identity to the account *owner* — which is the right anchor for a health record.

We went with email OTP for production. SMS OTP will probably arrive as a fallback for users without email, but as a secondary, not primary, anchor.

If you've designed a consent flow in healthcare or fintech — I'd genuinely value your take on this. The non-obvious failure modes are what I'm trying to anticipate.

— Shailesh

**CTA:**
> Email-first or SMS-first for linking? And why? Real arguments welcome — I'm still calibrating.

**On-graphic (single image):**

> "Linking now takes 30–60 seconds instead of 5. **Friction in proportion to the data on the other side.** The gate had to grow up."
> — Shailesh, on shipping OTP-verified linking
>
> *Footer: Build Log · every Wednesday · Prakrit AI*

**Hashtags:** `#BuildInPublic #PrakritAI #WhatsAppHealth #StartupIndia #AIInHealthcare`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-15.png`). Sand background, Terracotta accent.
- Strong developer engagement post. Have Shailesh reply in the first 2 hours.
- This post intentionally asks a real open question — replies become future product input.

---

### Post 16 — Thu Oct 22 — Ask PrakritGPT #3
**Series:** Ask PrakritGPT • **Pillar:** PrakritGPT in the Wild • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> 10 days on the production WhatsApp number. The patterns are starting to look different from anything we saw in the sandbox.

**Body:**

Anonymised data, October 2026. Five patterns from 10 days on the production number — patterns we did NOT see in the sandbox:

1. The 9pm spike is bigger than the 11pm spike. The sandbox peaked late (11pm–2am); production peaks earlier — 8pm–10pm, post-dinner family time. This is the Family CTO doing her "evening rounds."

2. Father-related questions are up 2.3× vs. sandbox. Adult daughters and sons are asking about their parents' reports at higher rates than self-care questions. The Family CTO thesis isn't just about young mothers — it's about adult children.

3. Voice notes are 27% of inbound messages on the production number (sandbox was ~12%). WhatsApp users default to voice, and health questions are no exception. Hands-busy, kid-watching, parent-on-call — voice wins.

4. The first 3 messages predict the 30th. Users who ask a translation question (PDF, lab term, doctor's word) in their first 3 messages have 4× the 30-day retention of users who ask a hypothetical "what is X?" question. Doing beats learning.

5. Multilingual conversations are up sharply. Hindi, Hinglish, Marathi, Tamil — all visible in week 1 of production traffic. The sandbox skewed English; production looks like India. The verified number is reaching audiences English-only never did.

**CTA:**
> The patterns will keep shifting. We'll keep sharing. Save the number (first comment) and send a message.

**On-graphic (single image):**

> **10 days of production data — patterns the sandbox never showed.**
> → The 9pm spike is bigger than the 11pm spike
> → Father-related questions up 2.3× vs. sandbox
> → Voice notes are 27% of inbound messages
> → The first 3 messages predict the 30th
> → Multilingual conversations up sharply — India, not English-only
>
> *Footer: Ask PrakritGPT · Prakrit AI*

**Hashtags:** `#PrakritGPT #AIHealth #PrakritAI #WhatsAppHealth #FamilyHealth`

**Production notes:**
- All 5 patterns must come from real data — confirm sandbox vs. production deltas with engineering before publish. If a number doesn't survive scrutiny, swap the pattern.
- The "2.3×" "27%" "4×" figures need exact values pulled the day before publish.
- Brand page re-amplifies.

---

### Post 17 — Fri Oct 23 — Lost in Translation — "Borderline"
**Series:** Lost in Translation • **Pillar:** Decoded / Health Literacy • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> "It's borderline." Three of the most reassuring-sounding words in Indian healthcare. Also three of the most consequential. Here's what "borderline" actually means — and what to do with it.

**Body:**

What the doctor usually means: "the number is outside the optimal range, but not yet at the threshold I treat aggressively." Honest, and useful in a 7-minute consult — often delivered with the implicit instruction to come back in a few months.

What the family usually hears: "It's fine." "Don't worry." "Not a real problem." The implicit instruction received is: forget about it. This is the translation gap.

What "borderline" actually is, statistically — the zone where the disease is won or lost: HbA1c 5.7–6.4 → 5–10% progress to diabetes every year; TSH 4.5–6 → a meaningful share develop overt hypothyroidism within 5 years; BP 130–139/80–89 → significantly elevated long-term cardiac risk; ferritin 15–30 → already symptomatic for many women.

What to do with "borderline": treat it as a number with a deadline, not a number to ignore. Ask "What would 'no longer borderline' look like — and by when?" Ask "What's the next test, and when?" Ask "If I do nothing, what does this number become in 6 months?" Those three questions move "borderline" from passive to active.

What to write down, and where: the number, the date, the doctor's specific words, the retest date. If it lives in one person's head, it disappears. If it lives in your family's WhatsApp — searchable — it doesn't.

**CTA:**
> Save this. Send it to anyone whose doctor said "it's borderline" — and who's been carrying that word without a deadline. Lost in Translation — a Prakrit AI series.

**On-graphic (single image):**

> **"It's borderline" is the zone where the disease is won or lost.**
> → HbA1c 5.7–6.4 → 5–10% progress to diabetes a year
> → TSH 4.5–6 → many develop overt hypothyroidism in 5 years
> → BP 130–139/80–89 → elevated long-term cardiac risk
> → Ferritin 15–30 → already symptomatic for many women
>
> *Footer: Lost in Translation · Prakrit AI*

**Hashtags:** `#LostInTranslation #HealthLiteracy #PrakritAI #FamilyHealth #IndianHealthcare`

**Production notes:**
- Single 1080×1080 list tile (`Post-17.png`). Sand background, Terracotta accents.
- Clinical reviewer confirms the progression statistics on the tile — defensible per IDF, ATA, JNC8 / ACC guidance but each one needs a source on file.
- This is a strong save candidate — savable, shareable, and the title travels well.
- Brand page re-amplifies.

---

### Post 18 — Mon Oct 26 — ANCHOR 3 — Data drop
**Series:** Data-to-claim / Anchor • **Pillar:** Build Log + PrakritGPT in the Wild • **Format:** Single image • **Slot:** 8:30am IST

**Hook:**
> 14 days on the production WhatsApp number. The numbers that surprised us most. (Anonymised, aggregated, October 2026.)

**Body:**

Fourteen days on the production number — [X,000] messages, [Y] families, [Z] documents read. The numbers that surprised us most:

The headline: [X,000] messages in the first 14 days — [N×] more than the average sandbox fortnight. The verified-number effect is real, and bigger than we modelled.

Where the messages came from: [A]% from numbers we'd never seen before, [B]% from existing sandbox users who re-linked via OTP, [C]% from numbers in tier-2 and tier-3 cities — the audience the English-only web app barely reached. WhatsApp is doing what the web app couldn't.

What people did with the AI: [P]% of conversations involved a document upload (PDF or image), [Q]% included a voice note, [R]% asked a question about a family member, not the asker. The 60% family-care pattern from June is now [R]% — steady, not seasonal.

What surprised us: average conversation length on the production number is [L] turns, [N]% longer than sandbox. [V]% of new users sent a message within 10 minutes of saving the contact — WhatsApp is a zero-onboarding interface. And complaints about not-helpful answers dropped [W]% vs. sandbox; production users self-select for real questions.

What we're carrying into November: conversational write actions go to GA — "add this medication," "log this BP" become first-class; voice-out replies (PrakritGPT replies in audio when you message in audio); and more Indian languages, deliberately not all at once.

**CTA:**
> Save the number (in the first comment). Send a message. Become one of the next [X,000]. PrakritGPT — now on a number you don't have to download.

**On-graphic (single image):**

> **14 days on the production number.**
> **14** days, and the numbers that surprised us most. The *verified-number effect is real* — and bigger than we modelled. WhatsApp reached tier-2 and tier-3 cities the English-only web app barely touched.
>
> *Footer: What we learned · data drop · Prakrit AI*

**Hashtags:** `#PrakritAI #WhatsAppHealth #BuildInPublic #PrakritGPT #FamilyHealth`

**Production notes:**
- Single 1080×1080 Anchor STAT tile (`Post-18.png`). Terracotta background (anchor series), Forest accent. The headline "14" is the only hard number on the tile — keep all other figures in the body where they can be vetted late.
- **Every bracketed value [X,000], [N×], [A]%, [B]%, [C]%, [P]%, [Q]%, [R]%, [L], [V]%, [W]% in the Body must be replaced with vetted real numbers pulled from `whatsapp_conversations` for Oct 12–25 the night before publish.**
- Two reviewers on the data: engineering + Shailesh. Any number that can't be defended gets dropped.
- This is the highest-stakes single-image post of the month. Brand page re-amplifies within 30 minutes.
- Paid boost: ₹5,000–8,000 over 48 hours.
- First-comment: the verified WhatsApp number.

---

### Post 19 — Tue Oct 27 — Decoded — Prolactin
**Series:** Decoded • **Pillar:** Decoded • **Format:** Single image • **Slot:** 8:30am IST

**Hook:**
> Prolactin is the marker most often tested when something is "off" — irregular periods, infertility, unexplained galactorrhea, low libido — and most often misinterpreted.

**Body:**

Irregular periods. Trouble conceiving. Sometimes a milky discharge no one wants to talk about. The doctor orders prolactin. The number comes back high. Most people don't know what to do with it — including some doctors.

Prolactin is the hormone that makes breast milk, but it does much more. It's made by the pituitary gland. Levels rise during pregnancy and breastfeeding (expected) and rise when something is off (not expected). High prolactin can suppress ovulation, periods, and fertility.

The ranges: non-pregnant women 4–23 ng/mL, men 4–15, pregnancy 10–209 (expected to rise). The catch: a slightly high prolactin from stress, a recent breast exam, a bad night's sleep, or even the blood draw itself is common. A single high value is rarely the answer. The retest matters.

What a high prolactin can mean: macroprolactin (a benign, larger molecule that some assays misread as prolactin); stress, recent nipple stimulation, recent exercise; medications (certain antipsychotics, antidepressants, anti-nausea drugs, BP medicines); hypothyroidism (high TSH drives prolactin up — test thyroid alongside); or a pituitary microadenoma (a small, usually benign, pituitary growth). Not all "high" prolactin is the same problem.

Why this gets mishandled: doctors short on time treat the number, not the cause. Macroprolactin testing isn't routine and is often skipped. The "stress retest" — recheck on a calm morning, sitting down, no recent activity — is often skipped. Patients get medication for a benign assay artefact, or miss a treatable thyroid cause.

What to ask your doctor: before treating, can we retest under standardised conditions and check for macroprolactin? Have we checked TSH at the same time? If prolactin is genuinely high, do we need an MRI of the pituitary — and at what threshold?

**CTA:**
> Save this. Send it to anyone whose prolactin came back "a bit high" — and who's been on medication for it without retesting. Decoded — every Tuesday.

**On-graphic (single image):**

> **Prolactin, decoded.**
> **4–23** ng/mL for non-pregnant women. But a single high value is rarely the answer — stress, sleep, even the blood draw can raise it. *The retest matters.* Most people don't know what to do with it. Including some doctors.
>
> *Footer: Decoded · every Tuesday · Prakrit AI*

**Hashtags:** `#Prolactin #WomensHealth #Hormones #PrakritAI #HealthLiteracy`

**Production notes:**
- Clinical reviewer pass mandatory — the macroprolactin framing in particular needs sign-off, and the MRI-threshold guidance must stay generic (not specific cutoffs).
- This is a strong "send to a friend" tile — track the share count.
- Brand page re-amplifies.

---

### Post 20 — Wed Oct 28 — Build Log #4 (conversational write actions)
**Series:** Build Log • **Pillar:** Build Log • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> Yesterday a user wrote "add Atorvastatin 10mg, once daily, to my dad's medications" on WhatsApp. Before it was saved, PrakritGPT read it back and waited for a "YES." This is the build log for the feature that turned PrakritGPT from a reader into a writer.

**Body:**

Yesterday, a user wrote: *"Add Atorvastatin 10mg, once daily, to my dad's medications"* on WhatsApp.

PrakritGPT did not save it straight away. It read the request back — *"You want to add Atorvastatin 10mg, once daily, to your father's medications. Reply YES to confirm."* — and asked one clarifying question (start date). She replied "from tomorrow," then "YES." Only then was it written to her father's profile. Nothing is saved until you confirm.

This is the build log for the feature that turned PrakritGPT from a reader into a writer.

For five months, PrakritGPT on WhatsApp could only *read* family context — documents, conditions, medications, allergies. It could not change anything. The web app could. WhatsApp could not. That was deliberate. Writing to a health record is irreversible in spirit if not in code, and we wanted the read path to be rock-solid before opening the write path.

This week, the write path opens — gradually.

**What's live:**

1. **Add a medication.** "Add Crocin 500mg, 1 tablet, twice daily, for my son" → the AI parses the medication, dose, schedule, and which family member. If a field is missing, it asks. If a field is ambiguous (which "son" if there are two), it asks. If a field could be dangerous (a dose well outside typical), it flags and asks for explicit confirmation.

2. **Log a reading.** "Mom's BP this morning was 142/88" → goes into the timeline as a tagged BP reading, with the date, the family member, and the value.

3. **Log a symptom.** "Dad has a mild cough today, no fever" → added to the timeline, no diagnostic claim.

**What's NOT live, deliberately:**

- Removing or editing existing medications. Removal is high-stakes — we want a deliberate web app click for that, not a WhatsApp message.
- Anything that looks like prescribing. PrakritGPT will never *suggest* a medication or dose on WhatsApp. Users can only log what their doctor has prescribed.
- Anything saved silently. **Every write goes through a "you said X — reply YES to confirm" turn before anything lands.** Nothing is written to a health record until the user explicitly confirms in that turn. We confirm before we write — we don't write first and offer to undo.

**The thing that made this hard:**

Natural language is sloppy. "Atorvastatin 10mg" is clear. "The new statin Dad started, the small one" is what people actually write. The parser has to refuse to guess. It has to ask the next question instead. We err heavily on the side of "I didn't quite catch that — was it Atorvastatin or Rosuvastatin?" rather than "I'll go with my best guess."

The principle: a missed entry costs a re-typed message. A wrong entry costs trust.

— Shailesh

**CTA:**
> If you've built natural-language write actions for any high-stakes domain — what's your fall-back when the parser isn't sure? Genuine question.

**On-graphic (single image):**

> "Add Atorvastatin 10mg to my dad." Every write goes through a **"you said X — reply YES to confirm"** turn before anything is saved.
> — Shailesh, on conversational write actions · confirm before write
>
> *Footer: Build Log · every Wednesday · Prakrit AI*

**Hashtags:** `#BuildInPublic #PrakritAI #WhatsAppHealth #AIInHealthcare #StartupIndia`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-20.png`). Sand background, Terracotta accent.
- The tile and Body both describe **confirm-before-write**: every write goes through a "you said X — reply YES to confirm" turn BEFORE anything is saved. Do NOT describe a write-then-undo model anywhere.
- If paired with any screenshot, show the read-back / YES-to-confirm step — mocked or with consent, never a real patient's data.
- The "won't prescribe" stance is load-bearing — keep it prominent.
- Brand page re-amplifies.

---

### Post 21 — Thu Oct 29 — Ask PrakritGPT #4 (month in review)
**Series:** Ask PrakritGPT • **Pillar:** PrakritGPT in the Wild • **Format:** Single image • **Slot:** 7:45am IST

**Hook:**
> A month on the production WhatsApp number. 6 patterns we'll carry into November. (Anonymised, October 2026.)

**Body:**

Anonymised, aggregated data, October 2026. Six patterns from a month on the production number:

1. The verified number changed who's writing. Sandbox users skewed English, urban, professional. Production users are multilingual, multi-city, and multi-generational — including adult children writing for their parents. The number reached audiences the app never could.

2. Voice notes are 1 in 4 inbound messages, predominantly in regional languages and Hinglish. Voice isn't a feature for these users. It's the default.

3. The 2am question is a real, recurring thing — discharge summaries, fever cycles, post-fall confusion. The midnight pattern is now a documented usage spike, not an anecdote.

4. The Family CTO thesis hardened. Across the month, more than 6 in 10 conversations involve a family member other than the sender. Adult daughters write the most, adult sons the second most; mothers write for their children, wives for their husbands. Self-only conversations are the minority.

5. PSA and prostate-related questions saw a notable bump after the Decoded post on Oct 13. Men's health is a quiet, real need.

6. Once a user writes the first medication via WhatsApp, repeat write actions follow within 48 hours. Trust earned on a small action transfers to the next.

**CTA:**
> November will go deeper. New features. New voices. New numbers. Save the WhatsApp number (first comment). Ask PrakritGPT — weekly this month, fortnightly from November.

**On-graphic (single image):**

> **A month on WhatsApp — patterns we'll carry into November.**
> → The verified number changed who's writing
> → Voice notes are 1 in 4 inbound messages
> → The 2am question is a documented spike, not anecdote
> → 6 in 10 conversations are about another family member
> → Trust on a small write action transfers to the next
>
> *Footer: Ask PrakritGPT · Prakrit AI*

**Hashtags:** `#PrakritGPT #AIHealth #PrakritAI #WhatsAppHealth #FamilyHealth`

**Production notes:**
- All 6 patterns confirmed from `whatsapp_conversations` + `ai_chat_messages` data for the month. Any pattern that doesn't hold gets dropped.
- This is the month-closer for the Ask PrakritGPT cadence. Sets up the cadence shift back to fortnightly in November.
- Brand page re-amplifies.

---

### Post 22 — Fri Oct 30 — Midnight Reports
**Series:** Midnight Reports • **Pillar:** Family CTO + PrakritGPT in the Wild • **Format:** Single image • **Slot:** 6:30pm IST

**Hook:**
> 11:38pm in Indore. A mother had been awake for three days. Not because her child was sick, but because his report wasn't.

**Body:**

11:38pm, Indore.

A mother of an 8-year-old had been awake for three nights running. Her son had been mildly unwell — a long cold, a slight cough, nothing dramatic — and a chest X-ray taken on day three had come back with a phrase that she couldn't sleep through.

*"Mild perihilar prominence. Non-specific. Clinical correlation advised."*

Her paediatrician had said it was probably nothing. Her mother-in-law had said it was probably nothing. The internet — the internet had said what the internet always says.

At 11:38pm she forwarded the report to Prakrit AI's WhatsApp number — the one we'd put live 18 days earlier.

By 11:43, she had:

→ A plain-English read of what "perihilar prominence" usually indicates in a child this age (commonly reactive inflammation from a viral infection, very often resolving).
→ The reassurance that "non-specific" and "clinical correlation advised" together usually mean "the X-ray doesn't tell a clear story; how the child looks matters more than the picture."
→ Three concrete observations to make over the next 48 hours (work of breathing, oxygen saturation if measurable, persistence of fever).
→ Two questions to take to the paediatrician at the next visit.
→ One sentence that mattered most: "What the report is *not* saying is more meaningful than what it is saying."

She wrote back, "thank you. I think I can sleep tonight."

We don't know whether she slept. We do know she stopped messaging.

This is the fifth Midnight Report — and the last one we'll publish in October. Almost every one of them this month has been on WhatsApp. The platform did what we hoped it would: it met families where the worry actually lives.

October is closing on 22 LinkedIn posts, 1 production cutover, [N,XXX] messages on the new number, and one mother in Indore who slept.

November is about building further out from here. But the job, this month, was to walk into the room where Indian healthcare actually happens.

We walked in.

— Shailesh

*(Detail shared with consent. Identifying detail shifted enough to protect the family. Clinical detail intact.)*

**CTA:**
> If your family had a Midnight Report this month — tell us in the comments. No names, no specifics. Just the shape of the moment.

**On-graphic (single image):**

> "Thank you. I think I can sleep tonight." **We walked into the room where Indian healthcare actually happens.**
> — 11:38pm, Indore · the production number, 18 days old
>
> *Footer: Midnight Reports · Prakrit AI*

**Hashtags:** `#PrakritAI #MidnightReports #FamilyHealth #PrakritGPT #WhatsAppHealth`

**Production notes:**
- Single 1080×1080 pull-quote tile (`Post-22.png`). Forest background, Terracotta accent.
- Closes the month. Sets up Month 6's "vision and ecosystem" arc cleanly.
- Replace `[N,XXX]` in the Body with the actual confirmed message count for Oct 12–30 the day before publish.
- Consent line is non-negotiable. If this exact story can't be secured, replace with composite framing.
- Brand page re-amplifies within 4 hours. This is the second-strongest piece of the month after the launch post.

---

## Brand-page re-amplification queue

The 10 posts to re-share from the brand page, with Shailesh tagged, within 4 hours of original post (within 30 minutes for the launch-day post):

| # | Original | Reason |
|---|---|---|
| 1 | Post 3 — Anchor 1 (Teaser) | Primes the launch arc; sets the WhatsApp-is-the-clinic frame |
| 2 | Post 4 — Decoded: Ferritin | Pairs with June's Hb post; high save candidate |
| 3 | Post 6 — Family CTO (single image) | The WhatsApp / Family CTO bridge piece |
| 4 | Post 8 — Anchor 2 (Launch day) | Launch peak — fastest re-share of the year |
| 5 | Post 9 — Decoded: PSA | First men's-health Decoded; broadens reach |
| 6 | Post 11 — Ask PrakritGPT (48 hours in) | Real-time launch reinforcement |
| 7 | Post 12 — Midnight Report (Hyderabad) | Story piece, brand-asset candidate |
| 8 | Post 16 — Ask PrakritGPT (10 days in) | Data signal that production is working |
| 9 | Post 18 — Anchor 3 (Data drop) | Most-quotable launch numbers post of the month |
| 10 | Post 22 — Midnight Report (Indore) | Month-closer; carries cleanly into November |

Paid boosts:
- Post 3 (teaser): ₹3,000–5,000 over 72 hours.
- Post 8 (launch post): ₹15,000–20,000 over 72 hours (largest single boost of the 6 months).
- Post 18 (data drop): ₹5,000–8,000 over 48 hours.

---

## Metrics to track at end of Month 5

Launch month — Tier 1, 2, and 3 indicators all matter, but launch lens is sharper:

**Tier 1 — leading indicators (vs. Months 1–4 averages):**
- Dwell time on the launch-day post (target: beats Decoded baseline)
- Save rate on the data-drop single image (target: 10%+ of impressions — highest of the year)
- Substantive comments on the cutover Build Log (target: ≥20 with engineering depth — devtools / infra audience)
- Profile-visit-to-follower conversion (target: 6%+ during launch week)

**Tier 2 — launch outcome indicators:**
- New saved contacts on the production WhatsApp number (target: 1,500+ in first 14 days)
- OTP-verified linkings completed (target: 1,000+ in first 14 days)
- Inbound DMs to Shailesh from journalists, doctors, prospective partners (target: 25+ across the month)
- Brand page follower growth (target: +20% on Month 4 baseline)

**Tier 3 — business signals:**
- Message volume on the production number, week-over-week
- Repeat usage at 7d, 14d, 30d
- Press mentions citing the launch (target: 3+ tier-1 outlets)
- Multilingual conversation share (target: 30%+ non-English by end of month)

If the launch-day post underperforms the dwell-time target — root-cause within 48 hours; do not chase it with more launch content. Move to story-led posts.

If the data-drop single image saves are below 8% — the data isn't surprising enough. Strengthen the comparators (sandbox vs. production deltas, not just absolute numbers) before November's mid-month data post.

If the cutover Build Log doesn't earn substantive engineering comments — the WhatsApp-engineering audience may have aged out; reweight November toward voice and write-action build logs instead.

---

## What's next (preview of Month 6 — November: The Health Stack India Deserves)

November shifts from launch peak to vision and ecosystem. The anchor post becomes a Shailesh long-form retrospective — "6 months. X families. Y conversations. What we learned about building India's family health stack." Founder POV runs four times in November. The Health Stack pillar carries a partnerships carousel. Midnight Reports gets a year-closing edition. The Family CTO series gets a retrospective.

Month 6 file will be drafted once we've reviewed Month 5's launch metrics and locked any narrative pivots informed by the production data.
