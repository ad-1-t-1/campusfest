# CampusFest Growth Center (Attendee Growth)

**Author:** Rimjhim, B.Tech, IIT Bombay | Application: Growth APM, RISA Labs
**Links (to fill in):** Live app: TODO | Slides PDF: TODO

## 1. City choice
I chose Mumbai because I study here (IIT Bombay), so I know the campus culture, venues and student channels first-hand. It also has many colleges close together, which suits college-club and ambassador channels. *(ASSUMPTION / my reasoning, not data. Market size is still to be sourced.)*

## 2. Challenge and data
Challenge A (Attendee Growth). Only the provided Attendee dataset is used. It is treated as the previous edition of a fictional fest, CampusFest 2025 (12-13 Apr 2025; records 15 Jan-20 Apr 2025). The original file is kept untouched in `data/original/`.

## 3. Label convention
Every figure is labelled FROM DATA, CALCULATED or ASSUMPTION.

## 4. Sections to complete (status: planned)
- [ ] Data cleaning rules and definitions
- [ ] Funnel calculations
- [ ] Assumptions table
- [ ] Prioritization framework (ICE)
- [ ] Tools and plans used
- [ ] Setup instructions
- [ ] Test report (30 questions, real pass/fail)
- [ ] Honest limitations

## Setup (planned)
Copy `.env.example` to `.env`. Store the Gemini key only as a Supabase Edge Function secret. Never commit keys.
