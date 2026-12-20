# Prakrit AI for Pharmacies: Pilot Plan (DRAFT v0.1)

Companion to `Pharmacy-Use-Case-Brief.md` and `Prakrit-Pharmacy-OnePager`.
Items marked **[CONFIRM]** are proposed numbers or assumptions for you to approve. Sections marked **INTERNAL** are not for pharmacy partners.

---

## 1. Summary

A free, 60 to 90 day pilot with 5 to 10 pharmacies (a mix of private and generic) in one city. Pharmacies enrol their regular customers, with each customer's consent, from either side (customer scans a QR code, or the pharmacy adds the customer's number). Prakrit then gives the pharmacy a running prescription history, refill-due reminders over WhatsApp, and a view of who has gone quiet. At the end we review the results together and decide on next steps.

## 2. Objectives

**Primary**
1. **Prove continuity works.** Show that a pharmacy with a running prescription history per customer serves them better (spots dose changes, never starts from scratch).
2. **Improve refill follow-through.** Show that timely WhatsApp reminders bring regulars back on time.
3. **Prove consent-first enrolment is easy.** A customer can join in under a minute from either entry point, and a pharmacy can enrol one in about two minutes.

**Secondary**
4. Show that a pharmacy can see and win back lapsed regulars.
5. Learn what generic pharmacies (including Jan Aushadhi Kendras) need that private ones don't, especially around generic explanations.
6. Collect pharmacist feedback to decide product scope and pricing.

## 3. Scope

### In scope
| # | Capability | Notes |
|---|---|---|
| 1 | Customer enrolment, **customer-led** | Customer scans the QR code (opens prakrit.ai for now) and picks the pharmacy |
| 2 | Customer enrolment, **pharmacy-led** | Pharmacy enters the customer's number, customer approves on WhatsApp |
| 3 | **Consent** | Per customer, per pharmacy. Choose what to share. Withdraw any time |
| 4 | **Prescription history** | Running medicine history per customer, changes in drug or dose flagged |
| 5 | **Refill-due list** | Who is due this week |
| 6 | **WhatsApp reminders** | Refill nudges and a check-in after a new prescription or dose change, in the customer's language. No promotions |
| 7 | **Customer profile and lapsed list** | Family links, refill pattern, language, pharmacist notes. Regulars past their usual refill cycle |
| 8 | **Chronic-care follow-up (light)** | Regulars with BP or sugar can log readings over WhatsApp. Pharmacy sees who has gone quiet **[CONFIRM: include in v1 or hold]** |
| 9 | **Generic explainer (light)** | Plain-language "same salt" explanation, pharmacist confirms every substitute. Generic pharmacies first **[CONFIRM: depends on a drug and price data source]** |
| 10 | **Physical collateral** | Customer info cards and a desk plaque per pharmacy (see section 7) |
| 11 | **Onboarding and support** | Setup, counter training, a named contact, weekly check-in |

### Out of scope
- Inventory, billing, or point-of-sale integration
- Online ordering, delivery, or payments
- Any promotion, advertising, or sale of customer data
- Prescription fulfilment decisions, clinical advice, or substitution decisions (the pharmacist decides)
- Integration with government systems beyond what the app already does (ABHA as already supported)
- Bulk upload of customers who have not consented

## 4. Participants

**Target:** 5 to 10 pharmacies in one city. Pune is the closest to existing prospect work **[CONFIRM city]**.

**Mix:** at least 2 private independents, 2 generic (private generic stores or Jan Aushadhi Kendras), and the rest as available.

**Selection criteria for a pharmacy**
- Owner or pharmacist willing to be the pilot contact and attend a weekly 15-minute check-in
- At least 50 regular customers with chronic medicines (BP, diabetes, thyroid and similar) **[CONFIRM threshold]**
- Uses WhatsApp for business already
- Agrees to the consent-first rules in section 9

**Customers:** regulars the pharmacy already knows, starting with chronic-medicine customers and their families.

## 5. How it works

**Customer-led entry**
1. Customer scans the QR code on the card or desk plaque. For now it opens prakrit.ai. Later it can open a pharmacy-specific link.
2. Customer confirms the pharmacy and approves sharing.
3. Customer adds or uploads their current prescription (or the pharmacy does it at the counter with the customer present).

**Pharmacy-led entry**
1. Pharmacist enters the customer's mobile number at the counter.
2. Customer receives a WhatsApp message naming the pharmacy and asking for approval.
3. Customer approves, or declines. Nothing is shared until they approve.

