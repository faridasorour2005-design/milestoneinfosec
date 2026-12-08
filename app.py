# -*- coding: utf-8 -*-
"""BINF 711 · Cybersecurity Audit Checklist (Banking) — Streamlit app.
All checklist content lives in data/*.json; logic in core.py; labels in i18n.py."""
from __future__ import annotations

import html
import re
from datetime import date

import pandas as pd
import streamlit as st

from core import (RISK_ORDER, STATUSES, URGENCY_ORDER, load_items, load_standards, roadmap, roadmap_csv,
                  roadmap_html, session_from_json, session_to_json, summary_counts)
from i18n import GLOSSARY, UI

st.set_page_config(page_title="BINF 711 · Bank Cybersecurity Audit", page_icon="🛡️", layout="wide")


@st.cache_data
def _data():
    return load_items("en"), load_items("ar"), load_standards()


EN, AR, STD = _data()
IDS = [it["id"] for it in EN]
ss = st.session_state
ss.setdefault("statuses", {i: "open" for i in IDS})
ss.setdefault("notes", {})
ss.setdefault("lang", "en")
ss.setdefault("meta_client", "")
ss.setdefault("meta_team", "")
ss.setdefault("meta_date", date.today())

# ───────────────────────── language ─────────────────────────
st.sidebar.radio("Language / اللغة", ["en", "ar"], key="lang", horizontal=True,
                 format_func=lambda x: "English" if x == "en" else "العربية")
LANG = ss.lang
L = UI[LANG]
ITEMS = EN if LANG == "en" else AR
BY_ID = {it["id"]: it for it in ITEMS}
DOMAINS = STD["domains"]

