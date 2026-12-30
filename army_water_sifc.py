"""Pakistan Army role: strategic water security, flood engineering, SIFC / Green Pakistan Initiative.
Text and figures as supplied by the project owner (reference only). Contested items are shown as
reported positions, not as established fact."""
import pandas as pd
import streamlit as st

TAB_TITLE = "🌾 SIFC, Flood Engineering & Green Pakistan Initiative"

FLOW = ("[Pre-Flood Planning] ──► [Active Disaster Rescue] ──► [Post-Flood Reconstruction]\n"
        "* Structural inspection   • Amphibious evacuations   • Temporary bridges (Bailey)\n"
        "* Breaching section prep  • Aerial food drops        • Breach sealing & drainage")

COURT_FLOW = ("[LHC Single Bench (March 2023)] ──► [LHC Double Bench (July 2023)] ──► [Subsequent Extensions]\n"
              "Allotment ruled ILLEGAL.           Ruling SUSPENDED on appeal.        Corporate farming proceeds;\n"
              "Army has no mandate for business.  Govt argues policy is executive.   Over 4.8M acres targeted.")

GCC = pd.DataFrame([
    ("Saudi Arabia", "Saudi Agricultural and Livestock Investment Company (SALIC), PIF",
     "Major funding injects (including an initial $500 million linked to the LIMS Center of Excellence) "
     "targeting corporate grain, fodder, and livestock cultivation."),
    ("United Arab Emirates (UAE)", "ADQ, Al Dahra, AD Ports Group",
     "Integrating automated agribusiness supply chains directly with logistics infrastructure "
     "(such as port terminal leases)."),
    ("Kuwait & Qatar", "Kuwait Investment Authority, sovereign funds",
     "Multi-billion dollar overarching MoUs signed under SIFC for mechanized irrigation pipelines, "
     "smart water storage reservoirs, and deep-well drilling."),
], columns=["Country", "Key investment entities & areas", "Primary strategic focus"])

COURT = pd.DataFrame([
    ("Mar 2023", "PILAP petition (LHC)", "Public Interest Law Association of Pakistan challenged the caretaker Punjab "
     "government's decision to lease over 45,000 acres of state land to the military."),
    ("Mar 2023", "LHC single bench (Justice Abid Hussain Chattha)", "134-page judgment: land transfer ruled illegal; caretaker "
     "government lacked the mandate; Armed Forces held to have no legal mandate for corporate farming outside their constitutional scope."),
    ("Jul 2023", "LHC two-member bench (Justice Ali Baqar Najafi)", "Restrictions suspended on the Punjab government's appeal, accepting that "
     "courts should not regulate agricultural policy or executive economic decisions."),
    ("Later", "LHC Bahawalpur bench", "In a case by 100+ Cholistan residents against displacement, two caretaker-era agreements "
     "(M/s Green Corporate Initiatives and the Military Family Rehabilitation Organisation, MFRO) were held in abeyance; "
     "provincial cabinet directed to re-examine them within 8 weeks against 11 court-framed questions."),
], columns=["When", "Forum", "What happened (as supplied)"])


