from pathlib import Path
from telemetry_analytics.core import generate,process

def test_pipeline(tmp_path:Path)->None:
    src=tmp_path/"t.jsonl"; generate(src,100); result=process(src,tmp_path/"f.csv",tmp_path/"s.json"); assert result["samples"]==100; assert result["gap_count"]==0
