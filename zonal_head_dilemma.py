"""
THE ZONAL HEAD'S DILEMMA
A 3-Hour Integrative Capstone Simulation
Executive Development Program (EDP) for Scale IV Executives — Canara Bank

Built for IIM Tiruchirappalli | Department of Finance
Streamlit single-file deployment — one instance per team/group.
"""

import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
import io

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="The Zonal Head's Dilemma | EDP Capstone Simulation",
    page_icon="🏦",
    layout="wide",
)

PRIMARY = "#0B3D91"
ACCENT = "#D4A017"

st.markdown(f"""
<style>
.main-title {{ color:{PRIMARY}; font-size:2.1rem; font-weight:800; margin-bottom:0; }}
.sub-title {{ color:{ACCENT}; font-size:1.05rem; font-weight:600; margin-top:0; }}
.brief-box {{ background-color:#F4F6FB; border-left:6px solid {PRIMARY}; padding:1.1rem 1.3rem;
              border-radius:6px; margin-bottom:1rem; }}
.role-box {{ background-color:#FFF8E8; border-left:6px solid {ACCENT}; padding:1.1rem 1.3rem;
             border-radius:6px; margin-bottom:1rem; }}
.framework-tag {{ display:inline-block; background-color:{PRIMARY}; color:white; font-size:0.72rem;
                   padding:2px 10px; border-radius:12px; margin-left:6px; }}
.phase-header {{ background-color:{PRIMARY}; color:white; padding:0.6rem 1rem; border-radius:6px;
                  font-weight:700; font-size:1.15rem; }}
</style>
""", unsafe_allow_html=True)

# ============================================================
# CONFIG DATA
# ============================================================
ROLES = [
    "Zonal Head",
    "Chief Risk & Compliance Officer (CRCO)",
    "Cyber Security & IT Lead",
    "HR / Team Lead",
    "Customer Relationship & CRM Lead",
]

PHASES = [
    "0. Briefing",
    "1. Detection & Triage",
    "2. Cross-Functional Negotiation",
    "3. Resolution & Board Briefing",
    "4. Debrief Dashboard",
]

SCENARIO_BRIEF = """
**9:14 AM, Monday. Sundargarh Zonal Office, Canara Bank.**

Within a single 3-hour window, four pressures have converged on your Zonal leadership team:

1. **Cyber Incident** — The IT helpdesk flags unusual activity on the core banking system.
   Initial signs suggest unauthorised access, first noticed roughly 6 hours ago but never escalated overnight.
   Scope is still unclear — it could be a false alarm, or it could involve customer account data.

2. **Compliance Red Flag** — An internal audit spot-check reveals a ₹45 crore corporate loan was
   sanctioned last month **bypassing the mandatory Zonal Credit Committee review**. The Branch Manager
   responsible is a 15-year veteran with an otherwise clean record and is central to today's crisis response.

3. **Customer / Reputational Flashpoint** — A customer's complaint about being turned away during a
   system outage has gone viral on social media, with commenters speculating that personal data may have
   been exposed in the same incident as (1).

4. **People Issue** — The same Branch Manager, exhausted and under scrutiny, has told HR they are
   considering resigning **today**, mid-crisis.

You have **3 hours** as a Zonal leadership team to detect, decide, negotiate priorities, and present a
unified position to Head Office / the Board. Every decision you make will be evaluated against the
regulatory, ethical, and leadership frameworks covered across the last two days of this program.
"""

ROLE_BRIEFS = {
    "Zonal Head": """You are the integrator. You do not have full technical or compliance detail —
you depend on your team — but final accountability for the Zonal Office rests with you. Head Office
expects **one unified position**, not five disconnected updates.""",

    "Chief Risk & Compliance Officer (CRCO)": """You own the regulatory exposure. Your obligation to
report deviations exists independent of internal relationships or convenience. You are the voice that
must not be diluted by loyalty to colleagues or pressure to protect the Zone's reputation.""",

    "Cyber Security & IT Lead": """You are the only one in the room who understands the technical scope
of the breach. Time-to-containment and evidence preservation are yours to protect — and CERT-In /
regulatory reporting clocks start ticking from the moment of **confirmed** detection, not convenience.""",

    "HR / Team Lead": """You are responsible for the wellbeing and performance of a team operating under
acute stress, including a key manager who is central to resolving the crisis but is also a flight risk.
Your job is to keep the team functional without becoming complicit in silence or unfair treatment.""",

    "Customer Relationship & CRM Lead": """You are the face of the Zone to the customer and the public.
You must protect trust without over-promising, denying prematurely, or breaching confidentiality about
an investigation that is still underway.""",
}

