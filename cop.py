"""COP (Conference of Parties) section: Pakistan's climate negotiation record, NDC 3.0 needs,
climate funds and Article 6 carbon-market strategy. Text and figures as supplied by the project owner."""
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

NAME = "🌐 COP (Conference of Parties)"

TRACK = pd.DataFrame([
    ("COP1–COP20", "1995–2014", "Various",
     "Negotiated with G77 & China and LMDC on Common But Differentiated Responsibilities; held no binding cuts under the Kyoto Protocol; backed the creation of the GCF (COP16) and the Warsaw Loss & Damage Mechanism (COP19).",
     "Backed the developing-world demand for $100B/year in global climate finance by 2020."),
    ("COP21–COP26", "2015–2021", "Various",
     "Ratified the Paris Agreement; submitted first INDC (20% conditional cut) and updated NDC (2021: 50% cut by 2030 - 15% unconditional, 35% conditional); pushed for the Glasgow Dialogue on Loss & Damage.",
     "Quantified $101B needed for the 2030 energy transition and $7–14B/year for adaptation."),
    ("COP27", "2022", "Sharm el-Sheikh",
     "Chaired G77 & China after the 2022 floods ($30B+ damages) and led negotiations that secured the historic decision to establish the Loss and Damage Fund.",
     "Geneva flood pledges reached ~$10B ($2.8B of $6.4B in project pledges disbursed by Aug 2025)."),
    ("COP28", "2023", "Dubai",
     "Secured Day-1 operationalization of the Loss & Damage Fund and backed the first Global Stocktake on transitioning away from fossil fuels.",
     "Launched the $77.8M Recharge Pakistan project; global Loss & Damage pledges hit ~$700M+."),
    ("COP29", "2024", "Baku",
     "Pushed for the New Collective Quantified Goal (NCQG) and finalized Article 6 carbon market rules.",
     "Developed nations agreed to mobilize at least $300B/year by 2035 (within a $1.3T roadmap)."),
    ("COP30", "2025", "Belém",
     "Negotiated around the 59 Belém Adaptation Indicators and presented NDC 3.0 (targeting a 50% cut by 2035: 17% unconditional, 33% conditional; 62% renewable capacity).",
     "Quantified Pakistan's total NDC 3.0 need at $565.7B through 2035; global call to triple adaptation finance."),
    ("COP31", "2026", "Antalya (Türkiye), 9–20 Nov",
     "Secured 4 Article 6 decisions (routing a share of UN credit proceeds to the Adaptation Fund), co-convened the Mountain & Cryosphere Agenda, and launched NIGRAAN (Geo-AI early warning).",
     "Global $120B adaptation target deferred to 2027; FRLD held $485.8M with zero payouts by mid-2026."),
], columns=["Summit era", "Years", "Host city", "Key negotiation milestones & deliverables", "Financing figures & commitments"])

NDC = pd.DataFrame([
    ("Power & Energy Supply", 137.5, 163.7, "62% renewable capacity (38,472 MW), 69% clean energy (43,202 MW), grid modernization, distributed solar."),
    ("Disaster Risk Preparedness & Resilience", 139.1, 139.1, "Early warning systems, flood protection infrastructure, GLOF defenses, community DRR."),
    ("Transport & E-Mobility", 92.6, 92.6, "30% EV share in new sales by 2030, 3,000+ charging stations, mass transit."),
    ("Water, Sanitation & Irrigation", 89.5, 89.6, "Climate-resilient irrigation, groundwater recharge, wetland restoration, universal WASH access."),
    ("Agriculture, Forestry, Industry & Waste (remainder)", 80.8, 107.0, "Climate-smart farming, Ten Billion Tree Tsunami continuation, industrial efficiency, methane/waste-to-energy capture."),
], columns=["Sector", "Low ($B)", "High ($B)", "Main measures"])

