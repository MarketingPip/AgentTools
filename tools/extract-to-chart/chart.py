#!/usr/bin/env python3
"""Offline chart from a saved, reviewed BLS CPI Table 1 HTML file."""
import argparse, csv, hashlib, json, re
from decimal import Decimal
from pathlib import Path
from lxml import html
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SOURCE="https://www.bls.gov/news.release/cpi.t01.htm"
SELECTED=("All items","Food","Energy","All items less food and energy","Used cars and trucks")
def sha(b): return hashlib.sha256(b).hexdigest()
def clean(s): return " ".join(s.split())
def extract(payload):
    if not 0<len(payload)<=2_000_000: raise ValueError("unexpected input size")
    doc=html.fromstring(payload,parser=html.HTMLParser(no_network=True))
    t=doc.xpath('//table[@id="cpipress1"]')
    if len(t)!=1: raise ValueError("expected exactly one BLS Table 1")
    t=t[0]
    cols=[h for h in t.xpath("./thead/tr/th") if clean(h.text_content())=="Unadjusted percent change"]
    if len(cols)!=1 or not cols[0].get("id"): raise ValueError("unadjusted change column not found")
    parent=cols[0].get("id")
    matches=[]
    for h in t.xpath("./thead/tr/th[@headers=$p]",p=parent):
        text=re.sub(r"\s+", "",h.text_content())
        m=re.fullmatch(r"([A-Za-z]{3,})\.?(\d{4})[-–]([A-Za-z]{3,})\.?(\d{4})",text)
        if m and m[1].lower()==m[3].lower() and int(m[4])-int(m[2])==1:
            matches.append((h.get("id"),f"{m[3][:3]} {m[4]}",f"{m[1][:3]} {m[2]} – {m[3][:3]} {m[4]}"))
    if len(matches)!=1 or not matches[0][0]: raise ValueError("expected one same-month year-over-year column")
    col,month,period=matches[0]
    rows={}
    for r in t.xpath("./tbody/tr"):
        head=r.xpath("./th[1]")
        if not head: continue
        name=clean(head[0].text_content())
        if name not in SELECTED: continue
        values=[td for td in r.xpath("./td") if col in (td.get("headers") or "").split()]
        if len(values)!=1 or name in rows: raise ValueError(f"ambiguous source cells for {name}")
        val=clean(values[0].text_content())
        if not re.fullmatch(r"[+-]?\d+\.\d",val): raise ValueError(f"missing or invalid percentage for {name}")
        rows[name]=(Decimal(val),head[0].get("id"))
    if set(rows)!=set(SELECTED): raise ValueError("required category missing")
    return month,period,col,[(k,*rows[k]) for k in SELECTED]

def plot(out,month,rows):
    plt.rcParams.update({"font.family":"DejaVu Sans","savefig.dpi":160})
    fig,ax=plt.subplots(figsize=(9.8,4.25))
    fig.patch.set_facecolor("#f4f1eb");ax.set_facecolor("#f4f1eb")
    vals=[float(v) for _,v,_ in rows]
    bars=ax.barh([x[0] for x in rows],vals,color=["#c26740" if v<0 else ("#005b64" if i else "#2a7790") for i,v in enumerate(vals)],height=.52)
    ax.invert_yaxis();ax.axvline(0,color="#293949",linewidth=1)
    ax.bar_label(bars,[f"{v:+.1f}%" for v in vals],padding=4,fontsize=11)
    ax.set_xlim(min(0,min(vals))-2.5,max(0,max(vals))+3)
    ax.set_xlabel("Change from the same month one year earlier (%)",loc="left")
    ax.grid(axis="x",alpha=.22);ax.set_axisbelow(True)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,pad=8)
    fig.text(.13,.91,"U.S. consumer prices, by category",fontsize=20,fontweight="bold",color="#142e43")
    fig.text(.13,.85,f"{month}  |  CPI-U, U.S. city average, not seasonally adjusted",fontsize=10)
    fig.text(.13,.035,"Source: U.S. Bureau of Labor Statistics, CPI Table 1. Selected categories; rows are not additive.",fontsize=8,color="#425a6b")
    fig.subplots_adjust(left=.32,right=.95,top=.77,bottom=.20)
    fig.savefig(out);plt.close(fig)

def main():
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);p.add_argument("out",type=Path);a=p.parse_args()
    data=a.input.read_bytes()
    month,period,column,rows=extract(data)
    a.out.mkdir()
    with (a.out/"series.csv").open("x",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(["category","percent_yoy_unadjusted","source_row_id"])
        w.writerows(rows)
    plot(a.out/"chart.png",month,rows)
    output={n:sha((a.out/n).read_bytes()) for n in ("series.csv","chart.png")}
    trace=[
        {"event":"route_used","origin":"operator rules (not model inference)","skills":["extract-to-chart","source-research-workflow"],"decision":"Saved static public table; parse locally without browser execution."},
        {"event":"tool_completed","tool":"lxml HTMLParser","input_sha256":sha(data),"table":"cpipress1","column_id":column,"period":period,"rows":len(rows)},
        {"event":"tool_completed","tool":"csv.writer + Matplotlib Agg","artifacts_sha256":output,"measure":"unadjusted percent change from same month prior year"}]
    with (a.out/"trace.jsonl").open("x",encoding="utf-8") as f:
        for e in trace: f.write(json.dumps(e)+"\n")
    (a.out/"provenance.json").write_text(json.dumps({"source_hint":SOURCE,"mode":"saved input; no network during render","input_sha256":sha(data),"period":period,"column_id":column,"artifacts_sha256":output},indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":main()