**After enrolment**
- Prescription history builds with each new prescription.
- A refill-due list is ready for the pharmacy each week, and the customer gets a WhatsApp reminder.
- The pharmacy sees regulars who have gone past their usual cycle and can send a suggested message.

## 6. Deliverables

### Prakrit delivers
| Deliverable | When |
|---|---|
| Pharmacy account and access for each participating pharmacy | Before go-live |
| Customer-led and pharmacy-led enrolment, both with consent | Before go-live |
| Prescription history, refill-due list, WhatsApp reminders, lapsed-customer list | Before go-live |
| Customer info cards: 100 per pharmacy, with the pharmacy's QR code | Before go-live |
| Desk plaque: 1 per pharmacy, with the pharmacy's QR code | Before go-live |
| Counter training (30 minutes) and a one-page quick guide | Week 1 |
| Named support contact, weekly 15-minute check-in | Throughout |
| Weekly summary per pharmacy (see section 8) | Weekly |
| Mid-pilot review | About day 45 |
| Final results report and recommendation | End of pilot |

### Pharmacy commits to
- Name a pilot contact and join the weekly check-in
- Display the plaque on the counter and hand out cards to regulars
- Enrol customers with their consent, from either entry point
- Share honest feedback, including what did not work
- Follow the consent rules (section 9)

## 7. Physical collateral (per pharmacy)

| Item | Quantity | Spec |
|---|---|---|
| Customer info card | 100 | Visiting-card size 90 x 54 mm, front and back, QR code that opens prakrit.ai |
| Desk plaque | 1 | 4 x 6 in (102 x 152 mm), portrait, for an acrylic stand, QR code that opens prakrit.ai |

Files are produced by `docs/B2B/Pharmacy/pharmacy-collateral/make_collateral.py`. Print-ready PDFs are generated per pharmacy with the pharmacy's name. For now the QR opens https://prakrit.ai for every pharmacy. When a pharmacy-specific link exists, pass it with `--url`. Reorder when cards run low.

## 8. Success metrics

Measured per pharmacy and in total. Targets are **proposed [CONFIRM]**.

| Metric | How measured | Proposed target |
|---|---|---|
| Customers enrolled (with consent) | Count of approved enrolments | 50 or more per pharmacy by day 45 |
| Enrolment time at the counter | Pharmacist time check on a sample | Under 2 minutes |
| Customer join time (self-serve) | Scan to approval | Under 1 minute |
| Refills within 7 days of a reminder | Refill logged after reminder / reminders sent | 30% or more |
| On-time refill rate | Refills on or before due date / refills due | Improvement over the pharmacy's starting baseline |
| Lapsed customers won back | Lapsed customers who refilled after outreach | At least 1 in 5 contacted |
| Opt-out rate | Customers who withdraw consent | Under 5% |
| Pharmacist satisfaction | End-of-pilot short survey | 4 out of 5 or better |
| Would continue after the pilot | Yes or no, and at what price | Majority yes |

**Baselines:** collect each pharmacy's starting numbers in week 1 (regulars, rough refill pattern, lapsed regulars), so results compare against something real.

**Weekly summary (per pharmacy):** customers enrolled, reminders sent, refills that followed, lapsed customers contacted and returned, opt-outs. No personal data in reports shared outside the pharmacy.

## 9. Consent and data protection

- **Consent from the customer is required in every case**, whichever side starts.
- Consent is per customer and per pharmacy. The customer chooses what to share and can withdraw at any time.
- Pharmacies see only customers who have approved. There is no bulk view of unlinked people.
- No promotional messages. Reminders and check-ins only.
- No sale or sharing of customer data. This matches the privacy policy.
- Clinical boundary: Prakrit supports pharmacists and does not replace professional medical advice. The pharmacist confirms every substitute.
- Customers can ask for their data to be deleted at the end of the pilot **[CONFIRM retention rule]**.
- Review DPDP obligations with whoever advises on compliance before go-live. **[CONFIRM]**

## 10. Timeline (90-day version)

| Weeks | Phase | What happens |
|---|---|---|
| Before week 0 | Select | Shortlist and sign up 5 to 10 pharmacies. Agree the scope in this document |
| 0 to 2 | **Setup** | Create accounts, produce and deliver cards and plaque, train the pharmacy team, collect baselines |
| 3 to 6 | **Enrol and run** | Hand out cards, enrol customers, first reminders go out. Weekly check-ins |
| About 7 | **Mid-pilot review** (about day 45) | Look at enrolment and early refill results. Fix problems. Decide on any scope change |
| 7 to 11 | **Run and refine** | Chronic-care follow-up and win-back outreach. Pharmacist feedback gathered |
| 12 to 13 | **Review** | Final numbers, pharmacist survey, results report, recommendation |