GCF = pd.DataFrame([
    ("Single-country", "Recharge Pakistan", "FP207", "$66M GCF / $77.8M total", "WWF"),
    ("Single-country", "GLOF-II", "FP018", "$36.96M", "UNDP"),
    ("Single-country", "Indus Basin Agriculture", "FP108", "$35M", "FAO"),
    ("Single-country", "Green BRT Karachi", "FP085", "—", "ADB"),
    ("Single-country", "Distributed Solar", "SAP024", "$10M", "JS Bank"),
    ("Single-country", "KP Climate Resilience", "SAP039", "$8.8M GCF / $9.8M total", "WFP"),
    ("Single-country", "Acumen Climate Fund", "FP229", "—", "Acumen"),
    ("Multi-country", "Glaciers to Farms (regional program)", "FP283", "$250M", "ADB"),
    ("Multi-country", "Community Resilience Partnership Program", "FP215", "—", "ADB"),
    ("Multi-country", "IFC Facility", "FP254", "—", "IFC"),
], columns=["Type", "Project", "GCF ID", "Financing", "Accredited entity"])

ART6_SECTORS = [
    ("Waste & landfill methane", "A6.4-AMM-001", "e.g. Lahore's Lakhodair Landfill pilot under SPAR6C"),
    ("Renewable energy", "A6.4-AMM-003", "grid-connected solar/wind such as Zhenfa 100 MW Solar and Indus Wind"),
    ("Clean cooking & biogas", "A6.4-AMM-004 / 005", "household digesters and efficient cookstoves"),
    ("Industrial decarbonization", "A6.4-AMM-002", "N₂O abatement, waste heat recovery, clinker substitution in cement/fertilizer"),
    ("Agriculture, forestry & blue carbon", "Verified ARR, mangroves, AWD rice", "eligible under MoCC rules, but excluded from Norway's call (Indus Delta mangroves, ARR, AWD rice)"),
]
STEPS = pd.DataFrame([
    (1, "Project Idea Note (PIN)", "Submit via the MoCC PIN template with safeguards and provincial details."),
    (2, "Letter of Intent (LoI)", "Issued by MoCC&EC and logged in the National Carbon Registry."),
    (3, "PDD & validation", "Complete a Project Design Document and independent third-party validation within 2 years (extendable by 180 days)."),
    (4, "Letter of Authorization (LoA)", "Submit validated PDD, sustainable development checklist and provincial EPA NOCs (15-working-day completeness screening)."),
    (5, "Verification & transfer", "Complete third-party verification for ITMO transfer with corresponding adjustments."),
], columns=["Step", "Stage", "What is required"])


