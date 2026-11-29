"""CampusFest scenario model. Usage: python scripts/model.py data/clean/campaign_funnel.csv Inputs FROM DATA: campaign_funnel.csv. Lever sizes = ASSUMPTION."""
import sys, pandas as pd, json
f=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else 'data/clean/campaign_funnel.csv').set_index('campaign_name')
f['cpi']=f.spend_inr/f.identified; f['reg']=f.registered/f.identified
f['conf']=f.confirmed/f.registered; f['show']=f.attended/f.confirmed
BAD=['Paid Social','Creator Partners']; GOOD=[c for c in f.index if c not in BAD]
BUD=300000; CAP_UP=1.6   # a channel's spend can grow at most +60% vs last edition (ASSUMPTION)
f['apr']=f.attended/f.spend_inr  # attendees per rupee

def alloc(shift, reserve, cap):
    s=f.spend_inr*BUD/f.spend_inr.sum()
    pool=s[BAD].sum()*shift+reserve*0  # moved from paid/creators
    s=s.copy(); s[BAD]*=1-shift
    room=(f.spend_inr*cap-s).clip(lower=0)[GOOD]
    w=f.apr[GOOD].copy(); add=pd.Series(0.0,index=GOOD); rem=pool-reserve
    for _ in range(10):
        share=w*(room-add>1e-6)
        if share.sum()==0: break
        a=(rem*share/share.sum()).clip(upper=room-add); add+=a; rem-=a.sum()
        if rem<1: break
    s[GOOD]+=add; s['Paid Social']+=rem*0  # leftover (if any) returns to paid
    leftover=pool-reserve-add.sum(); s['Paid Social']+=max(leftover,0)
    return s

def run(p):
    s=alloc(p['shift'],p['reward'],p['cap'])
    ident=f.identified.astype(float).copy()
    d=s-f.spend_inr
    for c in f.index:
        ident[c]+= d[c]/f.cpi[c]*(p['eff'] if d[c]>0 else 1.0)
    ident['Student Referrals']*=1+p['ref_boost']
    reg=f.reg.copy(); conf=f.conf.copy(); show=f.show.copy()
    for c in BAD: show[c]=max(show[c],p['show_bad']); conf[c]=min(conf[c]+p['gate'],.95)
    for c in GOOD: show[c]=min(show[c]+p['show_good'],.95)
    att=ident*reg*conf*show
    return att.sum()+p['walk'], ident.sum(), (ident*reg).sum(), (ident*reg*conf).sum(), att.sum(), s

P0=dict(cap=1.6,shift=0,reward=0,eff=.85,ref_boost=0,show_bad=0,gate=0,show_good=0,walk=125)
REAL=dict(P0,shift=.40,reward=6000,ref_boost=.10,show_bad=.65,gate=0,show_good=.02,walk=150)
STR =dict(P0,shift=.60,reward=12000,ref_boost=.25,show_bad=.70,gate=.03,show_good=.04,walk=200,eff=.75,cap=2.0)
def seq(P):
    steps=[('Last edition',2050)]
    p=dict(P0); steps.append(('Scale budget to Rs 3 lakh',run(p)[0]))
    p['shift']=P['shift']; p['cap']=P['cap']; p['eff']=P['eff']; p['reward']=P['reward']; steps.append(('Reallocate spend',run(p)[0]))
    p['show_bad']=P['show_bad']; p['show_good']=P['show_good']; steps.append(('Reminders + show-up nudges',run(p)[0]))
    p['gate']=P['gate']; steps.append(('Commitment step (paid/creator)',run(p)[0]))
    p['ref_boost']=P['ref_boost']; steps.append(('Referral incentive',run(p)[0]))
    p['walk']=P['walk']; steps.append(('Walk-in + waitlist push',run(p)[0]))
    out=[];prev=0
    for i,(n,v) in enumerate(steps): out.append((n,round(v),round(v)-round(prev) if i else None)); prev=v
    return out
res={}
for k,P in [('base',dict(P0,show_bad=.65)),('realistic',REAL),('stretch',STR)]:
    t,i,r,c,a,s=run(P); res[k]=dict(visitors=round(t),identified=round(i),registered=round(r),confirmed=round(c),attended_reg=round(a),walkins=P['walk'],cost_per_visitor=round(BUD/t),spend={x:round(v) for x,v in s.items()})
    print(k,{x:v for x,v in res[k].items() if x!='spend'}); print('  ',res[k]['spend'])
# downside: reallocation only, reminders fail
t=run(dict(REAL,show_bad=0,show_good=0,gate=0))[0]; res['downside_no_nudges']=round(t); print('realistic with nudges failing:',round(t))
res['seq_real']=seq(REAL); res['seq_stretch']=seq(STR)
for k in ['seq_real','seq_stretch']: print(k,res[k])
json.dump(res,open('scenarios.json','w'),indent=1)
