"""Evidence-bound calibration; advisory only."""
import argparse,hashlib,json,math,time,re
from pathlib import Path
def sha(text):return hashlib.sha256(text.encode("utf-8")).hexdigest()
def bound(obj):
    return isinstance(obj,dict) and isinstance(obj.get("evidence"),str) and len(obj["evidence"])<=65536 and obj.get("sha256")==sha(obj["evidence"])
def number(v):return type(v) in (int,float) and math.isfinite(v)
def score_case(f,r,now):
    if not bound(f):return "INVALID",None
    p=f.get("probability");start=f.get("recorded_at");end=f.get("deadline")
    if not all(number(v) for v in (p,start,end)) or not 0<=p<=1 or not start<end or start>now:return "INVALID",None
    if r is None:return ("PENDING" if now<=end else "OVERDUE_UNKNOWN"),None
    if not bound(r) or r["sha256"]==f["sha256"] or type(r.get("outcome")) is not bool:return "INVALID",None
    obs=r.get("observed_at");recorded=r.get("recorded_at")
    if not all(number(v) for v in (obs,recorded)) or not start<obs<=recorded<=now:return "INVALID",None
    if obs>end:return "RECORDED_LATE",None
    return "RECORDED_ON_TIME",(p-int(r["outcome"]))**2
def review(cases,now):
    if not isinstance(cases,list) or len(cases)>10000:raise ValueError("expected bounded case array")
    seen=set();rows=[];scores=[]
    for c in cases:
        if not isinstance(c,dict):raise ValueError("invalid case")
        ident=c.get("id")
        if not isinstance(ident,str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}",ident) or ident in seen:raise ValueError("invalid or duplicate id")
        seen.add(ident);status,value=score_case(c.get("forecast"),c.get("result"),now)
        rows.append({"id":ident,"status":status,"score":value})
        if value is not None:scores.append(value)
    return {"cases":rows,"scored":len(scores),"brier_score":sum(scores)/len(scores) if scores else None,"sample_scope":"DESCRIPTIVE_ONLY","automatic_actions":False}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("cases",type=Path);p.add_argument("--now",type=float);a=p.parse_args()
    try:
        with a.cases.open("rb") as f:raw=f.read(4194305)
        if len(raw)>4194304:raise ValueError("input too large")
        now=time.time() if a.now is None else a.now
        if not number(now):raise ValueError("clock")
        result=review(json.loads(raw),now)
    except (OSError,ValueError,TypeError):
        print(json.dumps({"status":"INVALID_INPUT","automatic_actions":False}));return 3
    print(json.dumps(result,indent=2));return 2 if any(c["status"]=="INVALID" for c in result["cases"]) else 0
if __name__=="__main__":raise SystemExit(main())