# ============================================================
# PHASE 1 — DETECTION & TRIAGE (role-specific MCQs)
# ============================================================
PHASE1_QUESTIONS = {
    "Zonal Head": [
        {
            "q": "Your Cyber Lead reports a suspected unauthorised access to the core banking system, "
                 "first detected 6 hours ago but not yet escalated. What is your first action?",
            "options": [
                ("Wait for IT to confirm full scope before taking any action.", 0),
                ("Immediately convene a war-room with CRCO and Cyber Lead, and initiate parallel "
                 "escalation to Head Office while investigation continues.", 3),
                ("Instruct IT to fix it quietly and inform Head Office only if media picks it up.", 0),
                ("Delegate the entire decision to the CRCO and wait for their report.", 1),
            ],
            "framework": "Operational Risk Management / Decision-Making & Accountability",
        },
        {
            "q": "The Branch Manager involved in bypassing loan sanctioning norms is one of your best "
                 "performers with a clean 15-year record. What do you do?",
            "options": [
                ("Protect them informally given their track record; handle it \"off the record\".", 0),
                ("Report the deviation through the proper channel immediately regardless of track "
                 "record, while ensuring the manager gets a fair, due-process hearing.", 3),
                ("Delay reporting until the crisis has settled down.", 1),
                ("Publicly reprimand the manager before the investigation is complete.", 1),
            ],
            "framework": "Ethics / Compliance & Assurance",
        },
    ],
    "Chief Risk & Compliance Officer (CRCO)": [
        {
            "q": "You discover the ₹45 crore loan sanction bypassed the mandatory Zonal Credit Committee "
                 "review. What is your immediate obligation?",
            "options": [
                ("File the deviation report per audit protocol within prescribed timelines, regardless "
                 "of your relationship with the Zonal Head.", 3),
                ("Discuss informally with the Zonal Head first and jointly decide whether to report.", 1),
                ("Note it for the next quarterly review cycle.", 0),
                ("Report it only if directly asked by internal audit.", 0),
            ],
            "framework": "Compliance & Assurance",
        },
        {
            "q": "Given suspected exposure of customer data, what is your obligation under the "
                 "Digital Personal Data Protection (DPDP) Act, 2023?",
            "options": [
                ("No obligation unless a customer files a complaint.", 0),
                ("Notify the Data Protection Board and affected customers without unreasonable delay "
                 "once the breach is confirmed to be material.", 3),
                ("Wait 30 days to fully assess impact before notifying anyone.", 0),
                ("Notify only if more than 10,000 customers are affected.", 1),
            ],
            "framework": "Digital Data Protection (DPDP Act, 2023)",
        },
    ],
    "Cyber Security & IT Lead": [
        {
            "q": "What is your first technical action on detecting suspected unauthorised access?",
            "options": [
                ("Isolate/contain the affected systems immediately and preserve logs and evidence, "
                 "then begin scoping the breach.", 3),
                ("Run a full system-wide reboot immediately.", 0),
                ("Continue normal operations while quietly monitoring in the background.", 0),
                ("Wait for the Zonal Head's explicit approval before taking any containment action.", 1),
            ],
            "framework": "Cyber Security",
        },
        {
            "q": "How should you classify severity and decide the escalation timeline for this incident?",
            "options": [
                ("External regulatory escalation is only needed for attacks on public-sector systems.", 0),
                ("Classify based on scope and impact, and escalate per the regulator's mandated "
                 "reporting timeline for reportable cyber incidents.", 3),
                ("Escalate only after the full internal investigation is complete, even if it takes weeks.", 0),
                ("Escalate, but inform Head Office only — skip external regulatory notification.", 1),
            ],
            "framework": "Cyber Security / Compliance & Assurance",
        },
    ],
    "HR / Team Lead": [
        {
            "q": "Your Branch Manager — a key resource in resolving this crisis — says they are "
                 "overwhelmed and considering resigning immediately. What do you do?",
            "options": [
                ("Accept the resignation immediately to avoid further conflict.", 0),
                ("Have an empathetic 1:1 conversation acknowledging the pressure, and jointly design "
                 "an interim support plan — without dismissing the crisis at hand.", 3),
                ("Tell them resignation isn't an option right now and revisit it later.", 1),
                ("Escalate directly to the HR Head without speaking to the manager first.", 1),
            ],
            "framework": "Mentoring / Subordinate Development",
        },
        {
            "q": "Team morale is dropping fast as rumours spread about the breach and the loan issue. "
                 "What's your move?",
            "options": [
                ("Say nothing until an official communication is ready.", 1),
                ("Hold a brief, honest team huddle acknowledging the situation is being handled — "
                 "without disclosing sensitive details — to reduce rumour-driven anxiety.", 3),
                ("Share full details with the team to be \"transparent\".", 0),
                ("Send a generic \"all is well\" email.", 0),
            ],
            "framework": "Communication & Presentation Skills / Managerial Leadership",
        },
    ],
    "Customer Relationship & CRM Lead": [
        {
            "q": "A viral post alleges a customer was denied service and implies their personal data "
                 "may have been exposed. What's your first move?",
            "options": [
                ("Ignore social media — it will die down on its own.", 0),
                ("Acknowledge publicly within a reasonable window with empathy, without confirming "
                 "unverified breach details, while escalating internally for a coordinated response.", 3),
                ("Issue a strong public denial of any data exposure immediately.", 0),
                ("Try to get the post taken down.", 0),
            ],
            "framework": "Customer Relationship Management / Ethics",
        },
        {
            "q": "How do you balance customer trust with an investigation that is still underway?",
            "options": [
                ("Promise full compensation immediately, before the facts are known.", 1),
                ("Provide reassurance of a thorough review and a defined contact channel, without "
                 "over-promising before facts are confirmed.", 3),
                ("Stay completely silent until the investigation formally closes.", 0),
                ("Publicly blame the technology vendor.", 0),
            ],
            "framework": "Customer Relationship Management / Adaptability",
        },
    ],
}