def render():
    st.header(TAB_TITLE)
    st.caption("Explanatory reference text supplied by the project owner — not an official or legal statement, and "
               "not independently verified. Contested or reported items are shown as reported positions.")
    t = st.tabs(["A. Strategic water security", "B. Indus Waters Treaty stance", "C. Flood engineering",
                 "D. SIFC & water-saving tech", "E. Land model, Gulf FDI & criticism", "F. GPI, friction & legal review"])

    with t[0]:
        st.markdown("The Pakistan Army plays a major role in national water management, disaster response, and "
                    "strategic water security.")
        st.subheader("(A) Stance on strategic water security")
        st.markdown(
            "- **Indus Waters Treaty:** the military leadership — under National Security Committee (NSC) directives — "
            "vowed to take all necessary measures to protect Pakistan's rightful share of water under the 1960 Indus Waters "
            "Treaty amid regional tensions.\n"
            "- **Deterrence stance:** top military officials have declared that any unilateral attempt to stop or divert "
            "Pakistan's allocated river flows would be treated as a grave national security threat.")
        st.subheader("Flood management and disaster relief")
        st.markdown(
            "- **Corps of Engineers:** the Engineer-in-Chief Branch (FFC) coordinates pre-flood inspections of barrages, spurs, and "
            "protective bunds, manages flood warning centers, and maintains emergency stocks at pre-determined breaching sections.\n"
            "- **Rescue operations:** during major national disasters — such as the floods of 2010 and 2022 — the military deploys "
            "tens of thousands of troops to evacuate stranded citizens, distribute food, and clear blocked waterways.")
        st.subheader("Infrastructure and local supply")
        st.markdown(
            "- **Drinking water projects:** through the Frontier Corps and local engineering units, the army installs "
            "solar-powered water supply schemes and clean drinking water filtration plants in remote, drought-prone regions "
            "like Balochistan and Chagai.\n"
            "- **Agricultural support:** through initiatives tied to the Special Investment Facilitation Council (SIFC), the military "
            "supports modern agricultural and irrigation tech frameworks like the Land Information Management System (LIMS) "
            "to optimize water usage for farmers.")

    with t[1]:
        st.subheader("(B) The Pakistan Army's stance on the Indus Waters Treaty (IWT)")
        st.write("The Pakistan military plays a defining, central role in shaping and executing Pakistan's strategic response "
                 "regarding the Indus Waters Treaty. It views the unhindered flow of the Western Rivers (Indus, Jhelum, and Chenab) "
                 "as a non-negotiable red line tied directly to national survival. Following major diplomatic and strategic "
                 "escalations — including India's formal moves to place the treaty in abeyance, halt historical data sharing, and "
                 "build upstream infrastructure — the military's position has hardened into a multi-layered security doctrine:")
        st.markdown(
            "- **Deterrence against flow disruption:** the military leadership considers any unilateral upstream attempt to block, "
            "divert, or drastically alter the natural flow of the Western Rivers to be an act of aggression. The Army has "
            "explicitly warned that it will deploy necessary military countermeasures to guarantee downstream water security "
            "for its 240 million citizens.\n"
            "- **Strategic national narrative:** because over 80% of Pakistan's agricultural economy depends heavily on the Indus "
            "Basin, the military actively steers national communication strategy. *Leaked strategic directives are reported to "
            "indicate* that the military commands media operations to frame arbitrary treaty modifications or unauthorized "
            "upstream dam construction (such as the Kishanganga or Ratle projects) as direct violations of international law "
            "and threats to regional stability.\n"
            "- **Integration with domestic development:** to counter potential external disruptions, the military-backed SIFC pushes "
            "for rapid internal water infrastructure growth — fast-tracking mega-dams like Diamer-Basha and Mohmand, expanding "
            "strategic storage capacity from 13.5 to 23.5 million acre-feet (MAF), and automating flow monitoring via telemetry systems.")
        st.warning("Reported positions: the 'leaked directives' and media-operations claim is unverified, and India's position on "
                   "the treaty differs. Treat these as each side's reported stance, not as established fact.")
        c = st.columns(3)
        c[0].metric("Strategic storage (current → target)", "13.5 → 23.5 MAF")
        c[1].metric("Citizens cited", "240 million")
        c[2].metric("Agri-economy reliant on Indus Basin", "> 80%")

    with t[2]:
        st.subheader("(C) The Pakistan Army's flood engineering role")
        st.write("The Corps of Engineers acts as the primary operational backbone for the country's defense against "
                 "hydro-meteorological disasters. Rather than just acting as a cleanup crew, the Army integrates directly into "
                 "federal and provincial disaster frameworks before, during, and after major flood events:")
        st.code(FLOW, language=None)
        st.markdown("**1. Pre-flood structural readiness**")
        st.write("Months before the monsoon season begins, the Engineer-in-Chief branch collaborates with the Federal Flood "
                 "Commission. Army engineering units conduct rigorous structural audits of critical national infrastructure, including:")
        st.markdown("- Inspecting major barrages, protective spurs, and river embankments (bunds).\n"
                    "- Pre-positioning explosive charges and technical teams at designated controlled breaching sections — strategic "
                    "areas blown up intentionally during historic surges to divert water away from major urban centers and protect "
                    "primary reservoir walls.")
        st.markdown("**2. Active combat-style rescue operations**")
        st.write("When monsoons trigger flash floods or river overflows (as seen during the floods of 2010 and 2022), the Army "
                 "transitions into an active emergency force:")
        st.markdown("- Deploying specialized amphibious assault boats, aviation wings, and thousands of troops to rescue isolated populations.\n"
                    "- Establishing field medical clinics, setting up water purification plants, and running massive logistics hubs "
                    "to distribute food and emergency shelter.")
        st.markdown("**3. Rapid infrastructure restoration**")
        st.write("The post-flood recovery phase heavily leverages military engineering capabilities to restore cut-off supply lines:")
        st.markdown("- **Bailey bridges:** rapid-assembly, pre-fabricated steel panel bridges to reconnect valleys and remote villages when "
                    "concrete infrastructure collapses.\n"
                    "- **Breach repair:** heavy earth-moving machinery to block unplanned dyke failures, pump out stagnant floodwaters from "
                    "agricultural lowlands, and clear mountain landslides to restore commercial transit routes.")

    with t[3]:
        st.subheader("(D) Special Investment Facilitation Council (SIFC)")
        st.write("Under the SIFC, the Pakistan Army collaborates closely with the civil government to overhaul the country's highly "
                 "inefficient agricultural water system. Nearly 93% of Pakistan's water is used in agriculture — with over 60% of it "
                 "lost due to outdated flood irrigation methods and poorly maintained channels — and the military-backed SIFC has "
                 "institutionalized a high-tech approach to save water through the Green Pakistan Initiative (GPI).")
        c = st.columns(4)
        c[0].metric("Water used in agriculture", "~93%")
        c[1].metric("Lost to flood irrigation / channels", "> 60%")
        c[2].metric("Center-pivot saving", "25%")
        c[3].metric("Balochistan tube wells to solarize", "27,000")
        st.markdown("**1. Land Information and Management System (LIMS-COE)**")
        st.markdown(
            "Operated with heavy technical inputs from the military's geographic and IT wings, LIMS uses satellite remote sensing, "
            "AI, and mathematical modeling to monitor land and water stress in real time.\n"
            "- **Precision irrigation advisories:** automated, satellite-backed irrigation alerts reach farmers via a digital platform and SMS, "
            "stating how much water their soil needs.\n"
            "- **Canal rotation management:** assisted by the Asian Development Bank (ADB), the system uses mathematical modeling to manage "
            "canal distribution across Punjab and distribute water equitably, minimizing waste at canal tail-ends.")
        st.markdown("**2. High-Efficiency Irrigation Systems (HEIS)**")
        st.markdown(
            "Under SIFC's corporate farming mandates, traditional flood irrigation is being replaced by modern systems:\n"
            "- **Center pivot & sprinkler systems:** deployed at large corporate farms — such as the 100,000-acre project in the Cholistan "
            "desert — using 25% less water while preserving underground aquifers.\n"
            "- **Modular drip irrigation:** SIFC aims to scale this across 4.4 million acres of identified barren or under-utilized "
            "state lands to convert them into fertile zones without straining the Indus Basin.")
        st.markdown("**3. Solarization of tube wells**")
        st.markdown(
            "Unregulated, diesel-powered groundwater pumping has severely depleted the water table. Backed by SIFC:\n"
            "- **Balochistan project:** SIFC facilitated a $197+ million project to solarize 27,000 agricultural tube wells.\n"
            "- **Smart pumping:** moves farmers from erratic grid power to smart solar networks, letting provincial authorities regulate "
            "and monitor groundwater extraction limits.")
        st.markdown("**Specific water-saving targets under SIFC projects**")
        st.markdown(
            "- **25% consumption reduction via center pivot:** Cholistan (Bahawalpur) projects require center-pivot and automated sprinklers, "
            "benchmarked to cut water use by 25% against traditional methods.\n"
            "- **Alternate-mode irrigation mandates:** in joint-venture allotments (such as the 52,000+ acre allotment in Sindh), the corporate "
            "entity must arrange alternative watering — smart drip networks and recycled water — rather than rely on public canals.\n"
            "- **Canal system financial sustainability:** SIFC has pushed the Ministry of Water Resources to design a crop-specific "
            "Abyana (water pricing) framework targeting Rs. 300–325 billion in revenue, to fund canal lining and dam construction.")

    with t[4]:
        st.subheader("(E) Hybrid civil-military model: land, Gulf capital and criticism")
        st.markdown("**1. Corporate farming & land distribution model**")
        st.markdown(
            "- **Land bank:** SIFC has identified millions of acres of barren, uncultivated or 'wasteland' provincial state property; over "
            "52,000 acres in Sindh and 50,000 acres in the Cholistan desert (Punjab) have been earmarked.\n"
            "- **Joint-venture vehicle:** land is not sold; provincial governments sign long-term lease joint ventures (typically 30–50 years) "
            "with a corporate intermediary such as Green Corporate Initiative (Pvt) Ltd — described as heavily backed and managed by the "
            "Pakistan Army — which sub-allocates parcels to corporate and international investors.\n"
            "- **Profit sharing (Sindh agreement, 40-40-20):** 40% to the provincial treasury; 40% spent locally on socio-economic "
            "infrastructure (solar water schemes, schools, hospitals); 20% ring-fenced for regional agricultural R&D.")
        st.markdown("**2. Financial investments from Gulf nations**")
        st.write("Pakistan has positioned SIFC as a 'single-window' clearance portal to secure up to $6 billion in agricultural FDI from "
                 "the Gulf Cooperation Council (GCC): Gulf capital modernizes Pakistan's water tech, and the yield boosts Gulf food security.")
        st.dataframe(GCC, use_container_width=True, hide_index=True)
        st.markdown("**3. Criticisms and local challenges**")
        st.write("While the state presents these projects as economic lifelines that boost agricultural exports by 37%, the model "
                 "faces pushback from local communities, environmentalists and legal observers (reported positions):")
        st.markdown(
            "- **Water squeeze and diversion fears:** new canal links to irrigate arid zones like Cholistan require diverting water from an "
            "already over-allocated Indus Basin; activists argue this could choke downstream small farmers.\n"
            "- **'Locals out' displacement debate:** peasant organizations such as the Pakistan Kissan Rabta Committee (PKRC) argue that "
            "dedicating state land to foreign-facing corporates shuts out landless local farmers.\n"
            "- **Legal challenges:** multiple constitutional challenges in high courts over whether caretaker provincial governments or "
            "federal military entities may lease out vast public land for commercial ventures.")
        st.markdown("**Legal petitions and court battles**")
        st.code(COURT_FLOW, language=None)
        st.dataframe(COURT, use_container_width=True, hide_index=True)
        st.markdown("**Farmer alliances' pushback**")
        st.markdown(
            "- **Protests against 'strategic canals':** farmer alliances (Awami Tahreek, PKRC) condemn plans for six new strategic canals from the "
            "Indus to irrigate 6.6 million acres of corporate land in Cholistan, arguing a 'water squeeze' will dry up downstream smallholdings.\n"
            "- **Inter-provincial water disputes:** activists warn that allocating river water to military-run corporate entities could ignite "
            "Punjab–Sindh divisions over water sharing and the agreements governed by the Indus River System Authority (IRSA).\n"
            "- **'Locals out' grievance:** peasant groups say the model prioritizes corporate interests and Gulf investors over landless local "
            "peasants, and argue food security should come from local land reform.")

    with t[5]:
        st.subheader("(F) Green Pakistan Initiative, inter-provincial water friction & ongoing legal review")
        st.markdown("**1. The Cholistan Canal project and inter-provincial friction**")
        st.write("The rollout of the $3.3 billion Green Pakistan Initiative (GPI) hit a political and legal bottleneck over a 176 km canal "
                 "branching from the Sutlej River at Sulemanki Headworks, intended to bring 450,000 acre-feet of water to a command area in Cholistan.")
        c = st.columns(3)
        c[0].metric("GPI (as supplied)", "$3.3 billion")
        c[1].metric("Canal length", "176 km")
        c[2].metric("Planned water", "450,000 acre-feet")
        st.markdown(
            "- **The conflict:** the Punjab government and military leadership inaugurated the Cholistan irrigation project; Sindh protested "
            "the construction of six new canals on the Indus system as a violation of the 1991 Water Apportionment Accord.\n"
            "- **Cancellation demands and stay orders:** activists, farmers and the Sindh Assembly (unanimously) demanded a halt. The Sindh High Court "
            "issued a stay order against the water availability certificate provided by IRSA. Sindh's leadership said the project would face "
            "cancellation before the next provincial budget, warning of political fractures at federal level without multi-province consensus.")
        st.markdown("**2. Lahore High Court forced a cabinet re-examination of state land leases**")
        st.markdown(
            "- **Previous status:** after Justice Chattha's single-bench judgment (lease of 45,000+ acres to the Army declared illegal), a "
            "double bench suspended the restriction, letting SIFC-backed programmes scale up.\n"
            "- **Recent interventions:** in proceedings involving 100+ Cholistan residents fighting forced displacement, the LHC Bahawalpur bench "
            "pressed the state; Punjab had to hold in abeyance two caretaker-era agreements with M/s Green Corporate Initiatives and the "
            "Military Family Rehabilitation Organisation (MFRO).\n"
            "- **8-week cabinet mandate:** the LHC directed the provincial cabinet to re-examine the legality of these agreements and "
            "notifications under 11 court-framed questions on the limits of caretaker powers; the state assured the court that no adverse "
            "displacement action would be taken against locals while the review is pending.")
        st.markdown("**3. Operational realities in the Cholistan corporate tracts**")
        st.markdown(
            "- **Salinity and water infrastructure failures:** groundwater beneath some leased lands is too saline for crops; the Army-run "
            "Frontier Works Organization (FWO) and joint ventures have had to drill tube wells and pump water from 10–14 km away.\n"
            "- **Climate and sandstorm losses:** extreme heat has caused geo-membrane and concrete-lined channels to fail or choke with sand; farms backed "
            "by institutions such as Terra Crop Innovation and SinoPak Guangdong reportedly suffered multi-million rupee losses when sandstorms "
            "blew away hundreds of acres of newly planted cotton.")
        st.info("Status of the legal proceedings and the Cholistan canal changes quickly; the text above reflects what was supplied, "
                "not a current court record.")
