# Prakrit AI for Pharmacies: Use-Case Brief (DRAFT v0.1)

Status: working draft. Items marked **[VERIFY]** are assumptions to confirm with real pharmacy owners before anything goes external.

## 1. Who this is for

| Segment | Examples | What they care about |
|---|---|---|
| **Private / retail pharmacies** | Independent chemists, small local chains | Repeat customers, refill revenue, fewer lost sales to apps and chains, trust with local families |
| **Generic pharmacies** | Jan Aushadhi Kendras (government scheme), private generic-medicine stores | Getting patients to accept generics, explaining "same salt, lower price", footfall, running with a thin margin and a small team |

The two share one core need (keep patients on their medicines and coming back) but differ in the pitch. See section 5.

## 2. The problem we address

1. **Refills lapse silently.** Chronic patients (BP, diabetes, thyroid) stop buying when they forget or feel better. The pharmacy never finds out.
2. **No continuity of customer prescriptions.** Pharmacists can read a prescription fine. The gap is what happens after: the pharmacy has no running history of what each customer was prescribed, what changed between visits, or what they bought elsewhere. Each visit starts from scratch.
3. **Customers are known by face, not by record.** Relationships live in the owner's memory and a paper register. They don't survive staff changes, and the pharmacy can't act on them at scale.
4. **Generic hesitation (generic pharmacies).** Patients and families distrust a cheaper salt-equivalent unless someone explains it.
5. **Pharmacies run on WhatsApp already.** Orders and "is it in stock?" messages happen there, but with no record and no follow-up. **[VERIFY]**

## 3. Use cases

### A. Refill and adherence reminders (strongest fit)
- The patient's medicine list lives in Prakrit. Prakrit already sends reminders and refill alerts a few days before a medicine runs out.
- With patient consent, the linked pharmacy gets a "due for refill this week" list.
- The pharmacy sends a one-tap WhatsApp nudge or holds the order ready.
- **Value:** more repeat sales for the pharmacy, better adherence for the patient.

### B. Prescription continuity (customer prescription history)
- Each new prescription, once captured, is added to the customer's running medicine history: what was prescribed, when, by whom, and what changed (new drug, dose change, stopped drug).
- The pharmacist sees the full picture at the counter, including prescriptions the customer got elsewhere, if the customer has shared them.
- The customer's history stays with them across pharmacies, but a linked pharmacy sees it only with consent.
- **Value:** pharmacist spots dose changes and gaps, the customer never has to re-explain their history, and the pharmacy builds a record it owns the relationship around.
- Note: reading the prescription is not the problem. Continuity is.

### C. Generic-substitution explainer (generic pharmacies, also private)
- For a branded prescription, show the same-salt generic option and its price difference, with a plain explanation of what "same salt" means.
- **Guardrail:** the pharmacist confirms the substitute. Prakrit informs, it does not decide. **[VERIFY]** the legal position on substitution and who may advise on it.
- **Value:** converts hesitant patients, helps Jan Aushadhi Kendras and generic chains.

### D. Chronic-care follow-up programme
- A pharmacy enrols its BP and diabetes regulars. Patients log readings on WhatsApp. The pharmacy sees who is out of range or has gone quiet.
- Overlaps with the government chronic-care pitch (BP and sugar tracking, WhatsApp follow-up).
- **Value:** the pharmacy becomes the local care touchpoint, not just a shop.

### E. Customer relationship building and maintenance
Detailed in section 4. In short: a consented customer profile, timely and useful contact, and a record that outlasts any one staff member.

## 4. Building and maintaining customer relationships

Goal: turn walk-in buyers into long-term regulars who trust the pharmacy for more than a transaction.

**Build (first contact to regular)**
- Enrol at the counter in under a minute: phone number, name, family members, consent to be contacted on WhatsApp.
- Welcome message on WhatsApp with the pharmacy's name, hours, and how to reach it.
- Optional: customer chooses this pharmacy as their "home pharmacy" in the app.

**Maintain (stay useful, not noisy)**
- Refill nudges before medicines run out (use case A).
- Check-ins after a new prescription or a dose change: "How are you finding the new medicine?"
- Chronic-care follow-ups (use case D) for regulars.
- Family view: one adult can manage parents' refills from one chat.
- Occasional health-adjacent notes (seasonal reminders, vaccine nudges) **only with opt-in**.

