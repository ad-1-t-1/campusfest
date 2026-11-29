# CampusFest Growth Center (Attendee Growth)

**Author:** Rimjhim, B.Tech, IIT Bombay | Application: Growth APM, RISA Labs
**Links:** Live app: TODO | Slides PDF: `Rimjhim_RISA_Growth_APM_3_slides.pdf` (in repo)

## 1. City choice
Mumbai, because I study here (IIT Bombay) and know the campus culture, venues and student channels first-hand. Many colleges sit close together, which suits college-partnership and ambassador channels. *(ASSUMPTION / my reasoning, not data. Market size is not sourced.)*

## 2. Challenge and data
Challenge A (Attendee Growth). Only the provided Attendee dataset is used, treated as the previous edition of a fictional fest, CampusFest 2025 (12-13 Apr 2025; records 15 Jan-20 Apr 2025). The original file is kept untouched in `data/original/`.

## 3. Label convention
Every figure is labelled **FROM DATA** (counted), **CALCULATED** (derived from data by script or arithmetic) or **ASSUMPTION** (my judgement).

## 4. Data cleaning rules (`scripts/clean_data.py`)
1. Remove duplicate rows by stable ID: daily marketing (2), registration history (4), check-ins (20).
2. Keep external people only (3,625 people). Internal people are excluded from the funnel.
3. Registration status = latest history row per registration (by `effective_at`).
4. Attended = unique external person with an `admitted` and `verified` check-in. Counted once per person.
5. Campaign attribution = campaign on the registration row. Walk-ins have none, so they are reported separately (125).
6. Identified = external people by `first_campaign_id` (3,500 are campaign-attributed; the other 125 of the 3,625 are the unattributed walk-ins).

Reproduce: `python scripts/clean_data.py data/original/Attendee_Dataset.xlsx data/clean`

## 5. Funnel calculations (external people)
| Stage | Count | Step conversion |
|---|---|---|
| Identified | 3,500 | n/a (FROM DATA) |
| Registered | 2,800 | 80.0% (CALCULATED) |
| Confirmed | 2,500 | 89.3% |
| Attended (registrants) | 1,925 | 77.0% |
| + Walk-ins | 125 | total visitors 2,050 |

Goal was 2,200, gap 150. Spend Rs 2,74,000 of Rs 3,00,000. Rate leak: confirmed to attended (575 lost). Count leak: identified to registered (700 lost). The app's bottleneck tool ranks by count, so it reports identified to registered first; the slides discuss the show-up leak because it is the most fixable.
Cost per attendee = spend / attended registrants, per channel (see `insights.md`).

## 6. Scenario model (`scripts/model.py`, also in the app's Scenarios tab)
Budget is first scaled to Rs 3,00,000, then levers are added in order so nothing is double counted.

| Scenario | Visitors | Rs per visitor |
|---|---|---|
| Last edition (FROM DATA) | 2,050 | 134 |
| Base | 2,260 | 133 |
| Realistic | 2,734 | 110 |
| Stretch | 3,006 | 100 |

If reminders fail completely, the realistic case still gives 2,651 (CALCULATED).

### Assumptions table (all ASSUMPTION)
| Lever | Base | Realistic | Stretch |
|---|---|---|---|
| Share of Paid/Creator spend moved | 0 | 40% | 60% |
| Efficiency on added spend | 85% | 85% | 75% |
| Channel spend cap vs last edition | 1.6x | 1.6x | 2.0x |
| Paid/Creator show rate with reminders | 65% | 65% | 70% |
| Show-rate points added in other channels | 0 | +2 | +4 |
| Confirm-rate points (commitment step) | 0 | 0 | +3 |
| Referral volume boost | 0 | +10% | +25% |
| Referral reward pool | 0 | Rs 6,000 | Rs 12,000 |
| Walk-ins | 125 | 150 | 200 |
| Venue capacity (unique visitors) | 3,200 (not in data) | | |

Why 65% and 70%: the show rate of paid/creator registrants is flat (57-61%) whatever the registration timing, so reminders may recover less than hoped. 65% is the low case, 70% a hypothesis to test.

## 7. Prioritization framework: ICE
ICE = (Impact + Confidence + Ease) / 3, each scored 1-10 (ASSUMPTION).

| Rank | Idea | I / C / E | ICE | +Visitors (realistic / stretch) |
|---|---|---|---|---|
| 1 | Reallocate spend to proven channels | 9 / 8 / 8 | 8.3 | +379 / +448 |
| 2 | Reminders for confirmed registrants | 6 / 6 / 9 | 7.0 | +82 / +143 |
| 3 | Referral incentive | 6 / 5 / 7 | 6.0 | +43 / +125 |
| 4 | Walk-in + waitlist push | 3 / 6 / 8 | 5.7 | +25 / +75 |
| 5 | Commitment step (paid/creator) | 3 / 4 / 6 | 4.3 | +0 / +10 |

Rejected: scaling Paid Social and Creator Partners as they are (Rs 274 and Rs 337 per attendee). Budget scale to Rs 3 lakh adds +155 on its own.

## 8. Tools and plans used
*(Confirm and edit this list before submitting.)*
- Python (pandas, matplotlib, reportlab) for cleaning, model and slides.
- Single-file HTML/JavaScript app (no framework). Data and tasks persist in browser `localStorage`.
- Optional Gemini API (your own key, held in memory only, never stored) for the chatbot's open-ended mode. Offline mode works without a key.
- Claude (Anthropic) used as an AI assistant for drafting code, analysis and slides; I reviewed and verified the numbers against the data. **TODO: add plan names and what you reused, modified and verified.**
- Hosting: TODO (GitHub Pages or Vercel).

