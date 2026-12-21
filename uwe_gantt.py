#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Interactive Project Roadmap Gantt Chart generator for UWE Hub."""
import datetime
import html
import json
import subprocess
from collections import Counter
from pathlib import Path


def _parse_date(s):
    return datetime.date.fromisoformat(s)


def _pct_pos(d, start, end):
    total = (end - start).days
    if total <= 0:
        return 0.0
    val = (d - start).days / total * 100.0
    return max(0.0, min(100.0, val))


def _get_git_head(repo_root):
    try:
        r = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if r.returncode == 0:
            return r.stdout.strip()
    except Exception:
        pass
    return "local"


def _build_case_milestones(cases):
    by_date = Counter()
    for c in cases:
        dt = c.get("date", "")
        if len(dt) == 10 and dt[4] == "-" and dt[7] == "-":
            by_date[dt] += 1
    milestones = []
    running = 0
    for dt in sorted(by_date):
        running += by_date[dt]
        milestones.append({
            "date": dt,
            "label": f"{running} cases",
            "delta": by_date[dt],
        })
    return milestones


def render_project_gantt(cases, repo_root=None):
    if repo_root is None:
        repo_root = Path(__file__).resolve().parent
    today = datetime.date.today()
    today_str = today.isoformat()
    head_sha = _get_git_head(repo_root)
    total_cases = len(cases)
    target_cases = 250
    case_pct = min(100, round(total_cases / target_cases * 100))
    case_milestones = _build_case_milestones(cases)

    win_start = _parse_date("2026-06-01")
    win_end = _parse_date("2027-12-31")
    today_pos = _pct_pos(today, win_start, win_end)

    phases = [
        {"id": "p1", "name": "1. Data Collection & Analysis (2015-06.2026)", "status": "done", "kind": "milestone", "start": "2026-06-15", "end": "2026-06-15", "pct": 100, "color": "#a371f7", "note": "Historical baseline from 2015 to 06.2026 (milestone without pre-2026 timescale).", "milestones": [{"date": "2026-06-15", "label": "06.2026 Baseline"}]},
        {"id": "p2", "name": "2. Core Publications on LinkedIn (UAV -> UWE C4)", "status": "done", "kind": "bar", "start": "2026-10-19", "end": "2026-11-28", "pct": 100, "color": "#3fb950", "note": "Doctrinal series from first UAV article (2026-10-19) to UWE C4 (2026-11-28).", "milestones": [{"date": "2026-10-19", "label": "UAV Art."}, {"date": "2026-11-28", "label": "UWE C4"}]},
        {"id": "p3", "name": "3. Public Validation & Peer Review", "status": "active", "kind": "bar", "start": "2026-10-19", "end": today_str, "pct": 80, "color": "#d29922", "note": "Public critique and peer feedback from first publication through today (80% complete).", "milestones": []},
        {"id": "p4", "name": "4. Classifier Prototype (UWE Expertise -> 1st Commit)", "status": "done", "kind": "bar", "start": "2026-10-19", "end": "2026-10-25", "pct": 100, "color": "#3fb950", "note": "From first UWE Expertise chat (2026-10-19) to initial repository commit (2026-10-25).", "milestones": [{"date": "2026-10-25", "label": "1st commit"}]},
        {"id": "p5", "name": "5. Canonical Public Web Portal (External Audit)", "status": "active", "kind": "bar", "start": "2026-10-25", "end": today_str, "pct": 85, "color": "#58a6ff", "note": f"GitHub Pages portal auto-updated on every commit (HEAD: {head_sha}).", "milestones": [{"date": today_str, "label": f"HEAD {head_sha}"}]},
        {"id": "p6", "name": "6. Deterministic Pipelines Research (Hybrid IDE)", "status": "active", "kind": "bar", "start": "2026-09-01", "end": today_str, "pct": 90, "color": "#38bdf8", "note": "Hybrid IDE kernel, Enclave daemon, HMAC passports & release gates.", "milestones": [{"date": "2026-09-15", "label": "v0.8"}, {"date": "2026-10-20", "label": "v0.9"}, {"date": "2026-11-25", "label": "v0.9.13"}]},
        {"id": "p7", "name": "7. C4 Cyber-Officer Env (Fallout4-STDFUA)", "status": "done", "kind": "bar", "start": "2026-07-01", "end": "2026-12-02", "pct": 100, "color": "#ec4899", "note": "Biometric fail-safe & command loop completed at start of chat 441ba8af-7268-4ef7-a0e7-9bc603ad7cfa (2026-12-02).", "milestones": [{"date": "2026-08-15", "label": "v0.5"}, {"date": "2026-10-30", "label": "v1.0"}, {"date": "2026-12-02", "label": "Chat 441ba8af"}]},
        {"id": "p8", "name": f"8. Taxonomy & HAL Validation ({total_cases}/250 cases)", "status": "active", "kind": "bar", "start": "2026-10-25", "end": "2027-01-31", "pct": case_pct, "color": "#58a6ff", "note": f"Auto-computed from CASES_DATA on every build: {total_cases} validated platforms toward 250 target.", "milestones": case_milestones + [{"date": "2027-01-31", "label": "Target: 250"}]},
        {"id": "p9", "name": "9. HAL Contract Unification", "status": "planned", "kind": "bar", "start": "2027-02-01", "end": "2027-03-15", "pct": 0, "color": "#8b949e", "note": "Starts after reaching 250 validated empirical cases.", "milestones": []},
        {"id": "p10", "name": "10. Online Taxonomy Server (Public User Cases)", "status": "planned", "kind": "bar", "start": "2027-02-01", "end": "2027-03-31", "pct": 0, "color": "#8b949e", "note": "Public submission & verification server launched after 250 cases.", "milestones": []},
        {"id": "p11", "name": "11. EAL Contract Unification", "status": "planned", "kind": "bar", "start": "2027-03-16", "end": "2027-04-30", "pct": 0, "color": "#8b949e", "note": "Environmental Abstraction Layer unification following HAL.", "milestones": []},
        {"id": "p12", "name": "12. C4 Cyber-Officer Planning Contracts (C4 CO)", "status": "planned", "kind": "bar", "start": "2027-05-01", "end": "2027-06-15", "pct": 0, "color": "#8b949e", "note": "Standardized contracts for C4 Cyber-Officer operational planning.", "milestones": []},
        {"id": "p13", "name": "13. Operational Contracts Construction", "status": "planned", "kind": "bar", "start": "2027-06-16", "end": "2027-07-31", "pct": 0, "color": "#8b949e", "note": "Follows C4 CO planning contracts.", "milestones": []},
        {"id": "p14", "name": "14. Known Operational Cases Validation", "status": "planned", "kind": "bar", "start": "2027-08-01", "end": "2027-09-30", "pct": 0, "color": "#8b949e", "note": "Replay and validation against documented operational cases.", "milestones": []},
        {"id": "p15", "name": "15. Field Prototype (Real-Time Operational Cases)", "status": "planned", "kind": "bar", "start": "2027-10-01", "end": "2027-12-31", "pct": 0, "color": "#8b949e", "note": "Live field prototype evaluating real-time operational cases.", "milestones": []},
    ]

    q = chr(34)
    months = []
    cur = win_start
    while cur <= win_end:
        pos = _pct_pos(cur, win_start, win_end)
        lbl = cur.strftime("%b %y")
        months.append(f"<span class={q}gantt-tick{q} style={q}left:{pos:.2f}%;{q}>{lbl}</span>")
        if cur.month == 12:
            cur = datetime.date(cur.year + 1, 1, 1)
        else:
            cur = datetime.date(cur.year, cur.month + 1, 1)

    rows_html = []
    for p in phases:
        s_d = _parse_date(p["start"])
        e_d = _parse_date(p["end"])
        left = _pct_pos(s_d, win_start, win_end)
        right = _pct_pos(e_d, win_start, win_end)
        width = max(1.2, right - left)
        data_json = html.escape(json.dumps(p, ensure_ascii=False))

        ms_html = ""
        if p["kind"] != "milestone":
            for m in p["milestones"]:
                md = _parse_date(m["date"])
                mp = _pct_pos(md, win_start, win_end)
                ms_title = html.escape(m["date"] + ": " + m["label"])
                ms_html += f"<span class={q}gantt-ms{q} style={q}left:{mp:.2f}%;{q} title={q}{ms_title}{q}></span>"

        col = p["color"]
        if p["kind"] == "milestone":
            note_esc = html.escape(p["note"])
            bar_html = f"<div class={q}gantt-ms-main{q} style={q}left:{left:.2f}%; background:{col};{q} title={q}{note_esc}{q}></div><span class={q}gantt-ms-text{q} style={q}left:{left + 1.4:.2f}%;{q}>&#9670; 06.2026</span>"
        else:
            fill_w = str(p["pct"])
            title_txt = html.escape(p["name"] + " | " + p["start"] + " -> " + p["end"] + " (" + fill_w + "%)")
            bar_html = f"<div class={q}gantt-bar{q} style={q}left:{left:.2f}%; width:{width:.2f}%; background:{col}33; border-color:{col};{q} title={q}{title_txt}{q}><div class={q}gantt-bar-fill{q} style={q}width:{fill_w}%; background:{col};{q}></div><span class={q}gantt-bar-label{q}>{fill_w}%</span></div>"

        badge_cls = "gantt-st-" + p["status"]
        st_txt = {"done": "DONE", "active": "ACTIVE", "planned": "PLANNED"}[p["status"]]
        pname = html.escape(p["name"])
        pst = p["status"]
        rows_html.append(
            f"<div class={q}gantt-row{q} data-status={q}{pst}{q} data-phase={q}{data_json}{q}>"
            f"<div class={q}gantt-label{q}><span class={q}gantt-badge {badge_cls}{q}>{st_txt}</span>"
            f"<span class={q}gantt-name{q}>{pname}</span></div>"
            f"<div class={q}gantt-track{q}>{bar_html}{ms_html}"
            f"<div class={q}gantt-today{q} style={q}left:{today_pos:.2f}%;{q}></div></div></div>"
        )

    return f"""<section class="gantt-wrap" id="project-roadmap">
  <style>
    .gantt-wrap {{ background:var(--surface); border:1px solid var(--border); border-radius:8px; padding:1.25rem; margin-bottom:1.5rem; }}
    .gantt-head {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.75rem; margin-bottom:0.85rem; }}
    .gantt-filters {{ display:flex; gap:0.4rem; flex-wrap:wrap; }}
    .gantt-fbtn {{ background:#0d1117; color:var(--text-muted); border:1px solid var(--border); border-radius:4px; padding:0.25rem 0.6rem; font-size:0.78rem; cursor:pointer; }}
    .gantt-fbtn.active {{ background:#1f6feb; color:#fff; border-color:#1f6feb; }}
    .gantt-scroll {{ overflow-x:auto; padding-bottom:0.5rem; }}
    .gantt-inner {{ min-width:860px; }}
    .gantt-axis {{ display:grid; grid-template-columns:310px 1fr; margin-bottom:0.4rem; font-size:0.7rem; color:var(--text-muted); }}
    .gantt-ticks {{ position:relative; height:18px; border-bottom:1px solid var(--border); }}
    .gantt-tick {{ position:absolute; transform:translateX(-50%); white-space:nowrap; }}
    .gantt-row {{ display:grid; grid-template-columns:310px 1fr; align-items:center; padding:0.32rem 0; border-bottom:1px solid rgba(48,54,61,0.45); cursor:pointer; }}
    .gantt-row:hover {{ background:rgba(88,166,255,0.06); }}
    .gantt-row.hidden {{ display:none; }}
    .gantt-label {{ display:flex; align-items:center; gap:0.45rem; padding-right:0.75rem; font-size:0.78rem; color:#e6edf3; }}
    .gantt-name {{ overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }}
    .gantt-badge {{ font-size:0.65rem; font-weight:700; padding:0.1rem 0.35rem; border-radius:3px; flex-shrink:0; }}
    .gantt-st-done {{ background:#122616; color:#3fb950; border:1px solid #2ea043; }}
    .gantt-st-active {{ background:#1f2d3d; color:#58a6ff; border:1px solid #1f6feb; }}
    .gantt-st-planned {{ background:#21262d; color:#8b949e; border:1px solid #30363d; }}
    .gantt-track {{ position:relative; height:22px; }}
    .gantt-bar {{ position:absolute; top:3px; height:16px; border:1px solid; border-radius:4px; overflow:hidden; }}
    .gantt-bar-fill {{ height:100%; opacity:0.85; }}
    .gantt-bar-label {{ position:absolute; right:4px; top:0; font-size:0.66rem; font-weight:700; color:#fff; line-height:16px; text-shadow:0 1px 2px #000; }}
    .gantt-ms {{ position:absolute; top:7px; width:8px; height:8px; background:#fff; border:1px solid #0d1117; transform:translateX(-50%) rotate(45deg); z-index:3; }}
    .gantt-ms-main {{ position:absolute; top:5px; width:12px; height:12px; transform:translateX(-50%) rotate(45deg); z-index:3; border:1px solid #fff; }}
    .gantt-ms-text {{ position:absolute; top:3px; font-size:0.7rem; color:#d2a8ff; font-weight:700; white-space:nowrap; }}
    .gantt-today {{ position:absolute; top:-4px; bottom:-4px; width:1px; border-left:1px dashed #f85149; z-index:2; pointer-events:none; }}
    .gantt-detail {{ margin-top:0.75rem; background:#0d1117; border:1px solid var(--border); border-radius:6px; padding:0.75rem 1rem; font-size:0.84rem; color:#c9d1d9; }}
  </style>
  <div class="gantt-head">
    <div>
      <strong style="font-size:1rem; color:#fff;">&#128197; UWE Project Roadmap &amp; Execution Gantt Chart</strong>
      <div style="font-size:0.76rem; color:var(--text-muted); margin-top:0.15rem;">Auto-synced on commit <code>{head_sha}</code> &bull; Build date: {today_str} &bull; Cases: <strong>{total_cases}/250</strong> ({case_pct}%)</div>
    </div>
    <div class="gantt-filters">
      <button type="button" class="gantt-fbtn active" data-gf="all">All (15)</button>
      <button type="button" class="gantt-fbtn" data-gf="done">Done</button>
      <button type="button" class="gantt-fbtn" data-gf="active">Active</button>
      <button type="button" class="gantt-fbtn" data-gf="planned">Planned</button>
    </div>
  </div>
  <div class="gantt-scroll">
    <div class="gantt-inner">
      <div class="gantt-axis"><div>Phase</div><div class="gantt-ticks">{"".join(months)}</div></div>
      {"".join(rows_html)}
    </div>
  </div>
  <div class="gantt-detail" id="gantt-detail">Click any phase row to inspect exact dates, progress, release tags, and case-count milestones. Red dashed line = TODAY ({today_str}).</div>
  <script>
    (function() {{
      const btns = document.querySelectorAll(".gantt-fbtn");
      const rows = document.querySelectorAll(".gantt-row");
      const detail = document.getElementById("gantt-detail");
      btns.forEach(b => b.addEventListener("click", () => {{
        btns.forEach(x => x.classList.remove("active"));
        b.classList.add("active");
        const f = b.getAttribute("data-gf");
        rows.forEach(r => {{
          r.classList.toggle("hidden", f !== "all" && r.getAttribute("data-status") !== f);
        }});
      }}));
      rows.forEach(r => r.addEventListener("click", () => {{
        const p = JSON.parse(r.getAttribute("data-phase"));
        const ms = (p.milestones || []).map(m => m.date + " (" + m.label + ")").join(" | ");
        detail.textContent = "";
        const titleEl = document.createElement("strong");
        titleEl.textContent = p.name;
        detail.appendChild(titleEl);
        detail.appendChild(document.createTextNode(" - " + p.start + " -> " + p.end + " (" + p.pct + "%)"));
        detail.appendChild(document.createElement("br"));
        detail.appendChild(document.createTextNode(p.note));
        if (ms) {{
          detail.appendChild(document.createElement("br"));
          detail.appendChild(document.createTextNode("Milestones: " + ms));
        }}
      }}));
    }})();
  </script>
</section>"""