**Know (relationship memory)**
- Per-customer profile: medicines, last purchase, refill cadence, preferred language, family links, notes from the pharmacist.
- Lapsed-customer list: regulars who haven't come in for longer than their usual refill cycle, with a suggested message.
- Survives staff turnover because it lives in the system, not in someone's head.

**Measure**
- Repeat-purchase rate, refill-on-time rate, customers lapsed vs won back, active enrolled customers.

**Generic pharmacies:** add trust-building. A pharmacist's short, plain explanation of the generic, sent after the first substitution, is the relationship moment. **[VERIFY]**

**Guardrails:** consent per channel, easy opt-out, reminders over promotions, no sale or sharing of customer data. This must be consistent with the privacy policy.

## 5. What exists in the product vs what is missing

| Capability | Status |
|---|---|
| Medication lists, dose and schedule per family member | Exists |
| Reminders and refill alerts (consumer side) | Exists |
| WhatsApp channel (Prakrit GPT, `twilio-function/whatsapp.js`) | Exists |
| Document analysis (prescription capture) | Exists |
| 16 languages | Exists |
| Consent-based sharing with a doctor (`ShareWithDoctor`) | Exists. Pharmacy equivalent would be new |
| Pharmacy account type, role, and portal | **Missing** |
| Patient to pharmacy link and consent flow | **Missing** |
| Pharmacy refill-due dashboard | **Missing** |
| Customer profile, lapsed-customer list, relationship notes | **Missing** |
| Prescription history across visits and pharmacies | Partly exists (family medication list). Pharmacy view is new |
| Generic-equivalent and price lookup (needs a drug database) | **Missing**. Data source is the hard part |
| Pharmacy inventory or billing integration | **Missing**. Probably out of scope for v1 |

Rough read: use cases A and B need the least new build. E builds on A and B plus a customer profile. C depends on a drug and price data source. D builds on A.

## 6. Pitch angle per segment

- **Private pharmacy:** "Keep your regular customers on schedule. Know who is due for a refill before they go elsewhere." Lead with A, B and E (regulars and relationship).
- **Generic pharmacy / Jan Aushadhi:** "Help patients trust generics and stay on treatment." Lead with C, then A and E. For government-run Kendras the route likely runs through the existing government and public-health pitch.

## 7. Risks and constraints

- **Privacy and consent.** Our privacy policy says we do not share data with pharmaceutical companies. Pharmacy sharing must be patient-initiated, per pharmacy, and revocable. Pharmacies must not get a bulk view of unlinked patients. ABHA and DPDP positioning has to hold.
- **No marketing to patients on pharmacy behalf** without explicit opt-in. Reminders only, not promotions.
- **Clinical boundary.** Explanations support, not replace, the pharmacist and doctor. Same disclaimer as the rest of the product.
- **Substitution rules.** Legal and professional rules on who may substitute and advise vary. **[VERIFY]** before building C.
- **Pharmacy adoption.** Owners are busy and low-tech. Anything beyond WhatsApp-level effort will not get used.

## 8. Suggested pilot (draft)

- 5 to 10 pharmacies: a mix of private and generic, in one city (Pune is closest to the existing prospect work). **[VERIFY]**
- 60 to 90 days, free, mirroring the PCMC pilot shape.
- Scope: use cases A, B and E (basic version) only.
- Measure: customers enrolled, refill reminders sent, refills that followed within 7 days, repeat-purchase rate, lapsed customers won back.

## 9. Decisions made

- **Consent:** always required from the patient, in every case.
- **Entry points:** both. Customer-led (scans pharmacy QR or messages on WhatsApp, picks the pharmacy) and pharmacy-led (pharmacy enters the customer's number, customer approves on WhatsApp). Both must be easy.
- **Pricing:** free for pharmacies for now.
- **One-pager:** `Prakrit-Pharmacy-OnePager.html` and `.pdf` in this folder.

## 10. Open questions

1. First target: a local private chemist, a generic chain, or a Jan Aushadhi Kendra?
2. Is there a drug and price data source for generic equivalents?
3. Do you have a pharmacy contact to test these assumptions with?
4. User count on the one-pager is 247K+ (as in the PCMC one-pager). Other one-pagers say 237K+. Which is current?