# ───────────────────────── styling ─────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@400;600;700&display=swap');
.block-container{padding-top:1.6rem;max-width:1300px}
.hdr{background:linear-gradient(120deg,#0f2a44,#173b5e);color:#fff;border-radius:14px;padding:18px 22px;margin-bottom:12px}
.hdr h1{color:#fff;font-size:1.65rem;margin:0;padding:0} .hdr .sub{opacity:.82}
.hdr a{color:#f3c969}
.badge{display:inline-block;font-size:.78rem;font-weight:700;border-radius:20px;padding:2px 10px;margin:2px 4px 2px 0;cursor:help}
.risk-High{background:#fdecea;color:#b42318} .risk-Medium{background:#fef4e6;color:#b54708} .risk-Low{background:#eaf6ec;color:#2e7d32}
.urg{background:#eef1f6;color:#344054} .own{background:#f3f0fa;color:#5b3fa0} .stt{background:#e9f2fb;color:#175cd3}
.ih{font-size:1.06rem;font-weight:700;color:#0f2a44} .num{background:#0f2a44;color:#fff;border-radius:7px;padding:1px 8px;margin-inline-end:8px;font-size:.9rem}
.qbox{background:#fbf3e2;border-inline-start:4px solid #c8962e;border-radius:8px;padding:10px 14px;margin:8px 0 10px;font-size:1.05rem;font-weight:600}
.qbox small{display:block;color:#b54708;font-size:.72rem;letter-spacing:.04em;text-transform:uppercase}
abbr{text-decoration:underline dotted #c8962e;cursor:help}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
table.rm{width:100%;border-collapse:collapse;font-size:.88rem} table.rm th{background:#0f2a44;color:#fff;padding:7px;text-align:start}
table.rm a{white-space:nowrap} table.rm td{border-bottom:1px solid #e3e8ee;padding:7px;vertical-align:top} table.rm ul{margin:0;padding-inline-start:18px}
.band{padding:6px 12px;border-radius:8px;font-weight:700;margin:18px 0 6px}
.b-Immediate{background:#fdecea;color:#b42318} .b-1–2{background:#fef4e6;color:#b54708} .b-1–3{background:#eef4ff;color:#1d4ed8}
</style>"""
RTL = """
<style>
html,body,[data-testid="stAppViewContainer"],[data-testid="stSidebar"]{direction:rtl}
[data-testid="stMarkdownContainer"],[data-testid="stWidgetLabel"],.stRadio,.stTextArea textarea,.stTextInput input,
[data-testid="stExpander"] summary,[data-testid="stMetric"]{text-align:right;font-family:"Noto Kufi Arabic","Segoe UI",Tahoma,sans-serif}
.stApp{font-family:"Noto Kufi Arabic","Segoe UI",Tahoma,sans-serif}
</style>"""
st.markdown(CSS + (RTL if LANG == "ar" else ""), unsafe_allow_html=True)

# ───────────────────────── helpers ─────────────────────────
_TERMS = sorted(GLOSSARY, key=len, reverse=True)
_RX = re.compile(r"(?<![\w-])(" + "|".join(re.escape(t) for t in _TERMS) + r")(?![\w-])")


def gloss(text: str) -> str:
    """Escape text and wrap known acronyms in <abbr> hover tooltips."""
    idx = 0 if LANG == "en" else 1
    return _RX.sub(lambda m: f'<abbr title="{html.escape(GLOSSARY[m.group(1)][idx])}">{m.group(1)}</abbr>',
                   html.escape(text))


def _sync(kind: str, item_id: int):
    store = ss.statuses if kind == "st" else ss.notes
    store[item_id] = ss[f"w_{kind}_{item_id}"]


def _clear_widget_state():
    for k in [k for k in ss.keys() if str(k).startswith(("w_st_", "w_nt_"))]:
        del ss[k]


def status_of(i: int) -> str:
    return ss.statuses.get(i, "open")


def risk_lbl(r): return L["risk_" + r]
def urg_lbl(u): return L["urg_" + u]


# ───────────────────────── sidebar: filters + session ─────────────────────────
st.sidebar.markdown(f"### {L['filters']}")
f_dom = st.sidebar.multiselect(L["f_domain"], [d["key"] for d in DOMAINS], key="f_dom", placeholder=L["choose"],
                               format_func=lambda k: next(f"{d['icon']} {d[LANG]}" for d in DOMAINS if d["key"] == k))
f_risk = st.sidebar.multiselect(L["f_risk"], list(RISK_ORDER), key="f_risk", placeholder=L["choose"], format_func=risk_lbl, help=L["risk_help"])
f_urg = st.sidebar.multiselect(L["f_urgency"], list(URGENCY_ORDER), key="f_urg", placeholder=L["choose"], format_func=urg_lbl, help=L["urg_help"])
f_stat = st.sidebar.multiselect(L["f_status"], STATUSES, key="f_stat", placeholder=L["choose"], format_func=lambda s: L["status_" + s])
hide_done = st.sidebar.toggle(L["hide_done"], key="hide_done", help=L["hide_done_help"])
q = st.sidebar.text_input(L["f_search"], key="f_q", placeholder=L["f_search_ph"]).strip().lower()

st.sidebar.divider()
st.sidebar.markdown(f"### {L['session']}")
meta = {"client": ss.meta_client or L["client_default"], "team": ss.meta_team, "date": str(ss.meta_date)}
st.sidebar.download_button(L["save_session"], session_to_json(ss.statuses, ss.notes, meta),
                           file_name=f"audit-progress-{ss.meta_date}.json", mime="application/json",
                           use_container_width=True)
def _load_session():
    up = ss.get("uploader")
    try:
        s_, n_, m_ = session_from_json(up.getvalue().decode("utf-8"), set(IDS))
    except Exception:  # noqa: BLE001 — any bad file gets the same friendly message
        ss._flash = ("error", L["bad_file"])
        return
    ss.statuses = {i: s_.get(i, "open") for i in IDS}
    ss.notes = n_
    ss.meta_client = m_.get("client", ss.meta_client)
    ss.meta_team = m_.get("team", ss.meta_team)
    _clear_widget_state()
    ss._flash = ("success", L["loaded"])


def _reset():
    ss.statuses = {i: "open" for i in IDS}
    ss.notes = {}
    _clear_widget_state()
    ss.reset_sure = False
    ss._flash = ("success", L["reset_done"])


up = st.sidebar.file_uploader(L["load_session"], type=["json"], key="uploader")
st.sidebar.button(L["load_session"], key="load_btn", use_container_width=True, disabled=up is None,
                  on_click=_load_session)
with st.sidebar.expander(L["reset"]):
    sure = st.checkbox(L["reset_confirm"], key="reset_sure")
    st.button(L["reset"], disabled=not sure, type="primary", use_container_width=True, key="reset_btn", on_click=_reset)
if ss.get("_flash"):
    kind, msg = ss.pop("_flash")
    (st.sidebar.success if kind == "success" else st.sidebar.error)(msg)

# ───────────────────────── header ─────────────────────────
std_links = " · ".join(f'<a href="{f["url"]}" target="_blank">{html.escape(f["name"])} {html.escape(f["version"].split(" (")[0])}</a>'
                       for f in STD["frameworks"])
st.markdown(f'<div class="hdr"><h1>🛡️ {html.escape(L["app_title"])}</h1><div class="sub">{html.escape(L["app_sub"])}</div>'
            f'<div style="margin-top:6px;font-size:.9rem">{html.escape(L["standards_used"])}: <span class="ltr">{std_links}</span></div></div>',
            unsafe_allow_html=True)
c1, c2, c3 = st.columns([2, 2, 1])
c1.text_input(L["client"], key="meta_client", placeholder=L["client_default"])
c2.text_input(L["team"], key="meta_team", placeholder=L["team_ph"])
c3.date_input(L["date"], key="meta_date")

tab_check, tab_road, tab_about = st.tabs([L["tab_check"], L["tab_road"], L["tab_about"]])


# ───────────────────────── checklist tab ─────────────────────────
def matches(it: dict) -> bool:
    s = status_of(it["id"])
    if f_dom and it["domain"] not in f_dom: return False
    if f_risk and it["risk"] not in f_risk: return False
    if f_urg and it["urgency"] not in f_urg: return False
    if f_stat and s not in f_stat: return False
    if hide_done and s == "compliant": return False
    if q:
        hay = " ".join([str(it["id"]), it["tldr"], it["audit_question"], it["owner"], it["justification"],
                        *it["action_items"], *[x["control_id"] for x in it["standards"]], EN[it["id"] - 1]["tldr"]]).lower()
        if q not in hay: return False
    return True


def render_item(it: dict):
    i = it["id"]
    with st.container(border=True):
        badges = (f'<span class="badge risk-{it["risk"]}" title="{html.escape(L["risk_help"])}">{L["risk"]}: {it["risk_label"]}</span>'
                  f'<span class="badge urg" title="{html.escape(L["urg_help"])}">⏱ {L["urgency"]}: {it["urgency_label"]}</span>'
                  f'<span class="badge own" title="{html.escape(L["owner"])}">👤 {html.escape(it["owner"])}</span>'
                  f'<span class="badge stt">{L["status_" + status_of(i)]}</span>')
        st.markdown(f'<div class="ih"><span class="num">{i}</span>{html.escape(it["tldr"])}</div>{badges}'
                    f'<div style="font-size:.82rem;color:#46566a">{L["section"]}: {it["domain_icon"]} {html.escape(it["domain_name"])}</div>'
                    f'<div class="qbox"><small>{L["audit_q"]}</small>{gloss(it["audit_question"])}</div>', unsafe_allow_html=True)
        left, right = st.columns([3, 2])
        with left:
            acts = "".join(f"<li>{gloss(a)}</li>" for a in it["action_items"])
            st.markdown(f"**{L['actions']}**<ul>{acts}</ul>", unsafe_allow_html=True)
        with right:
            st.markdown(f"**{L['justification']}**  \n{html.escape(it['justification'])}", unsafe_allow_html=True)
            with st.popover(L["std_ref"], use_container_width=True):
                for s in it["standards"]:
                    tag = L["official"] if s["official_wording"] else L["own_words"]
                    st.markdown(
                        f'**<span class="ltr">{html.escape(s["control_id"])}</span>** · {html.escape(s["control_title"])}  \n'
                        f'<small>{tag}</small>  \n{html.escape(s["summary_own_words"])}  \n'
                        f'<small>{L["where"]}: <span class="ltr">{html.escape(s["where"])}</span> · '
                        f'<a href="{s["url"]}" target="_blank">{L["open_source"]} ↗</a></small>',
                        unsafe_allow_html=True)
                    st.divider()
        wk, nk = f"w_st_{i}", f"w_nt_{i}"
        if wk not in ss: ss[wk] = status_of(i)
        if nk not in ss: ss[nk] = ss.notes.get(i, "")
        st.radio(L["status"], STATUSES, key=wk, horizontal=True, format_func=lambda s: L["status_" + s],
                 on_change=_sync, args=("st", i), help=L["status_help"])
        st.text_area(L["notes"], key=nk, placeholder=L["notes_ph"], height=70, on_change=_sync, args=("nt", i))


with tab_check:
    done = sum(1 for i in IDS if status_of(i) == "compliant")
    open_items = [it for it in ITEMS if status_of(it["id"]) != "compliant"]
    m = st.columns(6)
    m[0].metric(L["m_total"], len(IDS))
    m[1].metric(L["m_done"], done)
    m[2].metric(L["m_pct"], f"{round(done / len(IDS) * 100)}%")
    m[3].metric(L["m_open_high"], sum(1 for it in open_items if it["risk"] == "High"))
    m[4].metric(L["m_open_med"], sum(1 for it in open_items if it["risk"] == "Medium"))
    m[5].metric(L["m_open_low"], sum(1 for it in open_items if it["risk"] == "Low"))
    st.progress(done / len(IDS))
    with st.expander(f"📊 {L['chart_title']}", expanded=False):
        chart = pd.DataFrame({L["open"]: [sum(1 for it in open_items if it["domain"] == d["key"]) for d in DOMAINS]},
                             index=[d[LANG] for d in DOMAINS])
        st.bar_chart(chart, horizontal=True, color="#c8962e")

    shown = 0
    for d in DOMAINS:
        its = [it for it in ITEMS if it["domain"] == d["key"]]
        vis = [it for it in its if matches(it)]
        if not vis:
            continue
        shown += len(vis)
        n_done = sum(1 for it in its if status_of(it["id"]) == "compliant")
        with st.expander(f"{d['icon']} {d[LANG]} ({len(its)})", expanded=bool(q) or len(f_dom) == 1):
            st.caption(f"{len(its) - n_done} {L['open']} · {n_done} {L['done']} · {len(vis)} {L['shown']}")
            for it in vis:
                render_item(it)
    if not shown:
        st.info(L["no_match"])

# ───────────────────────── roadmap tab ─────────────────────────
with tab_road:
    rows = roadmap(ITEMS, ss.statuses)
    st.subheader(L["roadmap_title"])
    st.caption(L["roadmap_intro"])
    if not rows:
        st.success(L["all_clear"])
    else:
        cnt = summary_counts(rows)
        st.markdown(f"#### {L['exec_summary']}")
        cols = st.columns(7)
        cols[0].metric(L["open_total"], cnt["total"])
        for k, u in enumerate(URGENCY_ORDER, start=1):
            cols[k].metric(urg_lbl(u), cnt["urgency"][u])
        for k, r in enumerate(RISK_ORDER, start=4):
            cols[k].metric(f'{L["risk"]}: {risk_lbl(r)}', cnt["risk"][r])
        d1, d2 = st.columns(2)
        d1.download_button(L["dl_csv"], roadmap_csv(rows, ss.notes, L), file_name=f"remediation-roadmap-{LANG}.csv",
                           mime="text/csv", use_container_width=True)
        d2.download_button(L["dl_html"], roadmap_html(rows, ss.notes, L, LANG, meta),
                           file_name=f"remediation-roadmap-{LANG}.html", mime="text/html",
                           help=L["dl_html_help"], use_container_width=True)
        for u in URGENCY_ORDER:
            band = [r for r in rows if r["item"]["urgency"] == u]
            if not band:
                continue
            st.markdown(f'<div class="band b-{u.split(" ")[0]}">⏱ {urg_lbl(u)} · {len(band)}</div>', unsafe_allow_html=True)
            trs = []
            for r in band:
                it = r["item"]
                acts = "".join(f"<li>{html.escape(a)}</li>" for a in it["action_items"])
                stds = "<br>".join(f'<a class="ltr" href="{s["url"]}" target="_blank">{html.escape(s["control_id"])}</a>'
                                   for s in it["standards"])
                trs.append(f"<tr><td><b>{r['rank']}</b></td><td><b>{it['id']}. {html.escape(it['tldr'])}</b><br>"
                           f"<small>{L['status_' + r['status']]}</small></td><td>{it['domain_icon']} {html.escape(it['domain_name'])}</td>"
                           f"<td><span class='badge risk-{it['risk']}'>{it['risk_label']}</span></td><td>{html.escape(it['owner'])}</td>"
                           f"<td><ul>{acts}</ul></td><td>{stds}</td><td>{html.escape(ss.notes.get(it['id'], ''))}</td></tr>")
            st.markdown(f"<table class='rm'><tr><th>{L['col_rank']}</th><th>{L['col_item']}</th><th>{L['col_domain']}</th>"
                        f"<th>{L['col_risk']}</th><th>{L['col_owner']}</th><th>{L['col_actions']}</th>"
                        f"<th>{L['col_standards']}</th><th>{L['col_notes']}</th></tr>{''.join(trs)}</table>",
                        unsafe_allow_html=True)

# ───────────────────────── about tab ─────────────────────────
with tab_about:
    if LANG == "en":
        st.markdown("""
### Audit approach
We act as independent cybersecurity consultants for a bank that issues and processes payment cards, runs online and mobile banking, and connects to the SWIFT network.
The checklist has **38 items in 8 functional domains**. For each item we read the audit question to the responsible owner, request the evidence listed in the action items,
and agree a status with the client. Items marked **Compliant** count as completed; everything else flows into the **Prioritized Remediation Roadmap**.

### Risk / severity scale
| Level | Meaning |
|---|---|
| **High** | Likely to be exploited and would cause major financial, regulatory or customer harm |
| **Medium** | Significant weakness, but limited in likelihood or impact, or partly mitigated |
| **Low** | Minor gap with little direct impact |

### Urgency scale (remediation timeline)
| Level | Meaning |
|---|---|
| **Immediate** | Start now; fix within days. Actively exploited weaknesses or current mandatory requirements |
| **1–2 Weeks** | Fix in the next sprint |
| **1–3 Months** | Plan and complete within the quarter |

### Roadmap ordering
Urgency first (Immediate → 1–2 Weeks → 1–3 Months), then risk (High → Medium → Low), then item number.

### Why banking, and why these standards
Banks hold money and sensitive customer data and are prime targets for fraud and advanced attackers.
- **PCI DSS v4.0.1** applies to any bank that issues, acquires or processes payment cards.
- **ISO/IEC 27001:2022** is the international standard for an information security management system.
- **NIST CSF 2.0** gives a common risk language across Govern, Identify, Protect, Detect, Respond and Recover.
- **SWIFT CSCF** is mandatory for every institution on the SWIFT network.

### About the references
Every control number was checked against the official standard. NIST CSF 2.0 text is shown word for word (U.S. government work).
PCI DSS, ISO/IEC 27001 and SWIFT CSCF are copyrighted or login-protected, so each pop-up shows the official number and title with a summary in our own words and a link to the official source.
""")
    else:
        st.markdown("""
### منهجية التدقيق
نعمل كاستشاريين مستقلين في الأمن السيبراني لبنك يُصدر بطاقات الدفع ويعالجها، ويقدم خدمات مصرفية عبر الإنترنت والهاتف، ومتصل بشبكة سويفت.
تضم القائمة **38 بندًا في 8 مجالات وظيفية**. لكل بند نطرح سؤال التدقيق على الجهة المسؤولة، ونطلب الأدلة الواردة في الإجراءات،
ونتفق مع العميل على الحالة. البنود المصنفة **ممتثلة** تُعد مكتملة، وكل ما عداها ينتقل إلى **خارطة المعالجة حسب الأولوية**.

### مقياس الخطورة
| المستوى | المعنى |
|---|---|
| **عالية** | مرجح استغلالها وتسبب ضررًا ماليًا أو تنظيميًا أو للعملاء بشكل كبير |
| **متوسطة** | نقطة ضعف مهمة لكن احتمالها أو أثرها محدود أو مخفف جزئيًا |
| **منخفضة** | فجوة طفيفة ذات أثر مباشر محدود |

### مقياس الاستعجال (مهلة المعالجة)
| المستوى | المعنى |
|---|---|
| **فوري** | البدء الآن والإصلاح خلال أيام: ثغرات مستغلة فعليًا أو متطلبات إلزامية حالية |
| **1–2 أسبوع** | الإصلاح في الدورة القادمة |
| **1–3 أشهر** | التخطيط والإنجاز خلال الربع |

### ترتيب خارطة المعالجة
الاستعجال أولًا (فوري ← 1–2 أسبوع ← 1–3 أشهر)، ثم الخطورة (عالية ← متوسطة ← منخفضة)، ثم رقم البند.

### لماذا القطاع المصرفي ولماذا هذه المعايير
تحتفظ البنوك بالأموال وبيانات العملاء الحساسة، وهي هدف رئيسي للاحتيال والمهاجمين المتقدمين.
- **PCI DSS v4.0.1** ينطبق على أي بنك يُصدر بطاقات الدفع أو يقبلها أو يعالجها.
- **ISO/IEC 27001:2022** هو المعيار الدولي لنظام إدارة أمن المعلومات.
- **NIST CSF 2.0** يوفر لغة مشتركة للمخاطر عبر وظائف الحوكمة والتحديد والحماية والكشف والاستجابة والتعافي.
- **SWIFT CSCF** إلزامي لكل مؤسسة متصلة بشبكة سويفت.

### حول المراجع
تم التحقق من كل رقم ضابط مقابل المعيار الرسمي. يُعرض نص NIST CSF 2.0 بالإنجليزية حرفيًا (عمل حكومي أمريكي) مع ترجمته.
أما PCI DSS وISO/IEC 27001 وSWIFT CSCF فهي محمية بحقوق النشر أو تتطلب تسجيل الدخول، لذا تعرض النوافذ المنبثقة الرقم والعنوان الرسميين مع ملخص بصياغتنا ورابط للمصدر الرسمي.
""")
    st.markdown(f"### {L['standards_used']}")
    for f in STD["frameworks"]:
        st.markdown(f'- <span class="ltr">**{html.escape(f["name"])}** {html.escape(f["version"])}</span> · '
                    f'<a href="{f["url"]}" target="_blank">{L["open_source"]} ↗</a>', unsafe_allow_html=True)
    st.markdown(f"### {L['team']}")
    st.write(ss.meta_team or "—")