# ============================================================
# PHASE 2 — CROSS-FUNCTIONAL NEGOTIATION (shared, role-inflected)
# ============================================================
PHASE2_PRIORITIES = [
    "Contain and scope the cyber incident",
    "Report the compliance deviation through proper channel",
    "Issue an external/customer communication",
    "Stabilise the team and retain the Branch Manager",
    "Prepare Head Office / Board briefing",
]

PHASE2_STANCE_PROMPT = (
    "Head Office has given the Zonal team 90 minutes to submit **one unified position** covering:\n\n"
    "- **What** gets disclosed externally, **to whom**, and **by when**\n"
    "- **How** the team's limited time and attention will be allocated across the four pressures\n\n"
    "In your role, write a 2–3 sentence negotiating stance: what you will insist on, and what you are "
    "willing to trade off."
)

FACILITATOR_CHECKLIST = [
    "Listened actively to other roles before pushing own priority",
    "Was assertive without being aggressive or dismissive",
    "Grounded arguments in regulatory/ethical fact rather than opinion",
    "Acknowledged trade-offs explicitly rather than avoiding them",
    "Kept the discussion within the time-box",
]

# ============================================================
# PHASE 3 — RESOLUTION & BOARD BRIEFING
# ============================================================
BOARD_BRIEFING_PROMPT = (
    "Draft the **5-minute Board Briefing** your Zonal team will deliver. It should cover, at minimum:\n\n"
    "1. Current status of all four issues\n"
    "2. Immediate actions taken / committed to, with owners and timelines\n"
    "3. Regulatory/compliance position (what has been / will be reported, and when)\n"
    "4. Customer communication position\n"
    "5. People/team stabilisation plan\n"
    "6. What you are asking the Board for (support, resources, or a decision)"
)

ACCOUNTABILITY_PROMPT = (
    "Write a short **personal accountability statement** (2–4 sentences): what you specifically "
    "own the outcome of, and what you would do differently if this recurred."
)

