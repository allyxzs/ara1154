
"""Gradual week-by-week plans for seniors. Stdlib only."""
import math

def build_plan(goal, baseline, target, weeks):
    weeks = max(1, int(weeks))
    weekly = []
    for i in range(weeks):
        if weeks == 1:
            value = target
        else:
            value = baseline + (target - baseline) * i / (weeks - 1)
        weekly.append(int(round(value)))
    weekly[-1] = int(target)
    milestones = [w for w in (weeks // 2, weeks) if w >= 1]
    items = [{"label": f"week {i+1}", "value": v} for i, v in enumerate(weekly)]
    return {"goal": goal, "weekly": weekly, "milestones": milestones, "score": 100, "items": items}

def demo():
    return build_plan("daily walking minutes", 10, 30, 8)

def grafico():
    d = demo()
    bars = ""
    mx = max(d["weekly"]) or 1
    for i, v in enumerate(d["weekly"]):
        h = int(180 * v / mx); x = 45 + i * 72
        bars += (f'<rect x="{x}" y="{230-h}" width="48" height="{h}" rx="9" fill="#7dd3fc"/>'
                 f'<text x="{x+24}" y="{222-h}" text-anchor="middle" fill="#fff" font-family="sans-serif" font-size="14">{v}</text>'
                 f'<text x="{x+24}" y="258" text-anchor="middle" fill="#c9d2e0" font-family="sans-serif" font-size="12">w{i+1}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290"><rect width="640" height="290" rx="20" fill="#081826"/>'
            f'<text x="32" y="40" fill="#fff" font-family="sans-serif" font-size="20" font-weight="bold">Senior Plan - walking minutes/week</text>{bars}</svg>\n')
