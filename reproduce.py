"""Offline paired counts from frozen, text-free labels. Run with python3 reproduce.py."""
import csv
import hashlib
from pathlib import Path
from statistics import mean

src = Path(__file__).with_name("pairs.csv")
if hashlib.sha256(src.read_bytes()).hexdigest() != "95a1fa5db97bff5e6560726fa787bf851e024ece80eee28bd7b0cc536ebc4cc2":
    raise ValueError("Unexpected pairs.csv digest")
with src.open(encoding="utf8", newline="") as stream:
    rows = list(csv.DictReader(stream))

def subset(data, field, value):
    return [r for r in data if r[field] == value]

def groups(data, field):
    result = {}
    for r in data:
        result.setdefault(r[field], []).append(r)
    return result

def paired(data, metric="score"):
    b = [int(r["base_"+metric]) for r in data]
    a = [int(r["author_"+metric]) for r in data]
    gain = sum(x < y for x, y in zip(b, a))
    loss = sum(x > y for x, y in zip(b, a))
    return len(data), sum(b), sum(a), gain, loss, gain-loss

api = subset(rows, "condition", "api")
print("n base author gain loss net")
for metric in ("score", "strict", "append", "first", "any", "single"):
    print(metric, *paired(api, metric))
for level, data in groups(api, "stratum").items():
    print("L"+level, *paired(data))
paths = groups(subset(api,"stratum","3"), "group")
for metric in ("score","single"):
    print("all steps", metric, len(paths), *[
        sum(all(r[arm+"_"+metric]=="1" for r in path) for path in paths.values())
        for arm in ("base","author")])
tools = groups(api, "tool")
largest = max(tools, key=lambda t:len(tools[t]))
rest = [r for r in api if r["tool"] != largest]
for metric in ("score","first","any","single"):
    print(largest, metric, *paired(tools[largest],metric))
    print("rest",metric,*paired(rest,metric))
    print("macro pp",round(100*mean(paired(v,metric)[-1]/len(v) for v in tools.values()),2))
for arm in ("base","author"):
    print(arm,"first hit with extras",sum(r[arm+"_first"]=="1" and int(r[arm+"_count"])>1 for r in api))
for metric in ("score","single"):
    gains = [r for r in api if r["base_"+metric]=="0" and r["author_"+metric]=="1" and r["base_first"]=="1"]
    print(metric,"gains with base first hit",len(gains),"same sequence",len(subset(gains,"same_calls","1")),
          "by tool",{k:len(v) for k,v in groups(gains,"tool").items()})
for mode in ("original","explicit"):
    for k,data in groups(subset(rows,"condition",mode),"stratum").items():
        print(mode,k,*paired(data))
        if k=="live_irrelevance":
            print("false calls",*[len(data)-x for x in paired(data)[1:3]])
        if k!="live_relevance":
            largest_group = max(groups(data,"group").values(),key=len)
            print("excluding largest",*paired([r for r in data if r["group"]!=largest_group[0]["group"]]))
print("tool | n | score | first | single")
for name, data in sorted(tools.items(), key=lambda kv:(-len(kv[1]),kv[0])):
    print("|",name,"|",len(data),"|",*(f"{b}→{a} |" for _,b,a,*_ in
          (paired(data,m) for m in ("score","first","single"))))
