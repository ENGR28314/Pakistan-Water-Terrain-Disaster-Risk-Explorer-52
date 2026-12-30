"""CPEC Secretariat section: Pakistan-China high-level track (2026-2027).
Text and figures as supplied by the project owner; web-link residue from the source text removed."""
import pandas as pd
import streamlit as st
import plotly.express as px

NAME = "🇨🇳 CPEC Secretariat"

B2B = pd.DataFrame([
    ("3rd Edition (Islamabad)", "January 2026", "Agriculture & Agro-processing",
     "4 Joint Ventures & 39 MoUs covering hybrid seeds, dairy, meat processing and farm mechanization.", 39),
    ("4th Edition (Lahore)", "May 2026", "Home Appliances, Electricals & BESS",
     "56 MoUs focused on local component manufacturing and battery energy storage systems (BESS).", 56),
    ("5th Edition (Hangzhou)", "24 May 2026", "ICT, FinTech, BESS & Agriculture",
     "164 MoUs & Framework Agreements across 650 participating Pakistani and Chinese enterprises.", 164),
    ("6th Edition (Islamabad)", "16–17 July 2026", "Pharma, Biotech & Healthcare",
     "106 MoUs valued at ~$1.44 billion, anchored by a $200M+ vaccine/biotech pact "
     "(Lucky Core Industries & HuaHui Health) and three $50M vaccine MoUs.", 106),
], columns=["Conference edition & venue", "Date (2026)", "Priority sectors", "Key outcomes & agreements", "MoUs"])

MILESTONES = pd.DataFrame([
    ("Islamabad Conclave 2026", "9 Dec 2026", "China-Pakistan Study Centre (ISSI)",
     "Chinese DCM Shi Yuanqiang; SCO National Coordinator Amb. Khalil ur Rahman Hashmi; former Ambassadors "
     "Naghmana Hashmi & Masood Khalid; Prof. Dr. Zhang Wei (Fudan Univ.)",
     "Evaluated regional security, SCO chairmanship synergies, and CPEC 2.0 strategic durability."),
    ("Senate Seminar & Exhibition", "14 Dec 2026", "Senate of Pakistan (Parliament House)",
     "Senate Chairman Syed Yousaf Raza Gilani; Sen. Sherry Rehman; Chinese Ambassador Jiang Zaidong",
     "Highlighted expanding cooperation from infrastructure into space exploration, science, and higher education."),
    ("Parliamentary & Media Talks", "Late Dec 2026", "Senate Secretariat & PTV",
     "Senate Chairman Syed Yousaf Raza Gilani; Advisor Misbah Khar; Gan Yi (Director, Guangxi Radio & TV Station)",
     "Finalized PTV–GXRTV joint documentary co-productions commemorating 75 years of bilateral ties."),
], columns=["Event", "Date", "Host / organizer", "Key Pakistani & Chinese officials", "Primary outcomes"])