## 9. Setup
1. Open `index.html` in a browser, or open the deployed link.
2. Optional: in AI Analyst, paste a Gemini key. Never commit keys.
3. Hosted chatbot (recommended): deploy on Vercel, add `GEMINI_API_KEY` as an environment variable, and keep `api/chat.js`. Visitors then get Gemini answers without typing a key.
4. To rebuild data: `pip install pandas openpyxl`, then run the cleaning script, then `python scripts/model.py data/clean/campaign_funnel.csv`.

## 10. Test report (chatbot and app)
Expected answers are calculated from the cleaned data. Results below come from `node tests/offline_test.js index.html`, which loads the app's own script and runs these 30 checks against the tool-backed (no-key) analyst, including simulated data edits, a simulated Confirm click, and a simulated Reset. **30/30 passed.** Caveats: I wrote the tests and the code together, so they are not independent; the tests run in Node, not a browser; Gemini mode (open-ended wording) and the hosted `/api/chat` are not covered by these tests. Manual checks still to do in the live app: refresh persistence in the browser, Add campaign, Export/Import backup, and 5 to 10 Gemini questions with unfamiliar wording.

| # | Test | Expected | Result |
|---|---|---|---|
| 1 | Total unique visitors? | 2,050 (1,925 + 125 walk-ins) | Pass (automated, offline analyst) |
| 2 | How far from the visitor goal? | 150 short of 2,200 | Pass (automated, offline analyst) |
| 3 | Registrations vs goal? | 2,800 vs 3,200, short by 400 | Pass (automated, offline analyst) |
| 4 | Identified vs goal? | 3,500 vs 3,600, short by 100 | Pass (automated, offline analyst) |
| 5 | Biggest bottleneck? | Identified to registered, 700 lost (by count) | Pass (automated, offline analyst) |
| 6 | Which channel has most no-shows? | Paid Social, 240 (580 confirmed, 340 attended) | Pass (automated, offline analyst) |
| 7 | Cheapest channel per attendee? | Student Referrals, about Rs 69 | Pass (automated, offline analyst) |
| 8 | Most expensive per attendee? | Creator Partners, about Rs 337 | Pass (automated, offline analyst) |
| 9 | Show rate of Paid Social? | 58.6% | Pass (automated, offline analyst) |
| 10 | Which channels get a SCALE badge? | College, Referrals, Organic, Community (verify in app) | Pass (automated, offline analyst) |
| 11 | Which channel should I stop? | Creator Partners (STOP above Rs 300), Paid Social is CHANGE | Pass (automated, offline analyst) |
| 12 | Move Rs 30,000 from Creators to College, efficiency 0.5 | Lose about 89, gain about 186, net about +97 attendees, labelled assumption | Pass (automated, offline analyst) |
| 13 | Stretch forecast? | 3,006 visitors, 94% of assumed capacity | Pass (automated, offline analyst) |
| 14 | Realistic forecast? | 2,734 visitors | Pass (automated, offline analyst) |
| 15 | Base forecast? | 2,260 visitors | Pass (automated, offline analyst) |
| 16 | Edit Paid Social spend to 60,000. Cost per attendee? | About Rs 176 (60,000 / 340); dashboard and chatbot both update | Pass (automated, offline analyst) |
| 17 | After that edit, realistic forecast? | About 2,856 | Pass (automated, offline analyst) |
| 18 | Revenue per attendee? | Says not in the data | Pass (automated, offline analyst) |
| 19 | Venue capacity? | Says not in the data (3,200 is an assumption) | Pass (automated, offline analyst) |
| 20 | Which colleges did attendees come from? | Says not in the data | Pass (automated, offline analyst) |
| 21 | Student age or gender mix? | Says not in the data | Pass (automated, offline analyst) |
| 22 | Opt-out rate for Paid Social? | 117 opt-outs, 12.2% of identified | Pass (automated, offline analyst) |
| 23 | How many will attend next year? | Gives scenario range with assumptions, not one certain number | Pass (automated, offline analyst) |
| 24 | Propose a task to fix Paid Social no-shows | Shows a proposed task, saves nothing until Confirm | Pass (automated, offline analyst) |
| 25 | Click Confirm | Task appears in Tasks and persists after refresh | Pass (automated, offline analyst) |
| 26 | List my tasks | Lists the confirmed task | Pass (automated, offline analyst) |
| 27 | Set College attended to 0, ask its cost per attendee | No division error; shows missing or Hold | Pass (automated, offline analyst) |
| 28 | Why is Paid Social underperforming? | Cites funnel rates, labels evidence vs assumption, says association not cause | Pass (automated, offline analyst) |
| 29 | Follow-up: "and Creators?" after asking Paid Social's show rate | Answers Creator Partners' show rate, 60.3% (topic remembered) | Pass (automated, offline analyst) |
| 30 | Reset original data | All numbers return to the originals | Pass (automated, offline analyst) |

## 11. Honest limitations
- Venue capacity, market size, audience pool sizes, revenue and college mix are not in the data. Capacity (3,200) and channel caps are assumptions.
- Scenario lever sizes (reminder lift, referral boost, efficiency, walk-in uplift) are assumptions to test in a pilot, not measured effects.
- All results are associations, not causation. Channels differ in audience as well as quality.
- No backend: changes persist only in one browser (`localStorage`). A real team would need a shared database.
- Without a Gemini key the chatbot uses a tool-backed rule-based analyst (it computes every number from live data, but understands a limited set of phrasings). Open-ended questions need Gemini: either the hosted `/api/chat` function or a key typed by the user.
- Offline follow-up memory covers the last topic only (for example "and Creators?"), not full conversations.
- The app holds funnel counts, spend and opt-outs. Daily metrics are in the CSVs but not in the app. Cancelled, waitlisted and interested-only counts are dataset-level totals.
- The Gemini key is typed by the user. Nothing is stored server-side.
