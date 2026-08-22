import argparse,json
from .core import generate,process

def main()->None:
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd",required=True); g=sub.add_parser("generate"); g.add_argument("path"); g.add_argument("--samples",type=int,default=1000); r=sub.add_parser("process"); r.add_argument("source"); r.add_argument("--csv",default="output/features.csv"); r.add_argument("--summary",default="output/summary.json"); a=p.parse_args()
    if a.cmd=="generate": generate(a.path,a.samples)
    else: print(json.dumps(process(a.source,a.csv,a.summary),indent=2))
