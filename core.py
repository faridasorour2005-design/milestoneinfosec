# -*- coding: utf-8 -*-
"""Pure logic for the audit checklist: data loading, roadmap sorting and exports.
Kept free of Streamlit so it can be unit-tested (see tests/)."""
from __future__ import annotations

import csv
import html
import io
import json
from datetime import date
from pathlib import Path

_HERE = Path(__file__).parent
DATA = _HERE / "data" if (_HERE / "data" / "checklist_en.json").exists() else _HERE  # works with or without a data/ folder

URGENCY_ORDER = {"Immediate": 0, "1–2 Weeks": 1, "1–3 Months": 2}
RISK_ORDER = {"High": 0, "Medium": 1, "Low": 2}
STATUSES = ["open", "compliant", "partial", "noncompliant"]
SESSION_VERSION = 1


def load_items(lang: str) -> list[dict]:
    return json.loads((DATA / f"checklist_{lang}.json").read_text(encoding="utf-8"))


def load_standards() -> dict:
    return json.loads((DATA / "standards.json").read_text(encoding="utf-8"))


def sort_key(item: dict) -> tuple:
    """Urgency (Immediate → 1–2 Weeks → 1–3 Months), then risk (High → Low), then item number."""
    return (URGENCY_ORDER[item["urgency"]], RISK_ORDER[item["risk"]], item["id"])


def roadmap(items: list[dict], statuses: dict[int, str]) -> list[dict]:
    """All items NOT marked compliant, in priority order, with a 1-based rank."""
    open_items = [it for it in items if statuses.get(it["id"], "open") != "compliant"]
    rows = []
    for rank, it in enumerate(sorted(open_items, key=sort_key), start=1):
        rows.append(dict(rank=rank, item=it, status=statuses.get(it["id"], "open")))
    return rows


def summary_counts(rows: list[dict]) -> dict:
    by_urg = {u: 0 for u in URGENCY_ORDER}
    by_risk = {r: 0 for r in RISK_ORDER}
    for r in rows:
        by_urg[r["item"]["urgency"]] += 1
        by_risk[r["item"]["risk"]] += 1
    return {"urgency": by_urg, "risk": by_risk, "total": len(rows)}


# ---------- session (statuses + notes) ----------
def session_to_json(statuses: dict[int, str], notes: dict[int, str], meta: dict) -> str:
    return json.dumps({"version": SESSION_VERSION, "meta": meta,
                       "statuses": {str(k): v for k, v in statuses.items()},
                       "notes": {str(k): v for k, v in notes.items() if v}},
                      ensure_ascii=False, indent=1)


def session_from_json(text: str, valid_ids: set[int]) -> tuple[dict[int, str], dict[int, str], dict]:
    data = json.loads(text)
    if not isinstance(data, dict) or data.get("version") != SESSION_VERSION:
        raise ValueError("Not a session file from this app")
    st = {int(k): v for k, v in data.get("statuses", {}).items() if int(k) in valid_ids and v in STATUSES}
    nt = {int(k): str(v) for k, v in data.get("notes", {}).items() if int(k) in valid_ids}
    return st, nt, data.get("meta", {})


# ---------- exports ----------
def roadmap_csv(rows: list[dict], notes: dict[int, str], L: dict) -> bytes:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow([L["col_rank"], L["col_item"], L["col_domain"], L["col_risk"], L["col_urgency"], L["col_owner"],
                L["col_status"], L["col_actions"], L["col_standards"], L["col_notes"]])
    for r in rows:
        it = r["item"]
        w.writerow([r["rank"], f'{it["id"]}. {it["tldr"]}', it["domain_name"], it["risk_label"], it["urgency_label"],
                    it["owner"], L["status_" + r["status"]], " | ".join(it["action_items"]),
                    "; ".join(s["control_id"] for s in it["standards"]), notes.get(it["id"], "")])
    return ("﻿" + buf.getvalue()).encode("utf-8")  # BOM so Excel shows Arabic correctly


