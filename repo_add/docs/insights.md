# Insights (CampusFest 2025 attendee data)

Labels: **FROM DATA** = counted directly; **CALCULATED** = derived by `scripts/clean_data.py` or simple arithmetic on those counts; **ASSUMPTION** = my judgement.
All results are associations, not causation. Reproduce with `python scripts/clean_data.py data/original/Attendee_Dataset.xlsx data/clean`.

## 1. Funnel (external people only)
| Stage | Count | Step conversion |
|---|---|---|
| Identified (campaign-attributed) | 3,500 | n/a (FROM DATA) |
| Registered | 2,800 | 80.0% (CALCULATED) |
| Confirmed | 2,500 | 89.3% (CALCULATED) |
| Attended (registrants) | 1,925 | 77.0% (CALCULATED) |
| + Walk-ins (no registration) | 125 | total unique visitors 2,050 |

Goal was 2,200 visitors, so the gap is 150 (CALCULATED). Spend Rs 2,74,000 of Rs 3,00,000 (FROM DATA).
**Biggest rate leak: confirmed -> attended (23% lost, 575 people).** Largest count leak after that: identified -> registered (700).

## 2. Channels (CALCULATED)
| Campaign | Reg % | Confirm % | Show % | Cost / registration | Cost / attendee |
|---|---|---|---|---|---|
| College Partnerships | 90.0 | 93.3 | 91.7 | Rs 69 | Rs 81 |
| Student Referrals | 85.4 | 91.4 | 85.9 | Rs 54 | Rs 69 |
| Organic Search | 86.2 | 90.0 | 86.7 | Rs 56 | Rs 72 |
| Community Groups | 80.0 | 92.5 | 89.2 | Rs 80 | Rs 97 |
| Campus Ambassadors | 86.7 | 92.3 | 81.2 | Rs 81 | Rs 108 |
| Paid Social | 70.8 | 85.3 | 58.6 | Rs 137 | Rs 274 |
| Creator Partners | 71.4 | 82.9 | 60.3 | Rs 169 | Rs 337 |

- Paid Social + Creators lose at every step (registration, confirmation and show), not only at show-up.
- Paid + Creators hold 870 confirmed, 515 attended, so 355 of the 575 no-shows (62%).
- Show-rate 95% ranges (Wilson): Paid 54.6-62.6%, Creators 54.6-65.8%; all other channels 77.5-93.9%. The two groups do not overlap.
- Opt-outs per identified person: Paid 12.2%, Creators 8.8%, others 3.0-4.0%.
- Cancelled share of registrations: Creators 10.3%, Paid 8.8%, College 4.0%.

## 3. Timing finding that challenges my own assumption
Show rate of confirmed registrants by days between registration and event (CALCULATED):
| Registered | All channels | Paid + Creators only |
|---|---|---|
| 0-7 days before | 81.0% | 56.9% |
| 8-21 days | 79.9% | 60.4% |
| 22-45 days | 78.0% | 60.6% |
| 46+ days | 72.7% | 58.2% |

Overall, early registrants show up less (decay with time). But inside Paid + Creators the show rate is flat at about 57-61% whatever the timing. So their low show rate looks like a lead-quality / intent problem rather than only forgetting.
**Implication (ASSUMPTION-level judgement):** reminders (Idea 1) may recover less than the assumed 59% -> 70%. Treat 70% as a hypothesis to test in a pilot, and keep the 65% low case.

## 4. Other facts
- Spend was 90.6% complete by 31 March (CALCULATED); Rs 26,000 unspent.
- Only confirmed people attended. Cancelled (183), waitlisted (88) and interested-only (29) had zero attendance (FROM DATA).
- Not in the data: venue capacity, market size, revenue per attendee, tool costs, college/age breakdown.
