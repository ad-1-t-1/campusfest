"""Reproducible cleaning + funnel build for CampusFest (Challenge A).
Usage: python scripts/clean_data.py data/original/Attendee_Dataset.xlsx data/clean
Rules (from the dataset Read me): dedupe by stable ID; external people only;
registration status = latest history row; attended = unique external person with admitted+verified check-in.
Attribution: campaign on the registration row (walk-ins have none). Association, not causation."""
import sys, json, warnings
import pandas as pd
warnings.filterwarnings("ignore")
src, out = sys.argv[1], sys.argv[2]
x = pd.read_excel(src, sheet_name=None)
dm, pp, rg = x["Daily Marketing"], x["People"], x["Registrations"]
rh, ck, li, tg, cp = x["Registration History"], x["Check-ins"], x["Interest and Engagement"], x["Targets"], x["Campaigns"]
removed = {"daily_dupes": int(dm.duplicated("activity_id").sum()), "history_dupes": int(rh.duplicated("history_id").sum()),
           "checkin_dupes": int(ck.duplicated("event_id").sum())}
dm, rh, ck = dm.drop_duplicates("activity_id"), rh.drop_duplicates("history_id"), ck.drop_duplicates("event_id")
ext = set(pp[pp.person_type == "external"].person_id)
rg = rg[rg.person_id.isin(ext)]
last = rh.sort_values("effective_at").groupby("registration_id").tail(1)
last = last[last.registration_id.isin(rg.registration_id)][["registration_id", "status"]]
reg = rg.merge(last, on="registration_id")
att = set(ck[(ck.result == "admitted") & (ck.verification == "verified") & ck.person_id.isin(ext)].person_id)
reg["attended"] = reg.person_id.isin(att)
names = cp.set_index("campaign_id").campaign_name
f = reg.groupby("campaign_id").agg(registered=("person_id", "nunique"), confirmed=("status", lambda s: int((s == "confirmed").sum())), attended=("attended", "sum"))
f["identified"] = pp[pp.person_type == "external"].groupby("first_campaign_id").person_id.nunique()
f["spend_inr"] = dm.groupby("campaign_id").marketing_spend_inr.sum()
opt = li[li.event_type == "opted_out"].groupby("campaign_id").person_id.nunique()
f["opted_out"] = opt
f.insert(0, "campaign_name", names)
f = f.reset_index()[["campaign_id", "campaign_name", "identified", "registered", "confirmed", "attended", "spend_inr", "opted_out"]]
f.to_csv(f"{out}/campaign_funnel.csv", index=False)
d = dm[["campaign_name", "activity_date", "impressions", "clicks", "reported_reach", "landing_page_sessions", "registration_starts", "marketing_spend_inr"]].rename(columns={"activity_date": "date", "marketing_spend_inr": "spend_inr"})
d.to_csv(f"{out}/daily_metrics.csv", index=False)
t = tg.rename(columns={"target_version": "version", "identified_external_people_goal": "identified", "registration_goal": "registrations", "unique_external_visitors_goal": "visitors", "marketing_budget_inr": "budget_inr"})[["version", "effective_at", "identified", "registrations", "visitors", "budget_inr"]]
t.to_csv(f"{out}/targets.csv", index=False)
reg[["registration_id", "person_id", "campaign_id", "registered_at", "status", "attended"]].to_csv(f"{out}/registrations_clean.csv", index=False)
summary = {"removed_duplicates": removed, "external_people": len(ext), "external_registrations": len(reg),
           "attended_unique": len(att), "attended_registrants": int(reg.attended.sum()), "walk_ins": len(att - set(reg.person_id)),
           "total_spend_inr": int(dm.marketing_spend_inr.sum())}
json.dump(summary, open(f"{out}/summary.json", "w"), indent=2)
print(json.dumps(summary, indent=2))
