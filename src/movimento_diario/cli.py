import argparse, json, sys
from .core import chart_svg, demo_records, reminders, summarize
from .server import serve

TITLES = {"en": "ARA 1110 — Daily Movement Companion (demo, 2026-12-17)",
          "pt": "ARA 1110 — Companheiro de Movimento Diário (demo, 2026-12-17)",
          "es": "ARA 1110 — Compañero de Movimiento Diario (demo, 2026-12-17)"}
LABELS = {
    "en": ("steps", "active min", "breaks", "stretch min", "water"),
    "pt": ("passos", "min ativos", "pausas", "min alongamento", "água"),
    "es": ("pasos", "min activos", "pausas", "min estiramiento", "agua"),
}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    st, am, br, sm, wa = LABELS.get(lang, LABELS["en"])
    for d in summary["days"]:
        print(f"- {d['date']}  {d['steps']:>6} {st}  {d['active_minutes']:>4g} {am}  "
              f"{d['breaks']} {br}  {d['stretch_minutes']:g} {sm}  {d['water_glasses']} {wa}  "
              f"ring {d['ring_percent']:g}%")
    print(f"{summary['total_active_minutes']:g} min · {summary['total_steps']} {st} · "
          f"{summary['active_days']}/{summary['days_recorded']} active days · "
          f"streak {summary['streak_days']} · {summary['total_breaks']} {br} · "
          f"reminders: {', '.join(reminders(summary)) or 'none'}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1110 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1110")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "semana", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(summarize(demo_records()), a.lang); return 0
    if a.cmd == "semana":
        if not a.arg:
            print("usage: ara1110 semana exemplo/semana.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(summarize(data["records"], data.get("goal_minutes", 30)), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_records()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