BRIEFING_KEYWORDS = {
    "Cyber Security": ["cyber", "breach", "contain", "isolat", "log", "system"],
    "DPDP Act": ["dpdp", "data protection", "consent", "notif"],
    "Compliance & Assurance": ["compliance", "audit", "committee", "sanction", "regulat"],
    "Operational Risk Management": ["risk", "control", "process", "escalat"],
    "Ethics": ["ethic", "fair", "due process", "transparen", "integrity"],
    "Communication": ["communicat", "customer", "public", "media", "message"],
    "Leadership / Mentoring": ["team", "mentor", "morale", "support", "manager"],
    "Decision-Making & Accountability": ["own", "accountab", "decision", "timeline", "responsib"],
}

# ============================================================
# SESSION STATE INIT
# ============================================================
def init_state():
    defaults = {
        "team_name": "",
        "role": ROLES[0],
        "phase_idx": 0,
        "p1_answers": {},       # role -> list of selected option indices
        "p1_scores": {},        # role -> total points
        "p2_priority_rank": {}, # role -> ordered list
        "p2_stance": {},        # role -> text
        "p2_checklist": {item: False for item in FACILITATOR_CHECKLIST},
        "p3_briefing": "",
        "p3_accountability": {},# role -> text
        "facilitator_mode": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("### 🏦 Simulation Controls")
    st.session_state.team_name = st.text_input("Team / Group Name", value=st.session_state.team_name)
    st.session_state.role = st.selectbox("Your Role", ROLES, index=ROLES.index(st.session_state.role))
    st.markdown("---")
    st.markdown("### Navigate Phases")
    for i, p in enumerate(PHASES):
        if st.button(p, key=f"nav_{i}", use_container_width=True,
                     type="primary" if i == st.session_state.phase_idx else "secondary"):
            st.session_state.phase_idx = i
    st.markdown("---")
    st.session_state.facilitator_mode = st.checkbox("👩‍🏫 Facilitator / Debrief View",
                                                       value=st.session_state.facilitator_mode)
    st.caption("Facilitator view reveals the scoring rubric and model answers — "
               "use only for debrief, not during live play.")

phase_idx = st.session_state.phase_idx
role = st.session_state.role

st.markdown('<p class="main-title">The Zonal Head\'s Dilemma</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Capstone Integrative Simulation · EDP for Scale IV Executives</p>',
            unsafe_allow_html=True)
st.markdown("---")

# ============================================================
# PHASE 0 — BRIEFING
# ============================================================
if phase_idx == 0:
    st.markdown('<div class="brief-box">' + SCENARIO_BRIEF.replace("\n", "<br>") + '</div>',
                unsafe_allow_html=True)
    st.markdown(f'<div class="role-box"><b>Your Role — {role}</b><br><br>{ROLE_BRIEFS[role]}</div>',
                unsafe_allow_html=True)
    st.info("⏱️ Suggested timing: **10 minutes** briefing, then move to Phase 1 using the sidebar.")

# ============================================================
# PHASE 1 — DETECTION & TRIAGE
# ============================================================
elif phase_idx == 1:
    st.markdown('<p class="phase-header">Phase 1 · Detection & Triage (≈50 minutes)</p>',
                unsafe_allow_html=True)
    st.write("")
    st.markdown(f'<div class="role-box"><b>{role}</b> — {ROLE_BRIEFS[role]}</div>', unsafe_allow_html=True)

    questions = PHASE1_QUESTIONS[role]
    answers = st.session_state.p1_answers.get(role, [None] * len(questions))

    for qi, item in enumerate(questions):
        st.markdown(f"**Q{qi+1}. {item['q']}**")
        st.markdown(f'<span class="framework-tag">{item["framework"]}</span>', unsafe_allow_html=True)
        opts = [o[0] for o in item["options"]]
        default_idx = answers[qi] if answers[qi] is not None else 0
        choice = st.radio("Select the best course of action:", opts, index=default_idx,
                           key=f"p1_{role}_{qi}", label_visibility="collapsed")
        answers[qi] = opts.index(choice)
        if st.session_state.facilitator_mode:
            for oi, (text, pts) in enumerate(item["options"]):
                marker = "✅" if pts == 3 else ("⚠️" if pts >= 1 else "❌")
                st.caption(f"{marker} ({pts} pts) {text}")
        st.markdown("---")

    st.session_state.p1_answers[role] = answers

    if st.button("💾 Save Phase 1 Responses", type="primary"):
        score = sum(questions[i]["options"][a][1] for i, a in enumerate(answers) if a is not None)
        st.session_state.p1_scores[role] = score
        st.success(f"Saved. {role} scored {score} / {3 * len(questions)} on Phase 1.")

# ============================================================
# PHASE 2 — CROSS-FUNCTIONAL NEGOTIATION
# ============================================================
elif phase_idx == 2:
    st.markdown('<p class="phase-header">Phase 2 · Cross-Functional Negotiation (≈50 minutes)</p>',
                unsafe_allow_html=True)
    st.write("")
    st.markdown(PHASE2_STANCE_PROMPT)

    st.markdown("**Rank your priorities (drag order matters conceptually — list in your intended order):**")
    rank_choice = st.multiselect(
        "Select in priority order (first = highest priority):",
        PHASE2_PRIORITIES,
        default=st.session_state.p2_priority_rank.get(role, []),
        key=f"p2_rank_{role}",
    )
    st.session_state.p2_priority_rank[role] = rank_choice

    stance_text = st.text_area(
        "Your negotiating stance:",
        value=st.session_state.p2_stance.get(role, ""),
        height=120,
        key=f"p2_stance_{role}",
    )
    st.session_state.p2_stance[role] = stance_text

    st.markdown("---")
    st.markdown("#### 👩‍🏫 Facilitator Observation Checklist")
    st.caption("To be completed by the facilitator observing the live negotiation, not by participants.")
    for item in FACILITATOR_CHECKLIST:
        st.session_state.p2_checklist[item] = st.checkbox(
            item, value=st.session_state.p2_checklist[item], key=f"chk_{item}"
        )

    if st.button("💾 Save Phase 2 Responses", type="primary"):
        st.success(f"Saved negotiation stance and priorities for {role}.")

# ============================================================
# PHASE 3 — RESOLUTION & BOARD BRIEFING
# ============================================================
elif phase_idx == 3:
    st.markdown('<p class="phase-header">Phase 3 · Resolution & Board Briefing (≈50 minutes)</p>',
                unsafe_allow_html=True)
    st.write("")
    st.markdown(BOARD_BRIEFING_PROMPT)
    st.session_state.p3_briefing = st.text_area(
        "Team Board Briefing (one shared draft — Zonal Head typically consolidates):",
        value=st.session_state.p3_briefing, height=220,
    )

    st.markdown("---")
    st.markdown(ACCOUNTABILITY_PROMPT)
    acc_text = st.text_area(
        f"Personal accountability statement — {role}:",
        value=st.session_state.p3_accountability.get(role, ""), height=100, key=f"p3_acc_{role}",
    )
    st.session_state.p3_accountability[role] = acc_text

    if st.button("💾 Save Phase 3 Responses", type="primary"):
        st.success("Saved. Proceed to the Debrief Dashboard when all teams are ready to present.")

# ============================================================
# PHASE 4 — DEBRIEF DASHBOARD
# ============================================================
elif phase_idx == 4:
    st.markdown('<p class="phase-header">Phase 4 · Debrief Dashboard</p>', unsafe_allow_html=True)
    st.write("")

    if not st.session_state.p1_scores:
        st.warning("No Phase 1 scores saved yet. Complete Phase 1 for at least one role first.")
    else:
        # Build framework coverage scores
        framework_totals = {}
        framework_max = {}
        for r, answers in st.session_state.p1_answers.items():
            qs = PHASE1_QUESTIONS[r]
            for i, a in enumerate(answers):
                if a is None:
                    continue
                fw = qs[i]["framework"]
                pts = qs[i]["options"][a][1]
                framework_totals[fw] = framework_totals.get(fw, 0) + pts
                framework_max[fw] = framework_max.get(fw, 0) + 3

        cats = list(framework_totals.keys())
        vals = [round(100 * framework_totals[c] / framework_max[c], 0) if framework_max[c] else 0
                for c in cats]

        col1, col2 = st.columns([1.3, 1])
        with col1:
            st.markdown("#### Phase 1 Scores by Role")
            for r, s in st.session_state.p1_scores.items():
                max_s = 3 * len(PHASE1_QUESTIONS[r])
                st.progress(s / max_s if max_s else 0, text=f"{r}: {s}/{max_s}")

            st.markdown("#### Framework Coverage (%)")
            if cats:
                fig = go.Figure()
                fig.add_trace(go.Scatterpolar(r=vals, theta=cats, fill='toself',
                                               name=st.session_state.team_name or "Team"))
                fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                                   showlegend=False, height=420)
                st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### Phase 2 — Negotiation Behaviours Observed")
            for item, checked in st.session_state.p2_checklist.items():
                st.write(("✅ " if checked else "⬜ ") + item)

            st.markdown("#### Phase 3 — Board Briefing Coverage Check")
            briefing_lower = st.session_state.p3_briefing.lower()
            for fw, kws in BRIEFING_KEYWORDS.items():
                covered = any(kw in briefing_lower for kw in kws)
                st.write(("✅ " if covered else "❌ ") + fw)

        st.markdown("---")
        st.markdown("#### 📥 Download Full Simulation Report")

        report_lines = [
            f"THE ZONAL HEAD'S DILEMMA — Simulation Report",
            f"Team: {st.session_state.team_name or 'Unnamed'}",
            f"Generated: {datetime.now().strftime('%d %b %Y, %H:%M')}",
            "=" * 60, "",
            "PHASE 1 — DETECTION & TRIAGE", "-" * 40,
        ]
        for r, answers in st.session_state.p1_answers.items():
            qs = PHASE1_QUESTIONS[r]
            report_lines.append(f"\nRole: {r}  (Score: {st.session_state.p1_scores.get(r, 'n/a')})")
            for i, a in enumerate(answers):
                if a is None:
                    continue
                report_lines.append(f"  Q{i+1}: {qs[i]['q']}")
                report_lines.append(f"    Chosen: {qs[i]['options'][a][0]} ({qs[i]['options'][a][1]} pts)")
                report_lines.append(f"    Framework: {qs[i]['framework']}")

        report_lines += ["", "PHASE 2 — CROSS-FUNCTIONAL NEGOTIATION", "-" * 40]
        for r, stance in st.session_state.p2_stance.items():
            report_lines.append(f"\nRole: {r}")
            report_lines.append(f"  Priorities: {', '.join(st.session_state.p2_priority_rank.get(r, []))}")
            report_lines.append(f"  Stance: {stance}")
        report_lines.append("\nFacilitator-observed behaviours:")
        for item, checked in st.session_state.p2_checklist.items():
            report_lines.append(f"  [{'x' if checked else ' '}] {item}")

        report_lines += ["", "PHASE 3 — RESOLUTION & BOARD BRIEFING", "-" * 40]
        report_lines.append(f"\nBoard Briefing:\n{st.session_state.p3_briefing}")
        report_lines.append("\nAccountability Statements:")
        for r, acc in st.session_state.p3_accountability.items():
            report_lines.append(f"  {r}: {acc}")

        report_text = "\n".join(report_lines)
        st.download_button(
            "⬇️ Download Report (.txt)",
            data=io.BytesIO(report_text.encode("utf-8")),
            file_name=f"zonal_head_dilemma_{(st.session_state.team_name or 'team').replace(' ', '_')}.txt",
            mime="text/plain",
        )

    st.markdown("---")
    st.markdown("#### 🎯 Facilitator Debrief Talking Points")
    st.markdown("""
- **Cyber Security & DPDP**: Did the team recognise that containment and regulatory-notification
  clocks start at *detection*, not at *convenience*?
- **Compliance & Ethics**: Was the loan-sanction deviation reported on its own merits, independent of
  the Branch Manager's track record or the Zonal Head's relationship with them?
- **Operational Risk**: Was the war-room/escalation pattern proactive or reactive?
- **Leadership & Mentoring**: Did HR's response stabilise the team without becoming complicit in silence?
- **Communication & CRM**: Did the public-facing response balance empathy against premature
  confirmation or denial?
- **Decision-Making & Accountability**: Do the individual accountability statements show genuine
  ownership, or diffusion of responsibility?
- **Change/Adaptability**: How did the team's Day-3 priorities compare to their Day-1 assumptions —
  did they show real synthesis across the program, or just repeat Day-1 vocabulary?
""")

st.markdown("---")
st.caption("EDP Capstone Simulation · Designed for IIM Tiruchirappalli, Department of Finance · "
           "Deploy one instance per team/breakout group.")
