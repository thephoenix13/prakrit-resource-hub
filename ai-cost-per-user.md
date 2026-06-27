# PrakritAI — Monthly AI Cost Per User

**Prepared:** June 27, 2026  
**Models priced:**
- Claude Sonnet 4.6 (`claude-sonnet-4-20250514`): $3.00/1M input · $15.00/1M output
- OpenAI gpt-4o-realtime-preview: $0.15/min audio in · $0.30/min audio out

---

## Usage Assumptions (Finalized)

### Patient Tiers

| Feature | Light (50%) | Regular (35%) | Power (15%) |
|---|---|---|---|
| Doc Analysis sessions/mo | 1 | 3 | 6 |
| AI Health Assistant sessions/mo | 2 | 5 | 12 |
| AI Health Assistant msgs/session | 3 | 5 | 8 |
| Multi-Report Comparator sessions/mo | 0 | 0.5 | 1 |
| Voice sessions/mo | 3 | 6 | 12 |
| Voice min/session | 4 | 6 | 8 |
| Prakrit GPT msgs/session | 9 | 9 | 9 |

### Doctor Tiers

| Feature | Occasional (60%) | Active (40%) |
|---|---|---|
| Doctor Insights generated/mo | 5 | 32 |

---

## Patient Tiers — Monthly Cost Breakdown

| Feature | Light | Regular | Power |
|---|---|---|---|
| Document Analysis | $0.04 | $0.16 | $0.38 |
| AI Health Assistant | $0.13 | $0.75 | $4.03 |
| Multi-Report Comparator | — | $0.08 | $0.20 |
| **Claude subtotal** | **$0.17** | **$0.98** | **$4.61** |
| **Voice Mode (OpenAI Realtime)** | **$2.70** | **$8.10** | **$21.60** |
| **TOTAL / month** | **$2.87** | **$9.08** | **$26.21** |

*Voice minutes: Light = 12 min (6 in / 6 out), Regular = 36 min (18/18), Power = 96 min (48/48)*

### Token Totals (Claude Sonnet)

| Tier | Input Tokens | Output Tokens | Claude Cost |
|---|---|---|---|
| Light | 32K | 4.8K | $0.17 |
| Regular | 195K | 26.5K | $0.98 |
| Power | 880K | 131K | $4.61 |

---

## Doctor Tiers — Monthly Cost Breakdown

| Tier | Insights/mo | Tokens (In / Out) | Cost/month |
|---|---|---|---|
| Occasional (60%) | 5 | 60K in / 10K out | **$0.33** |
| Active (40%) | 32 | 480K in / 80K out | **$2.64** |

*Doctor AI cost is Claude only — no voice component*

---

## Blended Averages

| User Type | Mix | Blended Cost/month |
|---|---|---|
| Avg Patient (50% Light / 35% Regular / 15% Power) | (0.50 × $2.87) + (0.35 × $9.08) + (0.15 × $26.21) | **$8.55** |
| Avg Doctor (60% Occasional / 40% Active) | (0.60 × $0.33) + (0.40 × $2.64) | **$1.25** |
| Prakrit GPT — anonymous session (one-time) | 9 msgs × ~2,600 in / ~600 out tokens | **$0.15** |

---

## Scale Projections (Patient AI Cost)

### With Voice (blended $8.55/user)

| Active Patients | Monthly AI Cost |
|---|---|
| 4,087 (current organic) | ~$34,900 |
| 10,000 | ~$85,500 |
| 55,000 (full pre-reg base) | ~$470,000 |

### Without Voice — Claude Only (blended $0.90/user)

| Active Patients | Monthly AI Cost |
|---|---|
| 4,087 (current organic) | ~$3,700 |
| 10,000 | ~$9,000 |
| 55,000 (full pre-reg base) | ~$49,500 |

---

## Critical Insight: Voice Dominates Cost

| Tier | Voice $ | Total $ | Voice % of Total |
|---|---|---|---|
| Light | $2.70 | $2.87 | **94%** |
| Regular | $8.10 | $9.08 | **89%** |
| Power | $21.60 | $26.21 | **82%** |

### Cost Without Voice (Claude only)

| Light | Regular | Power | Blended Patient |
|---|---|---|---|
| $0.17 | $0.98 | $4.61 | **$0.90** |

At $0.90/user/month (~₹77), the model is comfortably monetizable.  
At $8.55/user/month with voice (~₹727), voice must be gated or capped.

---

## Recommended Levers on Voice

Voice is priced at **$0.225/minute** (blended in + out). Three options:

1. **Usage cap** — 5 free voice minutes/month per user; overage gates to premium
2. **Tier gate** — Voice unlocked on Regular+ only (or as a Voice Add-on SKU)
3. **Session time limit** — Hard cap each session at 5–6 min via UX design

The Claude text costs are negligible by comparison — even a Power patient's $4.61/month in Claude usage is well within monetizable range at ₹199–499/month plan pricing.