def roadmap_html(rows: list[dict], notes: dict[int, str], L: dict, lang: str, meta: dict) -> bytes:
    e = html.escape
    rtl = lang == "ar"
    counts = summary_counts(rows)
    urg_lbl = {u: L["urg_" + u] for u in URGENCY_ORDER}
    risk_lbl = {r: L["risk_" + r] for r in RISK_ORDER}
    parts = [f"""<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8">
<title>{e(L['roadmap_title'])}</title>
<style>
body{{font-family:"Segoe UI",Tahoma,"Noto Sans Arabic",Arial,sans-serif;color:#14202e;margin:32px;line-height:1.45}}
h1{{color:#0f2a44;margin:0 0 4px}} h2{{color:#0f2a44;margin:28px 0 8px;padding:6px 10px;background:#fbf3e2;border-radius:6px}}
.meta{{color:#46566a;margin-bottom:16px}}
table{{border-collapse:collapse;width:100%;font-size:13px;margin-bottom:8px}}
th{{background:#0f2a44;color:#fff;padding:7px;text-align:start}} td{{border-bottom:1px solid #e3e8ee;padding:7px;vertical-align:top}}
.High{{color:#b42318;font-weight:700}} .Medium{{color:#b54708;font-weight:700}} .Low{{color:#2e7d32;font-weight:700}}
.ltr{{direction:ltr;unicode-bidi:embed;white-space:nowrap}} ul{{margin:0;padding-inline-start:18px}}
.sum td,.sum th{{text-align:center}}
@media print{{body{{margin:12mm}} h2{{break-after:avoid}} tr{{break-inside:avoid}}}}
</style></head><body>
<h1>{e(L['roadmap_title'])}</h1>
<div class="meta">{e(L['client'])}: {e(meta.get('client',''))} · {e(L['team'])}: {e(meta.get('team',''))} · {e(L['date'])}: {e(meta.get('date', date.today().isoformat()))}</div>
<p>{e(L['roadmap_intro'])}</p>
<h2>{e(L['exec_summary'])}</h2>
<table class="sum"><tr><th>{e(L['open_total'])}</th>{''.join(f'<th>{e(urg_lbl[u])}</th>' for u in URGENCY_ORDER)}{''.join(f'<th>{e(risk_lbl[r])}</th>' for r in RISK_ORDER)}</tr>
<tr><td><b>{counts['total']}</b></td>{''.join(f"<td>{counts['urgency'][u]}</td>" for u in URGENCY_ORDER)}{''.join(f"<td>{counts['risk'][r]}</td>" for r in RISK_ORDER)}</tr></table>"""]
    for u in URGENCY_ORDER:
        band = [r for r in rows if r["item"]["urgency"] == u]
        if not band:
            continue
        parts.append(f"<h2>{e(urg_lbl[u])} ({len(band)})</h2><table><tr><th>#</th><th>{e(L['col_item'])}</th>"
                     f"<th>{e(L['col_risk'])}</th><th>{e(L['col_owner'])}</th><th>{e(L['col_actions'])}</th>"
                     f"<th>{e(L['col_standards'])}</th><th>{e(L['col_notes'])}</th></tr>")
        for r in band:
            it = r["item"]
            acts = "".join(f"<li>{e(a)}</li>" for a in it["action_items"])
            stds = "<br>".join(f'<a class="ltr" href="{e(s["url"])}">{e(s["control_id"])}</a>' for s in it["standards"])
            parts.append(f"<tr><td>{r['rank']}</td><td><b>{it['id']}. {e(it['tldr'])}</b><br><small>{e(it['domain_name'])} · "
                         f"{e(L['status_' + r['status']])}</small></td><td class='{it['risk']}'>{e(it['risk_label'])}</td>"
                         f"<td>{e(it['owner'])}</td><td><ul>{acts}</ul></td><td>{stds}</td><td>{e(notes.get(it['id'], ''))}</td></tr>")
        parts.append("</table>")
    parts.append(f"<p style='color:#7b8898;font-size:12px'>{e(L['report_footer'])}</p></body></html>")
    return "".join(parts).encode("utf-8")
