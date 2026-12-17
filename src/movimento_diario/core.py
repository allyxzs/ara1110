"""Core of ARA 1110 Daily Movement Companion.

Summarises a week of everyday movement records the user provides:
active minutes, steps, breaks from sitting, gentle stretching minutes
and hydration reminders logged. It is a routine companion only: no
diagnosis, no prescription, no medical advice.
"""
from datetime import date

FIELDS = ("steps", "active_minutes", "breaks", "stretch_minutes", "water_glasses")


def _parse_day(value):
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValueError(f"bad date: {value!r} (expected YYYY-MM-DD)")


def validate(records):
    if not records:
        raise ValueError("no records")
    seen = set()
    for r in records:
        if not isinstance(r, dict) or "date" not in r:
            raise ValueError("record without date")
        d = _parse_day(r["date"])
        if d in seen:
            raise ValueError(f"duplicate date: {d.isoformat()}")
        seen.add(d)
        for f in FIELDS:
            v = r.get(f, 0)
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                raise ValueError(f"{f} must be a number")
            if v < 0:
                raise ValueError(f"negative {f}")
            if f in ("active_minutes", "stretch_minutes") and v > 1440:
                raise ValueError(f"{f} above 1440 minutes in a day")
            if f == "breaks" and v > 200:
                raise ValueError("breaks implausibly high")
    return True


def _streak(days):
    """Longest run of consecutive calendar days present with movement."""
    best = run = 0
    prev = None
    for d in days:
        if prev is not None and (d - prev).days == 1:
            run += 1
        else:
            run = 1
        best = max(best, run)
        prev = d
    return best


def summarize(records, goal_minutes=30):
    """Weekly summary against a personal target the user sets themselves."""
    validate(records)
    if not isinstance(goal_minutes, (int, float)) or goal_minutes <= 0:
        raise ValueError("goal_minutes must be positive")
    ordered = sorted(records, key=lambda r: _parse_day(r["date"]))
    days = []
    for r in ordered:
        minutes = float(r.get("active_minutes", 0))
        days.append({
            "date": _parse_day(r["date"]).isoformat(),
            "steps": int(r.get("steps", 0)),
            "active_minutes": minutes,
            "breaks": int(r.get("breaks", 0)),
            "stretch_minutes": float(r.get("stretch_minutes", 0)),
            "water_glasses": int(r.get("water_glasses", 0)),
            "ring_percent": round(min(100.0, minutes / goal_minutes * 100), 1),
            "reached_goal": minutes >= goal_minutes,
        })
    total_minutes = round(sum(d["active_minutes"] for d in days), 1)
    active = [d for d in days if d["active_minutes"] > 0]
    best = max(days, key=lambda d: (d["active_minutes"], d["steps"]))
    last = days[-1]
    return {
        "agent": "ara1110",
        "date": "2026-12-17",
        "goal_minutes": goal_minutes,
        "days_recorded": len(days),
        "total_active_minutes": total_minutes,
        "total_steps": sum(d["steps"] for d in days),
        "active_days": len(active),
        "goal_days": sum(1 for d in days if d["reached_goal"]),
        "streak_days": _streak([_parse_day(d["date"]) for d in active]),
        "total_breaks": sum(d["breaks"] for d in days),
        "total_stretch_minutes": round(sum(d["stretch_minutes"] for d in days), 1),
        "total_water_glasses": sum(d["water_glasses"] for d in days),
        "average_minutes": round(total_minutes / len(days), 1),
        "average_steps": round(sum(d["steps"] for d in days) / len(days)),
        "best_day": {"date": best["date"], "active_minutes": best["active_minutes"],
                     "steps": best["steps"]},
        "last_day": last,
        "days": days,
    }


def reminders(summary):
    """General routine reminders only — never medical guidance."""
    out = []
    if summary["total_breaks"] < summary["days_recorded"] * 2:
        out.append("breaks")
    if summary["total_stretch_minutes"] == 0:
        out.append("stretch")
    if summary["total_water_glasses"] < summary["days_recorded"]:
        out.append("hydration")
    return out


def demo_records():
    return [
        {"date": "2026-12-11", "steps": 4200, "active_minutes": 18, "breaks": 3, "stretch_minutes": 5, "water_glasses": 5},
        {"date": "2026-12-12", "steps": 6800, "active_minutes": 32, "breaks": 5, "stretch_minutes": 8, "water_glasses": 7},
        {"date": "2026-12-13", "steps": 9100, "active_minutes": 45, "breaks": 6, "stretch_minutes": 10, "water_glasses": 8},
        {"date": "2026-12-14", "steps": 3100, "active_minutes": 12, "breaks": 2, "stretch_minutes": 0, "water_glasses": 4},
        {"date": "2026-12-15", "steps": 7400, "active_minutes": 36, "breaks": 5, "stretch_minutes": 8, "water_glasses": 7},
        {"date": "2026-12-16", "steps": 8200, "active_minutes": 40, "breaks": 7, "stretch_minutes": 12, "water_glasses": 8},
        {"date": "2026-12-17", "steps": 5600, "active_minutes": 28, "breaks": 4, "stretch_minutes": 6, "water_glasses": 6},
    ]


def chart_svg(records, goal_minutes=30):
    s = summarize(records, goal_minutes)
    days = s["days"]
    max_min = max([d["active_minutes"] for d in days] + [goal_minutes]) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Active minutes per day">',
           '<rect width="880" height="460" fill="#020617"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#e0f2fe">ARA 1110 — Active minutes per day</text>']
    goal_y = 390 - goal_minutes / max_min * 300
    out.append(f'<line x1="60" y1="{goal_y:.1f}" x2="840" y2="{goal_y:.1f}" stroke="#38bdf8" stroke-width="2" stroke-dasharray="8 6"/>')
    out.append(f'<text x="700" y="{goal_y-10:.1f}" font-family="monospace" font-size="13" fill="#7dd3fc">personal goal {goal_minutes:g} min</text>')
    slot = 780 / len(days)
    for i, d in enumerate(days):
        h = d["active_minutes"] / max_min * 300
        x = 60 + i * slot + slot * 0.22
        w = slot * 0.56
        color = "#2563eb" if d["reached_goal"] else "#0ea5e9"
        out.append(f'<rect x="{x:.1f}" y="{390-h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="{color}"/>')
        out.append(f'<text x="{x+w/2:.1f}" y="{378-h:.1f}" text-anchor="middle" font-family="monospace" font-size="15" font-weight="700" fill="#e0f2fe">{d["active_minutes"]:g}</text>')
        out.append(f'<text x="{x+w/2:.1f}" y="420" text-anchor="middle" font-family="monospace" font-size="13" fill="#93c5fd">{d["date"][5:]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