def render():
    st.title("🌐 COP (Conference of Parties)")
    st.caption("Reference text supplied by the project owner - figures are as supplied; verify against UNFCCC, GCF, MoCC&EC "
               "and Norwegian Environment Agency sources before formal use.")
    st.markdown(
        "Pakistan has participated in **31 UN climate change Conferences of the Parties (COPs)** - every annual summit from "
        "COP1 (1995) through COP31 in Antalya, Türkiye (November 9–20, 2026)."
    )
    c = st.columns(4)
    c[0].metric("COPs attended", "31 (1995–2026)")
    c[1].metric("NDC 3.0 need to 2035", "$565.7B")
    c[2].metric("GCF projects approved", "11")
    c[3].metric("Article 6 cap", "280.5 MtCO₂e")

    t = st.tabs(["1. COP track record", "2. NDC 3.0 needs", "3. Climate funds & direct access",
                 "4. Article 6 carbon markets", "5. Norway NOGER call",
                 "6. Diplomacy COP29→COP31", "7. NDC 3.0 sector targets", "8. GCF flagship pipelines & map",
                 "9. Article 6 fee model", "10. South Punjab water–energy model"])

    with t[0]:
        st.markdown("### Pakistan's COP track record (COP1–COP31 | 1995–2026)")
        st.dataframe(TRACK, use_container_width=True, hide_index=True)
        for _, r in TRACK.iterrows():
            with st.expander(f"{r['Summit era']} - {r['Years']} ({r['Host city']})"):
                st.markdown(f"**Milestones:** {r['Key negotiation milestones & deliverables']}")
                st.markdown(f"**Financing:** {r['Financing figures & commitments']}")
        st.info("**The financing gap:** Pakistan needs $34.8B–$56.5B annually through 2035, while actual international "
                "inflows have averaged $1.4B–$2.0B per year.")
        gap = pd.DataFrame({"Measure": ["Annual need (low)", "Annual need (high)", "Inflows (low)", "Inflows (high)"],
                            "USD billion per year": [34.8, 56.5, 1.4, 2.0]})
        f = px.bar(gap, x="Measure", y="USD billion per year", text="USD billion per year",
                   title="Annual climate finance need vs actual inflows")
        f.update_layout(height=320)
        st.plotly_chart(f, use_container_width=True, key="cop_gap")

    with t[1]:
        st.markdown("### Sector breakdown of Pakistan's $565.7B NDC 3.0 needs")
        st.markdown(
            "Submitted in September 2025 via Pakistan's NDC 3.0, investment scales from **$348B by 2030** to "
            "**$565.7B by 2035** against a baseline of **2,559 MtCO₂e**. Emissions target: 50% cut by 2035 "
            "(17% unconditional, 33% conditional); 62% renewable capacity."
        )
        d = NDC.copy()
        d["Mid ($B)"] = (d["Low ($B)"] + d["High ($B)"]) / 2
        st.dataframe(d, use_container_width=True, hide_index=True)
        st.caption(f"Sum of sector lows ${d['Low ($B)'].sum():.1f}B, highs ${d['High ($B)'].sum():.1f}B; midpoints sum to "
                   f"${d['Mid ($B)'].sum():.1f}B (reported total $565.7B).")
        f = px.pie(d, names="Sector", values="Mid ($B)", hole=0.45, title="Share of NDC 3.0 need (midpoints, $B)")
        f.update_layout(height=420)
        st.plotly_chart(f, use_container_width=True, key="cop_ndc")

    with t[2]:
        st.markdown("### Multilateral climate funds & direct access pathways")
        st.markdown("Per the GCF Pakistan portfolio, Pakistan has **11 approved GCF projects** (~$332M in direct national "
                    "financing plus regional facilities) alongside active windows from the Adaptation Fund, GEF and FRLD.")
        ty = ["Single-country", "Multi-country"]
        sel = st.multiselect("Filter by type", ty, default=ty, key="cop_gcf_ty")
        st.dataframe(GCF[GCF["Type"].isin(sel)], use_container_width=True, hide_index=True)
        st.caption("The supplied text says '8 single-country GCF projects' but names 7 (plus 3 multi-country = 10 of the "
                   "stated 11); one single-country project was not named.")
        st.markdown(
            "- **Other vertical funds:** Adaptation Fund (SAFER Pakistan - $10M launched Aug 2026 via ICIMOD/UNICEF/UN Women), "
            "GEF (biodiversity and protected areas at 20.44% coverage), and FRLD (awaiting initial disbursements).\n"
            "- **GCF direct access & SAP fast-track:** private developers and NGOs can partner with Pakistan's two accredited "
            "National Direct Access Entities - **NRSP** (rural adaptation, agriculture, and the $50M Climaventures startup "
            "fund) and **Karandaaz Pakistan** (accredited Oct 2026 for blended finance and SME green credit lines) - and use "
            "the GCF Simplified Approval Process (SAP) for low-risk (Category B/C) projects up to **$25M** using a 20-page "
            "proposal and a MoCC&EC No-Objection Letter (NOL)."
        )

    with t[3]:
        st.markdown("### Article 6 carbon market strategy & approval steps")
        st.markdown("Under the MoCC Carbon Market Guidelines, the Ministry of Climate Change & Environmental Coordination "
                    "(MoCC&EC) regulates international carbon credit transfers against Pakistan's **280.5 MtCO₂e** cap.")
        st.markdown("#### A. Eligible sectors & methodologies")
        for a, b, cc in ART6_SECTORS:
            st.markdown(f"- **{a}:** {b} - {cc}")
        st.markdown("#### B. 5-step private developer approval workflow")
        st.dataframe(STEPS, use_container_width=True, hide_index=True)
        st.markdown("**Mandatory fees & levies:** 1% non-refundable application fee on gross credit value; 5% share of "
                    "proceeds deducted at source; and a 12% corresponding-adjustment levy (split 50% to the host province "
                    "and 50% to the Pakistan Climate Change Fund).")
        st.markdown("##### Illustrative fee calculator")
        v = st.number_input("Gross credit value (USD)", min_value=0.0, value=1_000_000.0, step=100_000.0, key="cop_fee_v")
        fee = pd.DataFrame([("Application fee (1%)", v * 0.01), ("Share of proceeds (5%)", v * 0.05),
                            ("Corresponding adjustment levy (12%)", v * 0.12),
                            ("  of which host province (50% of levy)", v * 0.06),
                            ("  of which Pakistan Climate Change Fund (50% of levy)", v * 0.06)],
                           columns=["Charge", "Amount (USD)"])
        fee["Amount (USD)"] = fee["Amount (USD)"].map("{:,.0f}".format)
        st.dataframe(fee, use_container_width=True, hide_index=True)
        st.caption("Illustration only, assuming each percentage applies to gross credit value as stated; actual "
                   "application of the levies is set by MoCC&EC.")

    with t[4]:
        st.markdown("### Active buyer window: Norway's NOGER call")
        st.markdown(
            "Following the **April 1, 2026** Pakistan–Norway bilateral Article 6.2 MoU (targeting up to **15M ITMOs by 2030**), "
            "the Norwegian Environment Agency is accepting proposals:\n"
            "- **Deadline:** January 20, 2027, 12:00 noon CET (CfP@miljodir.no).\n"
            "- **Criteria:** minimum 300,000 tCO₂e delivered before 2035 (pre-2030 prioritized), financial additionality, "
            "and readiness for a Pakistan LoA.\n"
            "- **Exclusions:** forestry/nature-based solutions (REDD+/ARR), fossil fuels, coal without CCS, HFC-23, and "
            "adipic acid N₂O projects are ineligible."
        )
        import datetime as _dt
        left = (_dt.date(2027, 1, 20) - _dt.date.today()).days
        st.metric("Days to NOGER deadline", max(left, 0), help="Counted to 20 Jan 2027 (noon CET).")
        st.caption("Note: automated tracking remains active for Norway's NOGER selection results after January 20, 2027, "
                   "and new MoCC&EC carbon market tenders or LoA announcements.")

    with t[5]:
        st.markdown("### Diplomatic trajectory: COP29 Baku to COP31 Antalya")
        st.markdown(
            "Pakistan's climate diplomacy pivoted from negotiating financial frameworks at **COP29** (Baku, Nov 2024) to "
            "demanding bankable project execution at **COP30** (Belém, Nov 2025) and **COP31** (Antalya, Nov 2026):"
        )
        st.markdown(
            "- **Core vulnerability & debt framing:** contributing <1% of global GHG emissions, Pakistan faces compounding "
            "climate shocks - from the 2022 mega-floods (>30M displaced) and extreme 2024 heatwaves (52.2°C in Sindh) to the "
            "2025 monsoon floods (6.9M affected; USD 1.23B agricultural damage). Pakistani leadership consistently opposed "
            "loan-heavy climate finance, advocating grant-based funding and direct disaster liquidity."
        )
        st.markdown("**Global outcomes leveraged by Pakistan**")
        st.markdown(
            "- **NCQG & Climate Implementation Bridge:** COP29 established the USD 300B/year by 2035 finance floor (under the "
            "Baku-to-Belém USD 1.3T roadmap), followed at COP31 by the Climate Implementation Bridge to accelerate NDC "
            "pipeline delivery.\n"
            "- **Loss & Damage (FRLD):** under the simplified Barbados Implementation Modalities (BIM), Pakistan submitted 3 "
            "proposals in the initial funding cycle - including two USD 20M proposals (with UNDP and WHO in June 2026) for "
            "climate-resilient health and recovery.\n"
            "- **Contingent disaster liquidity:** supplementing slow multilateral windows, Pakistan signed a USD 500M ADB "
            "loan (Dec 2026) creating its first Contingent Disaster Financing (CDF) facility for immediate post-disaster liquidity."
        )
        sh = pd.DataFrame([("2022 mega-floods", "People displaced (millions)", 30), ("2025 monsoon floods", "People affected (millions)", 6.9)],
                          columns=["Event", "Measure", "Value"])
        st.dataframe(sh, use_container_width=True, hide_index=True)

    with t[6]:
        st.markdown("### Pakistan NDC 3.0 (2025–2035) & sectoral capital targets")
        st.markdown(
            "Submitted in September 2025, NDC 3.0 targets a **50% reduction in projected 2035 emissions** (from 2,559 MtCO₂e "
            "down to 1,280 MtCO₂e, relative to 585.08 MtCO₂e in the 2024 inventory) - comprising **17% unconditional** domestic "
            "effort and **33% conditional** on USD 565.7 billion in international support."
        )
        T2 = pd.DataFrame([
            ("Disaster Risk Reduction", "Scale multi-hazard EWS, glacial monitoring & flood protection", 139.1, "High-altitude GLOF mitigation (GB/KP) & hill-torrent/wetland buffering (Sindh/Balochistan)"),
            ("Power Supply & Grid", "62% renewables (38,472 MW); 69% clean energy (43,202 MW)", 137.5, "Transmission, utility battery storage & net-billing/swarm solar integration"),
            ("Transport & Mobility", "30% EV penetration across road fleets", 92.6, "E-bikes, urban e-buses, charging corridors & clean fuel standards"),
            ("Water & Sanitation", "Expand groundwater recharge, storage & irrigation efficiency", 89.6, "Watercourse lining, laser land levelling, solar tube-well regulation & aquifer recharge"),
            ("AFOLU & Ecosystems", "Sequester 148.76 MtCO₂e by 2030 (500 MtCO₂e by 2040)", None, "Watershed agro-ecological restoration & TBTTP reforestation (46.66 MtCO₂e sequestered to date); integrated via EbA & VCM"),
        ], columns=["Sector / pillar", "2035 quantitative target", "Required capital 2025–2035 (USD B)", "Operational focus"])
        st.dataframe(T2, use_container_width=True, hide_index=True)
        cap = T2.dropna(subset=["Required capital 2025–2035 (USD B)"])
        f = px.bar(cap, x="Sector / pillar", y="Required capital 2025–2035 (USD B)", text="Required capital 2025–2035 (USD B)")
        f.update_layout(height=320)
        st.plotly_chart(f, use_container_width=True, key="cop_t2")
        st.caption("Emissions arithmetic: 50% of 2,559 = 1,279.5 ≈ 1,280 MtCO₂e. The text compares this with 585.08 MtCO₂e in the "
                   "2024 inventory; the 2,559 figure is a projected 2035 level, not the 2024 inventory. Power is shown at "
                   "$137.5B here but as $137.5B–$163.7B on tab 2.")

    with t[7]:
        st.markdown("### Green Climate Fund (GCF) flagship pipelines & spatial nodes")
        st.markdown("Pakistan's adaptation pipeline spans upstream glacial headwaters to lower-Indus wetlands.")
        FL = pd.DataFrame([
            ("GLOF-II (FP018)", "UNDP; USD 37.5M (USD 36.96M GCF grant); extended through Dec 2026", "24 valleys in Gilgit-Baltistan (16) & Khyber Pakhtunkhwa (8)",
             "254 EWS (174 live), 411 flood protection structures, 317 irrigation channels, 760 ha slope stabilization; 605,000+ beneficiaries"),
            ("Recharge Pakistan (FP207)", "WWF; USD 77.8M (USD 66M GCF grant); 2023–2030", "6 Indus Basin sites across KP, Sindh & Balochistan",
             "29,937 acres restored, 21 miles flow paths, 127 recharge/green structures, 10M beneficiaries"),
            ("Glaciers to Farms (FP283)", "ADB; USD 3.5B regional (USD 250M GCF; FAA Jan 2026, first USD 5M Aug 2026); 2026–2036", "Swat River Basin (35.2227°N, 72.4258°E) in KP",
             "Glacier monitoring/EWS, resilient irrigation & storage, Green Banking Facility & adaptive social protection for 13M people in Pakistan"),
        ], columns=["Project (GCF ID)", "Entity, budget & timeline", "Geographic scope", "Core deliverables"])
        st.dataframe(FL, use_container_width=True, hide_index=True)
        NODES = pd.DataFrame([
            ("Recharge Pakistan", "DI Khan Right Bank", 31.8314, 70.9019, "Gabion bunds & flood embankments"),
            ("Recharge Pakistan", "Ramak Watershed", 31.4250, 70.6120, "2,050 ha hill-torrent restoration"),
            ("Recharge Pakistan", "Badri Pond", 33.9946, 72.9341, "Wetland desiltation"),
            ("Recharge Pakistan", "Manchar Lake", 26.4250, 67.6583, "Wetland & flow-path rehabilitation"),
            ("Recharge Pakistan", "Qambar Shahdadkot", 27.5844, 68.0006, "Floodplain retention basins"),
            ("Recharge Pakistan", "Chakar Lehri", 29.1764, 68.1819, "Spate irrigation & recharge"),
            ("Glaciers to Farms", "Swat River Basin", 35.2227, 72.4258, "Cryosphere-to-agriculture resilience (target zone)"),
        ], columns=["Project", "Site", "Latitude", "Longitude", "Intervention"])
        st.dataframe(NODES, use_container_width=True, hide_index=True)
        fm = go.Figure(go.Scattermap(
            lat=NODES["Latitude"], lon=NODES["Longitude"], mode="markers",
            marker=dict(size=12, color=["#2ca02c"] * 6 + ["#1f77b4"]),
            text=NODES["Site"] + " - " + NODES["Intervention"], hoverinfo="text"))
        fm.update_layout(map=dict(style="open-street-map", center=dict(lat=31.0, lon=69.5), zoom=4.6),
                         height=500, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fm, use_container_width=True, config={"scrollZoom": True}, key="cop_nodes")
        st.caption("Green = Recharge Pakistan sites, blue = Glaciers to Farms. Beneficiary counts differ across sources "
                   "(GLOF-II: 605,000+ here vs 696,342 in the APR material in the Glaciers tab).")

    with t[8]:
        st.markdown("### Article 6 carbon market workflow & financial fee model")
        st.markdown("Governed by MoCC&EC (National Designated Authority) under Pakistan's Policy Guidelines for Trading in "
                    "Carbon Markets and the April 2026 Pakistan–Norway Article 6.2 Accord.")
        st.markdown(
            "**1. Registration workflow**\n"
            "- **Step 1 (pre-feasibility):** verify additionality beyond Pakistan's 17% unconditional NDC and select an "
            "approved methodology (Article 6.4 PACM, Verra VCS or Gold Standard).\n"
            "- **Step 2 (PIN → LoI):** submit the Project Idea Note + host-province consent to MoCC&EC to secure a Letter of "
            "Intent reserving a share of Pakistan's 280.5 MtCO₂eq national Corresponding Adjustment (CA) ceiling.\n"
            "- **Step 3 (PDD validation):** complete third-party validation by an Accredited Independent Entity (AIE) within "
            "24 months of the LoI (one 180-day extension permitted).\n"
            "- **Step 4 (LoA & registry):** obtain the Letter of Authorization for ITMO transfer and register serials in the "
            "National Carbon Registry."
        )
        st.markdown("**2. Statutory deductions (simulation)**")
        c1, c2 = st.columns(2)
        n = c1.number_input("Gross credits per year (tCO₂e)", min_value=0, value=100_000, step=10_000, key="cop_cr")
        p = c2.number_input("Price (USD per tCO₂e)", min_value=0.0, value=18.0, step=1.0, key="cop_pr")
        gross = n * p
        rows = [("5% NDC share deduction", 0.05), ("12% Corresponding Adjustment Fee (CAF)", 0.12), ("1% Federal admin fee", 0.01)]
        tb = [(a, -n * r, -gross * r) for a, r in rows]
        tb.append(("Net developer share (82%)", n * 0.82, gross * 0.82))
        df = pd.DataFrame(tb, columns=["Item", "Credits", "USD"])
        df["Credits"] = df["Credits"].map("{:,.0f}".format)
        df["USD"] = df["USD"].map("{:,.0f}".format)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"Gross value USD {gross:,.0f}. CAF split: host province USD {gross*0.06:,.0f} and Pakistan Climate Change "
                   "Fund USD {0:,.0f}. Default example (100,000 credits @ USD 18): net 82,000 ITMOs = USD 1,476,000/yr. "
                   "The 1% item is called an 'application fee' on tab 4 and a 'federal admin fee' here.".format(gross * 0.06))

    with t[9]:
        st.markdown("### District water–energy balance model: South Punjab (Jahanian / Khanewal)")
        st.markdown(
            "Modeled for a representative **10-acre (4.047 ha)** canal-command farm (wheat–cotton/maize rotation; 44,517 m³/yr "
            "crop water demand; 55% canal supply = 24,484 m³/yr; 10 HP / 7.5 kW solar pump with a 12 kWp PV array at 22 m head)."
        )
        W = pd.DataFrame([
            ("Annual groundwater extracted (m³)", "20,033 (rises to ~26,000 with zero-marginal-cost over-pumping)", "15,025 (-25% demand via laser levelling & watercourse lining)", "-5,008 to -10,975 m³/yr saved"),
            ("Natural + managed recharge (m³/yr)", "6,070 (rainfall + canal seepage)", "11,570 (+5,500 via on-farm monsoon recharge well)", "+5,500 m³/yr aquifer replenishment"),
            ("Net aquifer balance (m³/yr)", "-13,963 (chronic drawdown)", "-3,455 (near-equilibrium; neutral if 3 acres use drip)", "75% reduction in groundwater overdraft"),
            ("Solar energy & grid export", "18,000 kWh/yr generated; 3,340 pumped; 14,660 curtailed", "18,000 kWh/yr generated; 2,505 pumped; 15,495 exported to MEPCO", "~PKR 340,000–410,000/yr export credit (incentivizes water conservation)"),
            ("GHG abatement", "12.86 tCO₂e/yr (replaces ~4,800 L diesel)", "~21.5 tCO₂e/yr (diesel displacement + 15.5 MWh clean grid export)", "Bankable under aggregated Article 6 / VCM programs"),
        ], columns=["Parameter", "Unregulated solar pumping", "NDC 3.0 integrated model (laser levelling + MAR + net-billing)", "Net gain / impact"])
        st.dataframe(W, use_container_width=True, hide_index=True)
        wb = pd.DataFrame({"Scenario": ["Unregulated", "Integrated"] * 3,
                           "Item": ["Extraction", "Extraction", "Recharge", "Recharge", "Net balance", "Net balance"],
                           "m³/yr": [20033, 15025, 6070, 11570, -13963, -3455]})
        fw = px.bar(wb, x="Item", y="m³/yr", color="Scenario", barmode="group", text="m³/yr", title="Aquifer balance: unregulated vs integrated")
        fw.update_layout(height=360)
        st.plotly_chart(fw, use_container_width=True, key="cop_water")
        st.caption("Arithmetic check: 20,033 - 6,070 = 13,963; 15,025 - 11,570 = 3,455 (a 75% reduction); 18,000 - 3,340 = 14,660; "
                   "18,000 - 2,505 = 15,495. Model results as supplied.")
