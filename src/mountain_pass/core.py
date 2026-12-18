"""Mountain pass core: difficulty, drive time, snow risk, best crossing."""
def _clamp(x,lo=0.0,hi=100.0): return max(lo,min(hi,x))
def analyze(payload):
    extra=float(payload.get("snow_extra",0)); items=[]; warnings=[]
    for p in payload.get("passes",[]):
        snow=min(100.0,float(p["snow_risk"])+extra)
        grad=float(p["gradient_pct"]); alt=float(p["altitude_m"]); km=float(p["length_km"])
        difficulty=round(_clamp(grad*4+alt/100+snow*0.35+km*0.4),1)
        speed=max(12.0,38-grad*1.6); minutes=round(km/speed*60)
        status=str(p.get("status","open"))
        if status=="closed": verdict="closed"; warnings.append("closed_pass")
        elif difficulty>=85: verdict="hard"
        elif snow>=70 or grad>=11: verdict="caution"
        else: verdict="ok"
        if status!="closed" and snow>=70: warnings.append("high_snow")
        if grad>11: warnings.append("steep")
        items.append({"name":str(p["name"]),"score":difficulty,"verdict":verdict,"metric":difficulty,
          "detail":f"{alt:.0f} m · {grad:.1f}% · {km:.0f} km · snow {snow:.0f} · ~{minutes} min · {status}"})
    open_items=[i for i,p in zip(items,payload.get("passes",[])) if p.get("status")!="closed"]
    best=min(open_items,key=lambda i:i["score"])["name"] if open_items else "—"
    highest=max((float(p["altitude_m"]) for p in payload.get("passes",[])),default=0)
    grads=[float(p["gradient_pct"]) for p in payload.get("passes",[]) if p.get("status")!="closed"]
    avg=sum(grads)/len(grads) if grads else 0
    return {"best":best,"primary":f"{highest:.0f} m","secondary":f"{avg:.1f}%","items":items,
            "warnings":sorted(set(warnings))}

AGENT="ara1874"; PORT=18740; NAME="Mountain Pass Planner"; ACCENT="#a78bfa"
METRIC_LABEL="Difficulty score"
DEMO='{"snow_extra": 0, "passes": [{"name": "Colo Alto", "altitude_m": 2757, "gradient_pct": 9.5, "length_km": 24, "status": "open", "snow_risk": 35}, {"name": "Passo Verde", "altitude_m": 2104, "gradient_pct": 7.2, "length_km": 18, "status": "open", "snow_risk": 20}, {"name": "Serra Branca", "altitude_m": 3120, "gradient_pct": 11.8, "length_km": 31, "status": "seasonal", "snow_risk": 72}, {"name": "Vale Fundo", "altitude_m": 1640, "gradient_pct": 5.4, "length_km": 14, "status": "open", "snow_risk": 8}, {"name": "Crista Norte", "altitude_m": 2890, "gradient_pct": 10.6, "length_km": 27, "status": "closed", "snow_risk": 64}]}'
import json as _json
def demo_payload(): return _json.loads(DEMO)
def demo_result(): return analyze(demo_payload())
def demo_text():
    r=demo_result(); lines=[f"ARA 1874 — Mountain Pass Planner (demo, 2026-12-18)"]
    for i in r["items"]:
        lines.append(f"- {i['name']:<22} score {i['score']:>5}  {i['verdict']:<9} {i['detail']}")
    lines.append(f"Best: {r['best']} · {r['primary']} · {r['secondary']} · warnings: {', '.join(r['warnings']) or 'none'}")
    return "\n".join(lines)+"\n"
def grafico_svg():
    r=demo_result(); items=r["items"]; mx=max((i["metric"] for i in items),default=1) or 1
    h=90+len(items)*46; out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="sans-serif">',
      f'<rect width="760" height="{h}" fill="#0b1020"/>',
      f'<text x="28" y="40" fill="#eef2ff" font-size="22" font-weight="700">ARA 1874 — {METRIC_LABEL}</text>']
    for k,i in enumerate(items):
        y=64+k*46; wdt=max(4,430*i["metric"]/mx)
        out.append(f'<text x="28" y="{y+20}" fill="#aab6d3" font-size="15">{i["name"]}</text>')
        out.append(f'<rect x="240" y="{y}" width="{wdt:.1f}" height="26" rx="13" fill="{ACCENT}"/>')
        out.append(f'<text x="{250+wdt:.1f}" y="{y+20}" fill="#eef2ff" font-size="15">{i["metric"]:.1f}</text>')
    out.append("</svg>"); return "\n".join(out)+"\n"