**60-day version:** compress "run and refine" to 2 weeks and hold the mid-pilot review at about day 30. Enrolment targets drop to 30 or more per pharmacy.

## 11. Roles and responsibilities

| Role | Who | Does |
|---|---|---|
| Pilot lead (Prakrit) | **[CONFIRM name]** | Owns the plan, the weekly check-ins, and the final report |
| Support contact (Prakrit) | **[CONFIRM name]** | Day-to-day questions from pharmacies |
| Product and engineering | Prakrit team | Builds and fixes what the pilot needs |
| Pilot contact (each pharmacy) | Owner or pharmacist | Enrols customers, displays collateral, joins weekly check-in |
| Customers | Regulars | Choose to join, approve sharing, can leave any time |

## 12. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Pharmacy is too busy to enrol customers | Keep enrolment under 2 minutes. Let customers self-enrol with the QR. Visit in week 1 |
| Customers distrust sharing their data | Pharmacy-named consent message, clear opt-out, "no promotions" printed on the card |
| Low customer adoption of WhatsApp reminders | Reminders in the customer's language. Offer a family member as the contact |
| Pharmacists worry we compete with them or replace them | Position as a tool for the pharmacist. Pharmacist confirms substitutes. Pharmacy owns the relationship |
| Generic equivalents need a data source we do not have | Hold use case 9 until a source is confirmed. Launch with the rest |
| Substitution or advice rules are unclear | Check the rules before offering use case 9. Pharmacist always decides |
| Pilot product is not ready | See section 13 for the manual fallback |
| Results are too small to judge | Set baselines in week 1. Enrol at least 50 customers per pharmacy |

## 13. Product readiness (INTERNAL)

**Already in the app:** medication lists, refill alerts, WhatsApp channel, document analysis, 16 languages, consent-based sharing with doctors (a pharmacy equivalent is new).

**To build for the pilot (minimum):**
1. Pharmacy role and a simple pharmacy view
2. Patient to pharmacy link, with consent, from both entry points
3. A pharmacy-specific link (for example prakrit.ai/p/<code>) so the QR can connect a customer to the right pharmacy. Until then the QR opens prakrit.ai and the pharmacy-led entry carries the link
4. Pharmacy refill-due list and lapsed list
5. Reminder and check-in messages sent under the pharmacy's name, with opt-out

**Manual fallback if the build is late:** Prakrit's team keeps a shared sheet per pharmacy (with consent), sends reminders from the existing WhatsApp number, and gives the pharmacy a weekly refill-due list. This proves value before the full build exists.

Follow `AGENTS.md`: any function that touches personal data verifies the caller via `_shared/auth.ts`, and pharmacy access must be checked in code, not left to row security.

## 14. Cost

- **To pharmacies:** free. No contract.
- **To Prakrit (INTERNAL):** printing (100 cards and 1 plaque per pharmacy), WhatsApp messaging costs, team time. **[CONFIRM budget and per-pharmacy print cost]**

## 15. After the pilot

- **Review meeting:** present the numbers and pharmacist feedback.
- **Options:** continue as is, move to a paid plan, expand to more pharmacies, or stop.
- **Pricing:** to be decided during the pilot, using the pharmacist's answer to "would you continue, and at what price". **[CONFIRM]**
- **Data:** each customer's data stays with the customer. The pharmacy keeps access only while the customer's consent holds.

## 16. Pilot readiness checklist

- [ ] Scope in this document approved
- [ ] City and pharmacies selected (5 to 10, private and generic mix)
- [ ] Pilot lead and support contact named
- [ ] Build (or manual fallback) ready
- [ ] Consent flow tested end to end, both entry points
- [ ] Cards and plaque generated and printed for each pharmacy
- [ ] Baselines collected in week 1
- [ ] Weekly summary format ready
- [ ] Privacy and DPDP check done

## 17. Open decisions

1. City and first pharmacies.
2. Include chronic-care follow-up and the generic explainer in v1, or hold them.
3. Drug and price data source for generic equivalents.
4. Final targets in section 8.
5. Data retention rule after the pilot.
6. The pharmacy-specific link for the QR. For now the QR opens prakrit.ai.