def render():
    st.header(NAME)
    st.caption("Pakistan–China High-Level Track (2026–2027). Content as supplied by the project owner; "
               "not independently verified, and I have not re-checked the dates or figures against primary sources.")

    tabs = st.tabs(["1. High-level track", "2. CPEC 2.0 B2B deliverables",
                    "3. 2027 Islamabad SCO Summit", "4. 75th-anniversary milestones", "5. Sources"])

    with tabs[0]:
        st.subheader("Pakistan–China High-Level Track (2026–2027)")
        st.write(
            "Rather than a single standalone bilateral summit in 2026, Pakistan–China engagement operated across "
            "three interconnected tracks: **75th-anniversary diplomatic commemorations**, **sector-focused CPEC 2.0 "
            "B2B investment conferences**, and **multilateral preparations for the 2027 SCO Heads of State Summit "
            "in Islamabad**.")
        st.write(
            "Across these tracks, leadership discussions led by Prime Minister Shehbaz Sharif, President Asif Ali "
            "Zardari, Senate Chairman Syed Yousaf Raza Gilani, Chinese President Xi Jinping, and Premier Li Qiang "
            "have transitioned the partnership from state-led infrastructure toward private-sector joint ventures, "
            "technological innovation, and regional connectivity.")
        c = st.columns(3)
        c[0].metric("B2B conference editions (2026)", len(B2B))
        c[1].metric("SCO Heads of State Summit", "Aug–Sep 2027")
        c[2].metric("Diplomatic relations since", "May 1951")
        st.markdown(
            "- **Track 1 — 75th-anniversary commemorations:** three Islamabad events in December 2026.\n"
            "- **Track 2 — CPEC 2.0 B2B conferences:** four editions across Islamabad, Lahore and Hangzhou.\n"
            "- **Track 3 — SCO 2027 preparations:** Pakistan's 2026–2027 chairmanship cycle.")

    with tabs[1]:
        st.subheader("1. CPEC 2.0 Economic & B2B Investment Deliverables (2026)")
        st.write(
            "Aligned with Pakistan's **URAAN 5Es** framework and China's **15th Five-Year Plan (2026–2030)**, the "
            "2026 B2B series shifted focus toward industrial localization, technology transfer, and commercial "
            "joint ventures.")
        st.dataframe(B2B.drop(columns="MoUs"), use_container_width=True, hide_index=True)
        fig = px.bar(B2B, x="Conference edition & venue", y="MoUs", text="MoUs", color="Priority sectors",
                     title="MoUs / agreements reported per B2B edition (the 3rd edition also produced 4 joint ventures)")
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.caption(f"The MoU counts shown sum to {int(B2B['MoUs'].sum())} (simple addition of the four figures above; "
                   "the 5th edition's 164 includes framework agreements).")
        st.info("**Expanded strategic scope:** following the **12 October 2026 High-Level Forum in Islamabad**, "
                "both countries formally integrated artificial intelligence (AI), governance, human resource "
                "training, space cooperation, and Gwadar blue-economy development into the CPEC 2.0 framework.")

    with tabs[2]:
        st.subheader("2. 2027 Islamabad SCO Summit & Pakistan's Chairmanship Agenda")
        st.write("After assuming the 2026–2027 Shanghai Cooperation Organisation (SCO) chairmanship following the "
                 "September 2026 Bishkek Summit, Islamabad is serving as the primary multilateral venue for "
                 "Sino-Pak regional coordination.")
        a, b = st.columns(2)
        with a:
            st.markdown("**Schedule & venue**")
            st.write("The SCO Council of Heads of State Summit is scheduled for **August–September 2027** at the "
                     "upgraded **Jinnah Convention Centre, Islamabad**.")
            st.markdown("**Chairmanship theme**")
            st.success("“Turning Vision into Action: Connectivity, Innovation and Shared Prosperity.”")
            st.markdown("**Preparatory progress**")
            st.write("Pakistan formally launched its chairmanship cycle by hosting the first SCO Council of National "
                     "Coordinators meeting in Islamabad (**27–30 September 2026**) with all ten member states.")
        with b:
            st.markdown("**Core policy pillars**")
            st.markdown(
                "- **Trade & financial integration:** advancing Central Asia–Arabian Sea transit corridors, "
                "expanding local-currency trade settlements, and progressing talks on an SCO Development Bank.\n"
                "- **Innovation & resilience:** prioritizing digital economy/AI, renewable energy, poverty "
                "alleviation, public health, and climate/disaster management.\n"
                "- **Security & cultural tracks:** Pakistan is concurrently chairing the SCO Regional Anti-Terrorist "
                "Structure (RATS), while Lahore serves as the SCO Tourism and Cultural Capital (2026–2027).")

    with tabs[3]:
        st.subheader("3. December 2026 75th-Anniversary Diplomatic Milestones")
        st.write("Concluding the 75th anniversary of diplomatic relations (established May 1951), three major events "
                 "in Islamabad underscored institutional, parliamentary, and media alignment.")
        st.dataframe(MILESTONES, use_container_width=True, hide_index=True)
        for _, r in MILESTONES.iterrows():
            with st.expander(f"{r['Event']} — {r['Date']}"):
                st.markdown(f"**Host / organizer:** {r['Host / organizer']}")
                st.markdown(f"**Officials:** {r['Key Pakistani & Chinese officials']}")
                st.markdown(f"**Outcome:** {r['Primary outcomes']}")

    with tabs[4]:
        st.subheader("Sources")
        st.write("The supplied text attributes its statements to the following bodies. No web addresses were "
                 "included, so none are linked here.")
        st.dataframe(pd.DataFrame([
            ("CPEC Secretariat", "CPEC 2.0 framework integration; SCO 2027 summit venue and preparations"),
            ("Pakistan Embassy Beijing", "2026 B2B conference series and URAAN 5Es / 15th Five-Year Plan alignment"),
            ("Ministry of Foreign Affairs, Pakistan", "SCO chairmanship 2026–2027"),
            ("SCO Secretariat", "First Council of National Coordinators meeting"),
            ("Press Information Department (PID)", "Senate seminar & exhibition, 14 Dec 2026"),
        ], columns=["Attributed to", "Used for"]), use_container_width=True, hide_index=True)
