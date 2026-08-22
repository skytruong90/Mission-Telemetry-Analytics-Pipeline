from __future__ import annotations
import csv,json,math,statistics
from pathlib import Path
from typing import Any
REQUIRED={"seq","t","vn_mps","ve_mps","vz_mps","altitude_m","health"}

def process(source:str|Path,csv_out:str|Path,summary_out:str|Path)->dict[str,Any]:
    features=[]; gaps=[]; previous=None
    for line_no,line in enumerate(Path(source).read_text().splitlines(),1):
        if not line.strip(): continue
        row=json.loads(line); missing=REQUIRED-set(row)
        if missing: raise ValueError(f"line {line_no} missing {sorted(missing)}")
        if previous is not None:
            if int(row["seq"])!=int(previous["seq"])+1: gaps.append({"type":"sequence","at":row["seq"]})
            if float(row["t"])<=float(previous["t"]): raise ValueError("time not strictly increasing")
            dt=float(row["t"])-float(previous["t"]); climb=(float(row["altitude_m"])-float(previous["altitude_m"]))/dt
            if dt>0.25: gaps.append({"type":"time","at":row["t"],"dt":dt})
        else: climb=0.0
        speed=math.sqrt(sum(float(row[k])**2 for k in ("vn_mps","ve_mps","vz_mps"))); energy=9.80665*float(row["altitude_m"])+0.5*speed**2
        features.append({"seq":row["seq"],"t":row["t"],"speed_mps":speed,"climb_rate_mps":climb,"specific_energy":energy,"health":row["health"]}); previous=row
    out=Path(csv_out); out.parent.mkdir(parents=True,exist_ok=True)
    if features:
        with out.open("w",newline="") as h: w=csv.DictWriter(h,fieldnames=list(features[0])); w.writeheader(); w.writerows(features)
    speeds=[f["speed_mps"] for f in features]; summary={"samples":len(features),"gaps":gaps,"gap_count":len(gaps),"mean_speed_mps":statistics.fmean(speeds) if speeds else 0.0,"max_speed_mps":max(speeds) if speeds else 0.0,"degraded_samples":sum(f["health"]!="nominal" for f in features)}
    target=Path(summary_out); target.parent.mkdir(parents=True,exist_ok=True); target.write_text(json.dumps(summary,indent=2)); return summary

def generate(path:str|Path,samples:int=1000)->None:
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("w") as h:
        for i in range(samples):
            t=round(i*0.1,3); h.write(json.dumps({"seq":i,"t":t,"vn_mps":120-0.01*i,"ve_mps":2*math.sin(i/100),"vz_mps":1.5,"altitude_m":1000+1.5*t,"health":"nominal"})+"\n")
