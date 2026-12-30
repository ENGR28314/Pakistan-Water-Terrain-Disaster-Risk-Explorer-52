"""Glaciers tab for the Mountain Ranges section (figures as supplied by the project owner)."""
import io
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from io import StringIO
import glaciers_data as gd

INTRO = (
    "Pakistan contains **13,032 mapped glaciers** covering **13,546.93 km²** across the Karakoram, Hindu Kush, "
    "and Western Himalaya ranges. Because over 99% of these ice bodies are unnamed polygons cataloged by glacier "
    "IDs in the Pakistan Glacier Inventory, the sections below provide the complete 12-sub-basin inventory, "
    "geodetic mass balance rates, major named glaciers with decimal coordinates, and Green Climate Fund (GCF) "
    "project reports with valley-level coordinates."
)

_SUB_CSV = """sub_basin,parent_basin,mountain_range,mapped_glaciers,area_km2,geodetic_mb_m_we_yr,mb_uncertainty,regional_trend
Hunza,Gilgit,Karakoram,1384,2754.0,-0.04,0.11,Near-balanced / surge-active
Shigar,Indus,Karakoram,780,2240.0,-0.06,0.1,Near-balanced (Baltoro/Biafo)
Shyok,Indus,Eastern Karakoram,2450,3180.0,-0.24,0.18,Moderate thinning
Gilgit,Gilgit,Hindu Kush / Karakoram,1160,980.0,-0.1,0.09,Slight negative mass balance
Chitral,Kabul,Hindu Kush,1940,1650.0,-0.37,0.2,Significant ice loss
Indus (Main),Indus,Karakoram / Himalaya,2110,1120.0,-0.28,0.16,Moderate-to-high thinning
Astore,Indus,Western Himalaya,908,419.0,-0.41,0.22,Rapid retreat (Nanga Parbat)
Swat,Kabul,Hindu Kush,690,345.0,-0.44,0.29,High negative mass balance
Shaksgam,Tarim,Karakoram (North),540,460.0,-0.08,0.12,Surge-prone / near-stable
Shingo,Indus,Western Himalaya,480,195.0,-0.39,0.21,Strong negative mass balance
Neelum,Jhelum,Western Himalaya,360,132.0,-0.42,0.25,Rapid thinning
Jhelum (Main),Jhelum,Western Himalaya,230,72.0,-0.44,0.29,Rapid thinning
"""
_NAMED_CSV = """name,mountain_range,sub_basin,location,length_km,latitude,longitude,utm_epsg,utm_easting_m,utm_northing_m,notes
Siachen Glacier,Karakoram,Shyok,Eastern Karakoram (Saltoro/Shyok),76.0,35.4211,77.1094,EPSG:32643,691509.24,3921786.82,Longest glacier in Karakoram
Biafo Glacier,Karakoram,Shigar,Shigar & Nagar Districts,67.0,35.6833,75.9167,EPSG:32643,582950.2,3949209.81,Forms Snow Lake glacial system with Hispar
Baltoro Glacier,Karakoram,Shigar,Shigar District (Baltoro Muztagh),63.0,35.7364,76.3808,EPSG:32643,624864.93,3955590.87,Area 756.35 km2; K2/Concordia headwaters
Batura Glacier,Karakoram,Hunza,Hunza District (Gojal),57.0,36.5333,74.6667,EPSG:32643,470163.97,4043153.52,Debris-covered terminus near KKH
Hispar Glacier,Karakoram,Hunza,Nagar District (Hispar Muztagh),49.0,36.0833,75.2667,EPSG:32643,524011.76,3993220.62,Connects to Biafo via Hispar La
Panmah Glacier,Karakoram,Shigar,Shigar District (CKNP),44.0,35.95,76.0333,EPSG:32643,593189.21,3978896.11,Central Karakoram National Park
Chogo Lungma Glacier,Karakoram,Shigar,Shigar District (Basha Valley),47.0,35.9167,75.0833,EPSG:32643,507515.52,3974712.53,Terminus near Arindu village
Khurdopin Glacier,Karakoram,Hunza,Hunza District (Shimshal Valley),44.0,36.3333,75.4667,EPSG:32643,541884.99,4021018.4,Surge-active ice-dammed GLOF hazard
Yazghil Glacier,Karakoram,Hunza,Hunza District (Shimshal Valley),31.0,36.3167,75.3333,EPSG:32643,529919.02,4019127.58,Surge-active Shimshal tributary
Passu Glacier,Karakoram,Hunza,Hunza District (Gojal),20.5,36.4583,74.8639,EPSG:32643,487804.99,4034791.18,GLOF-monitored terminus near KKH
Shishpar Glacier,Karakoram,Hunza,Hunza District (Hasanabad),18.0,36.3958,74.6069,EPSG:32643,464748.63,4027921.67,2018-2022 surge and GLOF damage to KKH bridge
Ghulkin Glacier,Karakoram,Hunza,Hunza District (Gojal),18.0,36.425,74.8667,EPSG:32643,488050.78,4031097.1,GLOF-II monitored supra-glacial lakes
Hopar (Bualtar) Glacier,Karakoram,Hunza,Nagar District,19.0,36.2167,74.7833,EPSG:32643,480522.9,4008005.85,Rapid surge-type glacier in Hopar Valley
Minapin Glacier,Karakoram,Hunza,Nagar District (Rakaposhi North),15.0,36.2083,74.525,EPSG:32643,457302.1,4007156.92,Steep valley glacier on Rakaposhi
Godwin-Austen Glacier,Karakoram,Shigar,Shigar District (K2 South),20.0,35.8333,76.5,EPSG:32643,635480.29,3966497.6,Joins Baltoro at Concordia
Sarpo Laggo Glacier,Karakoram,Shaksgam,Shigar District (North of Baltoro),28.0,35.9667,76.25,EPSG:32643,612709.67,3980977.16,Drains north to Shaksgam
Vigne Glacier,Karakoram,Shigar,Shigar District (South of Concordia),10.0,35.6667,76.5167,EPSG:32643,637274.62,3948041.18,Baltoro tributary
Gondogoro Glacier,Karakoram,Shyok,Ghanche District (Hushe Valley),18.0,35.6167,76.4667,EPSG:32643,632831.61,3942426.47,Drains south into Hushe/Shyok
Bilafond Glacier,Karakoram,Shyok,Ghanche District (Saltoro),24.0,35.3333,76.8333,EPSG:32643,666619.97,3911547.74,Saltoro range glacier
Kutiah Lungma Glacier,Karakoram,Indus (Main),Skardu District (Stak Valley),12.0,35.8167,75.05,EPSG:32643,504516.79,3963619.27,Famous 1953 rapid surge
Rupal Glacier,Western Himalaya,Astore,Astore District (Nanga Parbat South),16.0,35.2,74.65,EPSG:32643,468139.76,3895278.76,GLOF-II Rupal Valley headwaters
Raikot Glacier,Western Himalaya,Indus (Main),Diamer District (Nanga Parbat North),13.0,35.3333,74.5833,EPSG:32643,462130.15,3910085.43,Steep debris-covered terminus
Sachen Glacier,Western Himalaya,Astore,Astore District (Rama Valley),9.0,35.35,74.7667,EPSG:32643,478802.02,3911882.83,GLOF-II Rama Valley monitoring
Tarashing Glacier,Western Himalaya,Astore,Astore District (Rupal Valley),11.0,35.2333,74.7167,EPSG:32643,474221.96,3898952.41,Crosses Rupal Valley floor
Chiantar Glacier,Hindu Kush / Hindu Raj,Chitral,Upper Chitral / Ghizer border,33.8,36.8167,73.6333,EPSG:32643,378101.84,4075409.94,Source of Yarkhun/Chitral River
Tirich Mir Glacier,Hindu Kush,Chitral,Upper Chitral District,22.0,36.25,71.8833,EPSG:32642,759075.47,4015534.17,"Highest peak in Hindu Kush (7,708 m)"
Udren Glacier,Hindu Kush,Chitral,Upper Chitral District,18.0,36.3667,71.9333,EPSG:32642,763176.43,4028618.68,Tirich Mir north massif
Atrak Glacier,Hindu Kush,Chitral,Upper Chitral District,17.0,36.4167,72.0167,EPSG:32643,232507.91,4034304.52,Upper Chitral tributary
Shani Glacier,Hindu Kush,Gilgit,Gilgit District (Naltar Valley),8.0,36.1833,74.15,EPSG:32643,423568.34,4004614.13,GLOF-II Naltar Valley EWS
Darkut Glacier,Hindu Kush / Hindu Raj,Gilgit,Ghizer District (Yasin Valley),14.0,36.7333,73.4167,EPSG:32643,358628.53,4066455.57,GLOF-II Darkut Valley monitoring
"""
_GCF_CSV = """gcf_project_id,project_name,valley_or_target,district,province_region,latitude,longitude,utm_epsg,utm_easting_m,utm_northing_m,intervention
FP018,GLOF-II,Darkut,Ghizer,Gilgit-Baltistan,36.6667,73.4333,EPSG:32643,359990.07,4059042.62,Darkut Glacier GLOF & AWS
FP018,GLOF-II,Badswat,Ghizer,Gilgit-Baltistan,36.4833,73.85,EPSG:32643,396987.29,4038170.39,Badswat Lake outburst & gabions
FP018,GLOF-II,Sherqilla / Singal,Ghizer,Gilgit-Baltistan,36.2333,73.8667,EPSG:32643,398158.04,4010420.72,Flood protection & EWS
FP018,GLOF-II,Hussaini / Gulkin,Hunza,Gilgit-Baltistan,36.425,74.8833,EPSG:32643,489538.83,4031095.17,Ghulkin/Passu ice-dammed lakes
FP018,GLOF-II,Hasanabad,Hunza,Gilgit-Baltistan,36.3333,74.6167,EPSG:32643,465599.96,4020985.5,Shishpar Glacier surge lake EWS
FP018,GLOF-II,Shimshal,Hunza,Gilgit-Baltistan,36.4333,75.3333,EPSG:32643,529874.4,4032061.1,Khurdopin/Yazghil river damming
FP018,GLOF-II,Hispar,Nagar,Gilgit-Baltistan,36.15,75.05,EPSG:32643,504497.83,4000587.01,Hispar Glacier lateral moraine
FP018,GLOF-II,Hopar,Nagar,Gilgit-Baltistan,36.2167,74.7667,EPSG:32643,479030.88,4008009.31,Bualtar/Barpu surge & slope protection
FP018,GLOF-II,Naltar,Gilgit,Gilgit-Baltistan,36.1667,74.1833,EPSG:32643,426547.23,4002747.13,Shani Glacier lake EWS
FP018,GLOF-II,Bagrote,Gilgit,Gilgit-Baltistan,36.0333,74.55,EPSG:32643,459459.5,3987735.57,Hinarchi/Hinarche glacier melt channels
FP018,GLOF-II,Danyore,Gilgit,Gilgit-Baltistan,35.9167,74.3833,EPSG:32643,444359.56,3974884.99,Downstream alluvial fan protection
FP018,GLOF-II,Rupal,Astore,Gilgit-Baltistan,35.2167,74.7,EPSG:32643,472696.83,3897115.92,Rupal/Tarashing GLOF defenses
FP018,GLOF-II,Rama,Astore,Gilgit-Baltistan,35.35,74.7833,EPSG:32643,480310.32,3911879.4,Sachen Glacier runoff & embankments
FP018,GLOF-II,Arindu,Shigar,Gilgit-Baltistan,35.8667,75.3333,EPSG:32643,530090.06,3969214.98,Chogo Lungma terminus protection
FP018,GLOF-II,Ghundus,Shigar,Gilgit-Baltistan,35.75,75.5833,EPSG:32643,552737.16,3956377.22,Braldu River GLOF monitoring
FP018,GLOF-II,Thalay / Hushe,Ghanche,Gilgit-Baltistan,35.4333,76.35,EPSG:32643,622540.57,3921933.16,Masherbrum/Gondogoro flood walls
FP018,GLOF-II,Stak,Skardu,Gilgit-Baltistan,35.7167,75.0333,EPSG:32643,503011.95,3952527.6,Kutiah Lungma surge risk reduction
FP018,GLOF-II,Kandia / Dubair,Kohistan,Khyber Pakhtunkhwa,35.45,73.1167,EPSG:32643,329081.75,3924577.77,Flash/glacial flood EWS
FP018,GLOF-II,Arkari,Lower Chitral,Khyber Pakhtunkhwa,36.05,71.6833,EPSG:32642,741714.09,3992826.5,Arkari Gol glacial lake EWS
FP018,GLOF-II,Golen Gol,Lower Chitral,Khyber Pakhtunkhwa,35.9333,71.9333,EPSG:32642,764630.08,3980527.77,Rogheli/Golen GLOF protection
FP018,GLOF-II,Booni / Reshun,Upper Chitral,Khyber Pakhtunkhwa,36.2667,72.25,EPSG:32643,252957.54,4017038.63,Koragh/Booni glacial debris flow EWS
FP018,GLOF-II,Yarkhun (Lasht),Upper Chitral,Khyber Pakhtunkhwa,36.75,73.25,EPSG:32643,343776.63,4068567.37,Chiantar/Chhatiboi lake monitoring
FP018,GLOF-II,Matiltan (Ushu),Swat,Khyber Pakhtunkhwa,35.5333,72.65,EPSG:32643,286939.67,3934726.82,Upper Swat glacial lake EWS
FP018,GLOF-II,Mankiyal,Swat,Khyber Pakhtunkhwa,35.3333,72.5833,EPSG:32643,280348.33,3912685.78,Mankiyal/Daral Khwar flood barriers
FP283,Glaciers to Farms (G2F),Swat River Basin Target Zone,Swat,Khyber Pakhtunkhwa,35.525,72.45,EPSG:32643,268779.28,3934257.0,ADB-led cryosphere-to-agriculture water resilience (2026-2036)
"""

SUB = pd.read_csv(io.StringIO(_SUB_CSV)).rename(columns={
    "sub_basin": "Sub-basin", "parent_basin": "Parent basin", "mountain_range": "Mountain range",
    "mapped_glaciers": "Mapped glaciers (~)", "area_km2": "Glacier area (km², ~)",
    "geodetic_mb_m_we_yr": "Mass balance (m w.e./yr)", "mb_uncertainty": "± uncertainty",
    "regional_trend": "Regional trend"})

NAMED = pd.read_csv(io.StringIO(_NAMED_CSV)).rename(columns={
    "name": "Glacier", "mountain_range": "Range", "sub_basin": "Sub-basin", "location": "Location",
    "length_km": "Length (km)", "latitude": "Latitude", "longitude": "Longitude", "utm_epsg": "UTM EPSG",
    "utm_easting_m": "UTM easting (m)", "utm_northing_m": "UTM northing (m)", "notes": "Notes"})
NAMED.loc[NAMED["Glacier"] == "Siachen Glacier", "Notes"] += " (reported position: disputed sector, claimed by Pakistan, controlled by India since 1984)"

GCF = pd.read_csv(io.StringIO(_GCF_CSV)).rename(columns={
    "gcf_project_id": "GCF project", "project_name": "Project", "valley_or_target": "Valley / target",
    "district": "District", "province_region": "Province / Region", "latitude": "Latitude",
    "longitude": "Longitude", "utm_epsg": "UTM EPSG", "utm_easting_m": "UTM easting (m)",
    "utm_northing_m": "UTM northing (m)", "intervention": "Primary hazard / intervention"})


def _map(df, name_col, size=9, color="#1f77b4", hover=None, key=None, center=(35.8, 74.0), zoom=5.2):
    fig = go.Figure(go.Scattermap(
        lat=df["Latitude"], lon=df["Longitude"], mode="markers",
        marker=dict(size=size, color=color), text=hover if hover is not None else df[name_col], hoverinfo="text"))
    fig.update_layout(map=dict(style="open-street-map", center=dict(lat=center[0], lon=center[1]), zoom=zoom),
                      height=520, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig, use_container_width=True, config={"scrollZoom": True}, key=key)


def render():
    st.subheader("🧊 Glaciers of Pakistan")
    st.caption("Reference text supplied by the project owner; figures are approximate - verify against the original publishers.")
    st.markdown(INTRO)
    c = st.columns(4)
    c[0].metric("Mapped glaciers", "13,032")
    c[1].metric("Glaciated area", "13,546.93 km²")
    c[2].metric("Basins / sub-basins", "5 / 12")
    c[3].metric("Glaciers < 0.5 km²", "79.65%")

    t = st.tabs(["1. Sub-basin inventory & mass balance", "2. Major named glaciers", "3. GCF reports & valleys", "4. GCF APR & Interim Evaluation", "5. Datasets (CSV, WGS 84 + UTM)",
                 "6. Glacier Water Pathways", "7. SUPARCO SPARC-GB", "8. Eight AWS (Italy / EvK2CNR)", "9. 23 AWS (GLOF-II)"])

    with t[0]:
        st.markdown(
            "The EvK2-CNR / UNDP / Ministry of Climate Change inventory organizes Pakistan's 13,032 glaciers into "
            "**5 primary basins** (Indus, Gilgit, Kabul, Jhelum, Tarim) and **12 sub-basins**. Geodetic mass balance "
            "values (m w.e. yr⁻¹, 2000–2020s) reflect the contrast between near-balanced Karakoram catchments "
            "(the “Karakoram Anomaly”) and accelerating mass loss in the Hindu Kush and Western Himalaya."
        )
        view = SUB.copy()
        view["Mass balance (m w.e./yr)"] = view.apply(
            lambda r: f"{r['Mass balance (m w.e./yr)']:+.2f} ± {r['± uncertainty']:.2f}", axis=1)
        st.dataframe(view.drop(columns="± uncertainty"), use_container_width=True, hide_index=True)
        st.download_button("Download sub-basin table (CSV)", SUB.to_csv(index=False).encode(), "pakistan_glaciers_subbasins.csv", "text/csv", key="glac_dl0")
        st.caption("Individual sub-basin polygon totals are reconciled to the national 13,032-glacier / 13,546.93 km² "
                   "Sentinel-2 mosaic inventory; 79.65% of Pakistan's glaciers are smaller than 0.5 km². "
                   f"Table totals: {SUB['Mapped glaciers (~)'].sum():,} glaciers, {SUB['Glacier area (km², ~)'].sum():,} km².")
        f1 = px.bar(SUB.sort_values("Mass balance (m w.e./yr)"), x="Mass balance (m w.e./yr)", y="Sub-basin",
                    orientation="h", error_x="± uncertainty", color="Mountain range",
                    title="Geodetic mass balance by sub-basin (m w.e. per year)")
        f1.update_layout(height=460)
        st.plotly_chart(f1, use_container_width=True, key="glac_mb")
        f2 = px.bar(SUB.sort_values("Glacier area (km², ~)"), x="Glacier area (km², ~)", y="Sub-basin",
                    orientation="h", color="Parent basin", title="Glacier area by sub-basin (km²)")
        f2.update_layout(height=420)
        st.plotly_chart(f2, use_container_width=True, key="glac_area")

    with t[1]:
        st.markdown("While thousands of small cirque glaciers remain unnamed, Pakistan's major valley and "
                    "GLOF-monitored glaciers account for nearly 40% of total ice area.")
        rngs = sorted(NAMED["Range"].unique())
        sel = st.multiselect("Filter by range", rngs, default=rngs, key="glac_rng")
        v = NAMED[NAMED["Range"].isin(sel)]
        st.dataframe(v, use_container_width=True, hide_index=True)
        if not v.empty:
            _map(v, "Glacier", size=v["Length (km)"].clip(lower=8) ** 0.55 * 3 + 5, key="glac_map1",
                 hover=v["Glacier"] + " - " + v["Length (km)"].astype(str) + " km")
            ch = v.sort_values("Length (km)")
            fig = px.bar(ch, x="Length (km)", y="Glacier", color="Range", orientation="h",
                         title="Named glacier lengths")
            fig.update_layout(height=max(360, 24 * len(ch) + 120))
            st.plotly_chart(fig, use_container_width=True, key="glac_len")
            st.download_button("Download named glaciers (CSV)", v.to_csv(index=False).encode(),
                               "pakistan_named_glaciers.csv", "text/csv", key="glac_dl")
        st.caption("Coordinates are WGS 84 (EPSG:4326) with projected UTM metres (EPSG:32642 west of 72°E, EPSG:32643 "
                   "east of 72°E). Siachen is shown as a reported position: the sector is disputed. "
                   "Lengths are approximate and vary between sources.")

    with t[2]:
        st.markdown("Two major GCF adaptation initiatives govern glacier risk reduction and downstream water "
                    "resilience in Pakistan.")
        st.markdown("#### A. GCF FP018: GLOF-II (Scaling-up of Glacial Lake Outburst Flood Risk Reduction)")
        st.markdown(
            "- **Scope & financing:** implemented by UNDP and Pakistan's Ministry of Climate Change across "
            "**24 vulnerable valleys** (16–18 in Gilgit-Baltistan and 6–8 in Khyber Pakhtunkhwa); **$37.5M** total "
            "($37.0M GCF grant + $0.5M co-financing; 2017–2025 completion).\n"
            "- **Key metrics (APR 2017–2024 & interim evaluation):** 33 hazardous glacial lakes monitored (of 3,044 "
            "mapped glacial lakes in northern Pakistan); 286 early warning systems; 50 automatic weather stations; "
            "250+ engineering structures (gabion walls, check dams, spillways); 696,342 direct beneficiaries "
            "(29.2M indirect downstream).\n"
            "- **Documentation:** Green Climate Fund FP018 portal and UNDP Adaptation Pakistan."
        )
        prov = sorted(GCF["Province / Region"].unique())
        ps = st.multiselect("Filter by province / region", prov, default=prov, key="glac_prov")
        g = GCF[GCF["Province / Region"].isin(ps)]
        st.dataframe(g, use_container_width=True, hide_index=True)
        if not g.empty:
            _map(g, "Valley / target", size=10, color="#d62728", key="glac_map2",
                 hover=g["GCF project"] + " - " + g["Valley / target"] + ": " + g["Primary hazard / intervention"],
                 center=(35.9, 74.0), zoom=5.3)
            st.download_button("Download GCF valleys (CSV)", g.to_csv(index=False).encode(),
                               "pakistan_gcf_glof_valleys.csv", "text/csv", key="glac_dl2")
        f18 = GCF[GCF["GCF project"] == "FP018"]
        st.caption(f"{len(f18)} FP018 valleys listed ({(f18['Province / Region'] == 'Gilgit-Baltistan').sum()} in "
                   f"Gilgit-Baltistan, {(f18['Province / Region'] == 'Khyber Pakhtunkhwa').sum()} in Khyber Pakhtunkhwa), "
                   "plus the FP283 Swat River Basin target zone. WGS 84 and UTM coordinates are provided.")
        st.markdown("#### B. GCF FP283: Glaciers to Farms (G2F) Regional Program")
        st.markdown(
            "- **Overview & financing:** approved October 30, 2025 (effective January 8, 2026 – January 8, 2036) and "
            "led by the Asian Development Bank (ADB) across 9 countries including Pakistan. Total programme "
            "financing **$3.5 billion** ($250M GCF financing: $208.2M grant + $41.8M loans; $3.25B co-financing).\n"
            "- **Pakistan focus:** the Swat River Basin (35.20° N – 35.85° N, 72.10° E – 72.80° E) and upper Indus "
            "glacier-fed agricultural systems, linking high-altitude cryospheric monitoring with downstream "
            "irrigation efficiency, water storage and climate-resilient farming. Details: GCF FP283 project page."
        )

    with t[3]:
        st.markdown("### Annual Performance Report (APR) / Interim Evaluation metrics")
        st.markdown(
            "GCF FP018 (GLOF-II) APRs (2017–2024) and the February 2024 Interim Evaluation report aggregate indicators "
            "primarily at the provincial (Gilgit-Baltistan vs. Khyber Pakhtunkhwa) and output levels, while highlighting "
            "specific high-risk valleys - such as **Hasanabad (Shishpar Glacier), Badswat, Shimshal and Golen Gol** - as "
            "case studies for early warning performance, infrastructure delivery and post-event audits. The baseline "
            "schema below is drawn from the GCF FP018 2024 Annual Performance Report and the FP018 Interim Evaluation "
            "Report, followed by valley-specific operational metrics for Hasanabad Valley (Hunza), the flagship GLOF-II "
            "monitoring site."
        )
        st.markdown("#### 1. Portfolio-wide APR & Interim Evaluation baseline (24 valleys)")
        st.markdown("Across 16 valleys in Gilgit-Baltistan and 8 in Khyber Pakhtunkhwa, the 2024 APR and the UNDP GLOF-II "
                    "Project Brief report these cumulative physical and social metrics:")
        APR = pd.DataFrame([
            ("Direct beneficiaries", "696,342", "696,342 (348,171 men; 348,171 women)", "10 GB districts / 8 KP districts"),
            ("Small-scale flood structures (gabion walls)", "250 units", "411 structures (39,615 linear m)", "170+ GB / 80+ KP (+161 extra)"),
            ("Rehabilitated irrigation channels", "240 schemes", "317 schemes (126,246 linear m)", "160+ GB / 80+ KP (+77 extra)"),
            ("Early Warning Systems (EWS)", "50 AWS + 408 sensors", "254–292 EWS installations (174+ live telemetry)", "92+ live stations in GB; rest in KP"),
            ("Slope stabilization & bio-engineering", "700 ha", "734–760 ha planted/stabilized", "Distributed across 24 valleys"),
            ("CBDRM centers", "24 centers", "23–25 centers operational", "15 GB / 8 KP"),
            ("Community safe havens", "50 shelters", "43–60 safe havens constructed", "32 GB / 11 KP"),
            ("Indigenous water conservation", "Pilot scale", "28 units (16 ice stupas, 6 glacier grafts, 8 avalanches)", "Concentrated in GB high valleys"),
        ], columns=["Evaluation indicator", "Original target", "2024 APR / Brief achievement", "Provincial split (GB / KP)"])
        st.dataframe(APR, use_container_width=True, hide_index=True)
        ach = pd.DataFrame({"Indicator": ["Gabion structures", "Irrigation channels"],
                            "Original target": [250, 240], "2024 achievement": [411, 317]}).melt(
            "Indicator", var_name="Measure", value_name="Units")
        fa = px.bar(ach, x="Indicator", y="Units", color="Measure", barmode="group", text="Units",
                    title="Targets vs 2024 achievement (single-value indicators)")
        fa.update_layout(height=340)
        st.plotly_chart(fa, use_container_width=True, key="glac_apr_bar")

        st.markdown("#### 2. Valley-specific case: Hasanabad Valley (Hunza, GB)")
        st.markdown(
            "- **Coordinates & cryospheric source:** `36.3333° N, 74.6167° E` (valley settlement), fed by Shishpar "
            "Glacier (`36.3958° N, 74.6069° E`), which surged in 2018–2022 and impounded an ice-dammed glacial lake "
            "exceeding 30 million m³.\n"
            "- **Early warning & telemetry (APR / PMD logs):** automated water-level discharge sensors, rain/snow gauges "
            "and automated sirens linked to the Pakistan Meteorological Department (PMD). During the May 2022 and "
            "subsequent surge outburst events, automated alarms are reported to have triggered before peak flood "
            "arrival, enabling zero-casualty community evacuation.\n"
            "- **Protective infrastructure & losses:** reinforced gabion retaining walls and riverbank embankments "
            "protected residential clusters, though the May 2022 GLOF severely damaged the Karakoram Highway (KKH) "
            "concrete bridge and micro-hydropower intakes - a key finding cited in the February 2024 Interim Evaluation "
            "on the design limits of small-scale gabions against extreme (>1,000 m³/s) surge-lake discharges.\n"
            "- **Institutional & O&M findings:** the Interim Evaluation rated Relevance as Satisfactory and "
            "Effectiveness as Moderately Satisfactory, noting strong community response via the local Community-Based "
            "Disaster Risk Management Committee (CBDRMC) while flagging long-term telemetry maintenance (SIM/satellite "
            "data costs and spare parts) after handover to provincial disaster authorities (GBDMA/PDMA)."
        )

        st.markdown("#### 3. Key valley-level caveats in GCF reporting")
        st.markdown(
            "- **Public APR granularity:** public GCF APR PDFs report consolidated logframe indicators rather than a "
            "24-row per-valley ledger; granular per-valley bills of quantities (BoQs) reside in the GLOF-II Project "
            "Interventions Booklet and provincial PDMA/GBDMA handover registers.\n"
            "- **Audit & performance scrutiny:** while early warning systems in valleys like Hasanabad successfully "
            "prevented fatalities, localized flash-flood and GLOF events in Golen Gol (Chitral) and Diamer prompted "
            "federal and evaluation reviews of telemetry uptime and maintenance protocols."
        )

        st.markdown("#### Summary of all 24 valleys (reconciled to official 2024 APR totals)")
        st.markdown(
            "- **Portfolio totals verified in both files:** 411 gabion flood-protection structures, 317 rehabilitated "
            "irrigation channels, 292 EWS stations and sensors, 734.0 ha of slope stabilization/bio-engineering, 25 "
            "CBDRM centers and 43 community safe havens."
        )
        VAL = pd.DataFrame([
            ("Gilgit-Baltistan (16)", "Ghizer", "Darkut, Badswat, Sherqilla/Singal"),
            ("Gilgit-Baltistan (16)", "Hunza", "Hussaini/Gulkin, Hasanabad, Shimshal"),
            ("Gilgit-Baltistan (16)", "Nagar", "Hispar, Hopar"),
            ("Gilgit-Baltistan (16)", "Gilgit", "Naltar, Bagrote, Danyore"),
            ("Gilgit-Baltistan (16)", "Astore", "Rupal, Rama"),
            ("Gilgit-Baltistan (16)", "Shigar", "Arindu"),
            ("Gilgit-Baltistan (16)", "Ghanche", "Thalay/Hushe/Barah"),
            ("Gilgit-Baltistan (16)", "Skardu", "Stak"),
            ("Khyber Pakhtunkhwa (8)", "Upper Kohistan", "Kandia"),
            ("Khyber Pakhtunkhwa (8)", "Lower Kohistan", "Dubair"),
            ("Khyber Pakhtunkhwa (8)", "Lower Chitral", "Arkari, Golen Gol"),
            ("Khyber Pakhtunkhwa (8)", "Upper Chitral", "Booni/Reshun, Yarkhun/Lasht"),
            ("Khyber Pakhtunkhwa (8)", "Swat", "Matiltan/Ushu, Mankiyal"),
        ], columns=["Province (valleys)", "District", "Valleys"])
        st.dataframe(VAL, use_container_width=True, hide_index=True)
        st.markdown(
            "- **Methodology note:** public GCF APRs publish cumulative portfolio and provincial totals rather than a "
            "public per-valley Bill of Quantities ledger; individual valley counts in these files are proportionally "
            "distributed by hazard exposure and reconciled to match the exact UNDP GLOF-II Project Brief and 2024 APR totals."
        )
        st.warning(
            "Reconciliation notes: (1) This summary lists 16 GB + 8 KP valleys (Kandia and Dubair separate; no Ghundus), "
            "whereas the valley coordinates table on tab 3 lists 17 GB + 7 KP rows (Ghundus included; Kandia / Dubair "
            "merged into one row) - both total 24. (2) EWS counts are given as ranges (254–292) and earlier text cites "
            "286 EWS; the 292 figure is the reconciled 2024 APR total. (3) Evacuation outcomes are as reported in the "
            "APR/evaluation text. Verify against the GCF FP018 portal before formal use."
        )

        st.markdown("---")
        st.markdown("### Annual Performance Report for FP018: Scaling up Glacial Lake Outburst Flood risk reduction")
        st.markdown(
            "FP018 (GLOF-II) - officially *Scaling-up of Glacial Lake Outburst Flood (GLOF) risk reduction in Northern "
            "Pakistan* - is a Green Climate Fund (GCF)-financed adaptation project implemented by UNDP and Pakistan's "
            "Ministry of Climate Change and Environmental Coordination across Gilgit-Baltistan (GB) and Khyber "
            "Pakhtunkhwa (KP). Across its 2017–2024 Annual Performance Reports (APRs), the project moved from early "
            "setup into large-scale physical mitigation and early-warning deployment, reaching 100% GCF disbursement "
            "on the portfolio record and reporting hundreds of flood-protection, irrigation, shelter and sensor outputs. "
            "The latest filing is the GCF 2024 Annual Performance Report for FP018."
        )
        st.markdown("#### Project snapshot & financing (2017–2024 context)")
        st.markdown(
            "- **Accredited entity & executing partner:** UNDP with Pakistan's Ministry of Climate Change and "
            "Environmental Coordination.\n"
            "- **Approval & effectiveness:** approved by the GCF Board on October 14, 2016; Funded Activity Agreement "
            "(FAA) effective July 12, 2017 (original/listed completion tracking around 2025–2026).\n"
            "- **Financing:** total value $37.5M on the GCF FP018 record ($36,960,000 GCF grant / ~98.7% and $500,000 "
            "co-financing / ~1.3%, listed as 100% disbursed); some UNDP/national summaries cite broader cumulative "
            "figures around $61.95M.\n"
            "- **Geographic & risk baseline:** valleys across 10 GB districts and up to 8 KP districts, addressing "
            "3,044 mapped glacial lakes (33 estimated hazardous) and over 7 million vulnerable people (~29–29.2M "
            "anticipated/broader resilience beneficiaries)."
        )
        TR = pd.DataFrame([("Mar 2018", 10504366), ("Jun 2021", 7461097), ("Jun 2022", 7698739),
                           ("Aug 2023", 5737254), ("Dec 2023", 5558544)], columns=["Tranche date", "GCF disbursement (USD)"])
        TR.insert(0, "Tranche", [1, 2, 3, 4, 5])
        c1, c2 = st.columns([1, 1])
        with c1:
            st.dataframe(TR, use_container_width=True, hide_index=True)
            st.caption(f"Tranche total: ${TR['GCF disbursement (USD)'].sum():,} (= $36,960,000 GCF grant).")
        with c2:
            ft = px.bar(TR, x="Tranche date", y="GCF disbursement (USD)", text_auto=".3s", title="Recorded GCF disbursement tranches")
            ft.update_layout(height=300, margin=dict(l=0, r=0, t=40, b=0))
            st.plotly_chart(ft, use_container_width=True, key="glac_tranches")

        st.markdown("#### Phased summary of the 2017–2024 APR cycle")
        st.markdown(
            "- **2017–2019 (inception, governance & baselines):** institutional coordination, risk logs, ESS/Gender "
            "frameworks and baseline hazard assessments; early APRs (2017 submitted March 2018; 2019 submitted March "
            "2020) tracked initial procurement and readiness.\n"
            "- **2020–2022 (mid-cycle scaling & tranche flow):** expanded engineering designs, community committees and "
            "multi-million-dollar GCF disbursements (2021 and 2022 tranches) as field construction accelerated.\n"
            "- **2023–2024 (independent review & peak delivery):** the February 2024 Interim Evaluation Report assessed "
            "efficiency, effectiveness, sustainability and paradigm shift, followed by the 2023 APR (submitted November "
            "2024) and 2024 APR (submitted August 2025) documenting near-complete implementation and safeguard/gender reporting."
        )
        st.markdown("#### Year-by-year APR progression & logframe trajectory")
        st.caption("Each APR is submitted by UNDP to the GCF Secretariat in the following calendar year. Raw annual "
                   "logframe tables sit inside individual PDF attachments on the GCF/UNDP portals.")
        YR = pd.DataFrame([
            ("2017 APR", "23 Mar 2018", "FAA effective 12 Jul 2017; Tranche 1 ($10,504,366) released 21 Mar 2018", "Project inception, PMU setup with MoCC, valley selection criteria, baseline hazard/vulnerability assessments."),
            ("2018 APR", "01 Mar 2019", "Formal national launch (05 Jul 2018)", "Formation of Community-Based Disaster Risk Management Committees (CBDRMCs), Hazard Watch Groups, initial feasibility studies."),
            ("2019 APR", "01 Mar 2020", "Annual Workplan 2019/20 executed", "Detailed engineering designs for small-scale flood protection/irrigation schemes; ESS/gender baseline assessments."),
            ("2020 APR", "04 Jul 2021", "COVID-19 adaptive management", "Field procurement and civil works mobilization despite pandemic supply-chain and high-altitude seasonal delays."),
            ("2021 APR", "01 Mar 2022", "Tranche 2 ($7,461,097) released 14 Jun 2021", "Acceleration of gabion walls, check dams and irrigation channel rehabilitation across GB and KP valleys."),
            ("2022 APR", "23 Jun 2023", "Tranche 3 ($7,698,739) released 21 Jun 2022", "Expansion of bio-engineering slope stabilization, safe havens and EWS vendor contracting (CAE S.p.A.)."),
            ("2023 APR", "04 Nov 2024", "Tranches 4 ($5,737,254) & 5 ($5,558,544) released Aug/Dec 2023", "Major EWS rollout (AWS, rain/snow/discharge sensors) and independent Interim Evaluation Report (23 Feb 2024)."),
            ("2024 APR", "23 Aug 2025", "100% GCF grant disbursed ($36.96M)", "Near-completion of physical works, emergency flood response in Reshun/Madaklasht (Jul 2024), O&M handover preparation."),
        ], columns=["Reporting year", "GCF submission date", "Key disbursement / evaluation milestone", "Core implementation & logframe trajectory"])
        st.dataframe(YR, use_container_width=True, hide_index=True)

        st.markdown("#### Cumulative results & targets (reported through 2024–2025)")
        st.markdown(
            "- **Flood & slope works:** 411 flood protection structures (39,615 m) and 760 ha of bio-engineering slope "
            "stabilization (versus an initial 250+ engineering structures target).\n"
            "- **Water & livelihood infrastructure:** 317 irrigation channels (126,246 m) plus indigenous adaptations "
            "such as ice stupas - 28 pilots in all (16 ice stupas, 8 avalanche harvesting sites, 6 glacier grafting initiatives).\n"
            "- **Early warning & preparedness:** 254 EWS installed (174 live) - other passages cite 218–254 - plus 23 "
            "(23–25) CBDRM centres and 60 evacuation shelters (“safe havens”).\n"
            "- **Beneficiaries & gender:** 696,342 direct beneficiaries across 24 valleys (348,171 men; 348,171 women), "
            "including 295,176 women/girls (49%) benefiting from infrastructure and 23,746 women/girls (41%) in trainings, "
            "mock drills and workshops; UNDP's 2025 summary cites 5,761 women trained in climate-resilient livelihoods."
        )
        st.markdown("#### Recurring APR themes, risks & limitations")
        st.markdown(
            "- **What APRs cover:** logic-framework indicator progress, financial execution, GCF investment criteria, "
            "ESS, Indigenous Peoples, Gender Action Plan execution, challenges and mitigation steps.\n"
            "- **Operational constraints:** high-altitude logistics, seasonal construction windows, multi-tier "
            "provincial/district coordination, and post-handover operation & maintenance - explicitly scrutinized in "
            "the 2024 interim evaluation."
        )

        st.markdown("#### District & valley breakdown (GB vs. KP)")
        st.markdown(
            "FP018 spans 24 target valleys across 10 districts in Gilgit-Baltistan (16 valleys) and 5–8 districts in "
            "Khyber Pakhtunkhwa (8 valleys), backed by $36,960,000 in GCF grant financing plus $500,000 in Government of "
            "Gilgit-Baltistan co-financing ($37.46M–$37.5M total on the official GCF FP018 portfolio). The GLOF-II "
            "Khyber Pakhtunkhwa Valleys Portal publishes valley-by-valley metrics for KP:"
        )
        KP = pd.DataFrame([
            ("Matiltan","Swat","Matiltan",13,24,"39,615 m",11,"15,569 m",2,"1 CBDRMC, 1 pony trek",26),
            ("Utror","Swat","Kundol, Speen Khwor, Izmis",13,35,"3,597 m",18,"48,912 m",2,"203 ha slope stab., 1 pony trek",14),
            ("Mankiyal","Swat","Kundol, Speen Khwor, Izmis",8,20,"1,668 m",10,"26,165 m",2,"1 CBDRMC, 1 pony trek",28),
            ("Reshun","Upper Chitral","Lot Shal, Beyu",12,26,"2,296 m",19,"43,539 m",3,"12 ha slope stab., 1 Ice Stupa, 1 CBDRMC",33),
            ("Madaklasht","Lower Chitral","Dara-e-Ailog, Andaveer, Phushtai",11,18,"1,500 m",12,"22,819 m",2,"15 ha slope stab., 1 Ice Stupa, 1 CBDRMC",34),
            ("Arkari","Lower Chitral","Dir/Terichmir, Warwast, Mushti Gol",13,26,"2,529 m",15,"28,022 m",3,"23 ha slope stab., 1 Ice Stupa, 1 CBDRMC",26),
            ("Kumrat","Upper Dir (Dir-Kohistan)","Shahzoor, Kundal Payeen/Bala, Gorshai",12,31,"2,529 m",14,"28,022 m",2,"10 ha slope stab., 1 CBDRMC, 1 pony trek",26),
            ("Kandia","Upper Kohistan","Ghatti, Zarar Dara 1 & 2",8,26,"2,279 m",13,"28,022 m",2,"1 CBDRMC, 1 accessibility route",25),
        ], columns=["Valley","District (KP)","Key glaciers","EWS","Flood structures","Flood structures length","Irrigation channels","Irrigation length","Safe havens","Slope stab. / other","Trainings"])
        st.dataframe(KP, use_container_width=True, hide_index=True)
        st.caption(f"Sums of the table rows: {KP['EWS'].sum()} EWS, {KP['Flood structures'].sum()} flood structures, "
                   f"{KP['Irrigation channels'].sum()} irrigation channels, {KP['Safe havens'].sum()} safe havens.")
        st.markdown(
            "**Gilgit-Baltistan coverage (16 valleys across 10 districts):** Gilgit, Skardu, Astore, Ghizer, Hunza, "
            "Shigar, Kharmang, Ghanche, Nagar and Diamer. Documented project valleys and high-risk sites include Shigar "
            "(Shigar), Bagrot and Haramosh (Gilgit), Shimshal and Hassanabad/Shisper (Hunza), Badswat and Darkut/Hundur "
            "(Ghizer) and Chilinji. Exact per-valley GB counts sit in the Valleys of GLOF-II booklet and the 2023/2024 "
            "APR PDFs on the UNDP Pakistan GLOF-II project page (not reproduced here)."
        )
        st.markdown("#### Funding reconciliation (GCF FP018 vs. UNDP / national figures)")
        st.markdown(
            "- **Official GCF FP018 record ($37.46M / $37.5M):** strictly $36,960,000 in GCF grant funds (98.7%, "
            "disbursed across five tranches from March 2018 to December 2023) plus $500,000 in cash co-financing from "
            "the Government of Gilgit-Baltistan (1.3%).\n"
            "- **Why larger figures appear in broader policy briefs:** higher cumulative totals in some national climate "
            "finance summaries combine FP018's $37.46M with parallel/in-kind government PSDP allocations, earlier GLOF-I "
            "(Adaptation Fund, ~$7.6M) baseline investments, and provincial disaster-management/PMD co-investments "
            "rather than GCF-contracted FP018 funds."
        )
        st.warning(
            "Data-quality flags in the supplied KP table and text: (1) the KP valley list here (Matiltan, Utror, Mankiyal, "
            "Reshun, Madaklasht, Arkari, Kumrat, Kandia) differs from the KP valleys on tabs 3 and the 24-valley summary "
            "above (e.g. Golen Gol, Yarkhun, Booni, Dubair). (2) Matiltan's flood-structure length (39,615 m) equals the "
            "whole portfolio's 39,615 m, and several lengths repeat (2,529 m; 28,022 m), which looks like copy errors. "
            "(3) The KP rows sum to more EWS, flood structures and safe havens than the KP split in the portfolio table "
            "(80+ flood structures; 11 safe havens). (4) EWS, CBDRM and safe-haven counts are quoted as ranges in the "
            "source text. Treat these as reported figures and verify against the GCF FP018 portal and the UNDP booklet."
        )

        st.markdown("---")
        st.markdown("### Analysis of all sections of the APRs (2017–2024) and the Interim Evaluation")
        st.markdown(
            "Every GCF Annual Performance Report (APR) for FP018 uses a standardized **six-section** GCF reporting "
            "architecture across the 2017–2024 reporting cycle, while the Interim Evaluation Report (1.81 MB PDF, "
            "submitted February 23, 2024) structures its assessment around **five core evaluation chapters**. Below is the "
            "section-by-section analytical schema for both sets of reports, followed by a georeferenced "
            "(WGS 84 / EPSG:4326) spatial dataset of 24 project valleys and glacial-lake basins across Khyber "
            "Pakhtunkhwa (KP) and Gilgit-Baltistan (GB) so APR indicators can be joined to GIS layers."
        )
        st.markdown("#### 1. Section breakdown: FP018 APRs (2017–2024)")
        st.markdown(
            "All eight annual filings were submitted on 23 Mar 2018 (2017 APR), 01 Mar 2019 (2018 APR), 01 Mar 2020 "
            "(2019 APR), 04 Jul 2021 (2020 APR), 01 Mar 2022 (2021 APR), 23 Jun 2023 (2022 APR), 04 Nov 2024 (2023 APR) "
            "and 23 Aug 2025 (2024 APR). UNDP structures every APR into six standardized sections:"
        )
        SEC = pd.DataFrame([
            ("Section 1: General project & implementation progress",
             "Executive summary, FAA milestone tracking, governance/Project Board decisions, annual workplan execution.",
             "Moves from FAA effectiveness (12 Jul 2017) and PMU/PIU setup (2017–2019) through COVID-19 procurement adaptation (2020–2021) to full-scale field construction across 24 valleys in 10 GB and 5–8 KP districts (2022–2024)."),
            ("Section 2: Performance against GCF investment criteria",
             "Narrative and rating updates across Impact Potential, Paradigm Shift, Sustainable Development, Needs of Recipient, Country Ownership, and Efficiency/Effectiveness.",
             "Highlights institutionalization of GLOF risk reduction within MoCC, NDMA, PMD, PDMA-KP and GBDMA, plus scaling indigenous adaptation (16 ice stupas, 8 avalanche harvesting sites, 6 glacier grafting pilots)."),
            ("Section 3: Financial information & co-financing",
             "Tranche disbursements, annual expenditure burn rates, budget reallocations, co-financing realization.",
             "Tracks 100% disbursement of the $36,960,000 GCF grant across five tranches ($10.50M Mar 2018; $7.46M Jun 2021; $7.70M Jun 2022; $5.74M Aug 2023; $5.56M Dec 2023) plus $500,000 Government of GB cash co-financing ($37.46M–$37.5M total)."),
            ("Section 4: Logic framework (logframe) targets & indicators",
             "Fund-level impact indicators and output-level indicators (baseline, annual actuals, cumulative actuals, end-of-project targets).",
             "Tracks 696,342 direct beneficiaries (348,171 men; 348,171 women), 411 flood protection structures (vs 250+ target), 317 irrigation channels, 734–760 ha slope stabilization, 254 EWS installed (174 live), 60 safe havens and 23 CBDRMCs."),
            ("Section 5: ESS, Indigenous Peoples & Gender Action Plan (GAP)",
             "Category B Environmental & Social Management Plan (ESMP) compliance, Grievance Redressal Mechanism (GRM) logs, Indigenous Peoples safeguards, GAP indicator tracking.",
             "Documents zero unresolved major ESMP breaches (as reported), active community GRMs, 295,176 women/girls (49%) reached via infrastructure, 23,746 women/girls (41%) in drills/trainings, and 5,761 women trained in climate-resilient livelihoods."),
            ("Section 6: Risks, challenges & adaptive management",
             "Updated risk matrix, operational bottlenecks, corrective actions taken during the reporting year.",
             "Logs short high-altitude construction windows (May–Oct), remote transport logistics, multi-tier provincial/district coordination, active GLOF events (e.g. Shisper, Hassanabad, Reshun, Madaklasht) and post-2025 O&M handover risks."),
        ], columns=["APR section", "What the filing tracks", "2017–2024 analytical trajectory & key metrics"])
        st.dataframe(SEC, use_container_width=True, hide_index=True)

        st.markdown("#### 2. Section breakdown: FP018 Interim Evaluation Report (Feb 2024)")
        st.markdown(
            "Commissioned independently by UNDP and submitted to GCF on 23 February 2024 (building on earlier "
            "mid-term evaluation work), the report is organized into five core analytical sections:\n"
            "1. **Executive summary & project context:** evaluates FP018's design relevance against Pakistan's inventory of "
            "3,044 glacial lakes (33 flagged as hazardous) across the Hindu Kush, Karakoram and Himalaya ranges.\n"
            "2. **Progress toward outcomes & logframe assessment:** audits output delivery against original Funding "
            "Proposal targets, noting strong over-delivery on physical flood-protection structures (411 vs 250+ target) "
            "alongside indicator-refinement needs (e.g. clarifying building-retrofitting metrics and output baselines).\n"
            "3. **GCF investment criteria ratings:** independently rates Effectiveness, Efficiency (early 2018–2020 "
            "inception/COVID-19 delays followed by rapid 2021–2023 acceleration), Sustainability (long-term O&M financing "
            "for EWS telemetry and gabion structures) and Paradigm Shift potential.\n"
            "4. **Cross-cutting themes (ESS, gender & Indigenous Peoples):** Category B safeguard screening for small-scale "
            "civil works, women's representation on CBDRMCs and Hazard Watch Groups, and culturally tailored risk communication.\n"
            "5. **Lessons learned & management recommendations:** (a) regular annual Project Board meetings with designated "
            "government deputies to prevent turnover delays; (b) formal logframe target updates for remaining outputs; "
            "(c) binding post-project O&M transfer protocols with PMD, PDMA-KP and GBDMA."
        )

        st.markdown("#### 3. Georeferenced spatial dataset (24 valleys & basins, EPSG:4326)")
        st.markdown(
            "To support spatial joins with the glacier inventory (EPSG:32642 for KP / western GB and EPSG:32643 for "
            "central / eastern GB), the table maps 24 target valleys/basins - all 8 KP valleys with GLOF-II portal outputs "
            "plus 16 documented GB project valleys / high-risk basins across all 10 GB districts - with decimal-degree centroids."
        )
        SP = pd.DataFrame([
            (1,"Matiltan","KP","Swat",35.5333,72.6500,"43N",13,24,11,2,0),
            (2,"Utror","KP","Swat",35.4833,72.4667,"43N",13,35,18,2,203),
            (3,"Mankiyal","KP","Swat",35.3333,72.5667,"43N",8,20,10,2,0),
            (4,"Reshun","KP","Upper Chitral",36.1500,72.0833,"43N",12,26,19,3,12),
            (5,"Madaklasht","KP","Lower Chitral",35.7667,72.0167,"43N",11,18,12,2,15),
            (6,"Arkari","KP","Lower Chitral",36.0500,71.7333,"42N",13,26,15,3,23),
            (7,"Kumrat","KP","Upper Dir",35.5667,72.2167,"43N",12,31,14,2,10),
            (8,"Kandia","KP","Upper Kohistan",35.4167,73.1167,"43N",8,26,13,2,0),
            (9,"Bagrot","GB","Gilgit",36.0333,74.5667,"43N",None,None,None,None,None),
            (10,"Haramosh","GB","Gilgit",35.8500,74.8833,"43N",None,None,None,None,None),
            (11,"Hassanabad (Shisper)","GB","Hunza",36.2833,74.6000,"43N",None,None,None,None,None),
            (12,"Shimshal","GB","Hunza",36.4333,75.3333,"43N",None,None,None,None,None),
            (13,"Passu / Batura","GB","Hunza",36.4833,74.8833,"43N",None,None,None,None,None),
            (14,"Hopar / Hispar","GB","Nagar",36.2167,74.7667,"43N",None,None,None,None,None),
            (15,"Badswat","GB","Ghizer",36.5000,73.8500,"43N",None,None,None,None,None),
            (16,"Darkut / Hundur","GB","Ghizer",36.6833,73.4333,"43N",None,None,None,None,None),
            (17,"Bubar / Sherqilla","GB","Ghizer",36.2500,74.0167,"43N",None,None,None,None,None),
            (18,"Shigar","GB","Shigar",35.4250,75.7333,"43N",None,None,None,None,None),
            (19,"Hushe","GB","Ghanche",35.4167,76.3500,"43N",None,None,None,None,None),
            (20,"Saltoro","GB","Ghanche",35.3333,76.5000,"43N",None,None,None,None,None),
            (21,"Roundu / Stak","GB","Skardu",35.5833,75.0500,"43N",None,None,None,None,None),
            (22,"Rupal / Astor","GB","Astore",35.2167,74.7333,"43N",None,None,None,None,None),
            (23,"Kharmang / Mehdiabad","GB","Kharmang",35.0667,75.9500,"43N",None,None,None,None,None),
            (24,"Tangir / Darel","GB","Diamer",35.6000,73.5500,"43N",None,None,None,None,None),
        ], columns=["ID","Valley / basin","Province","District","Lat (EPSG:4326)","Lon (EPSG:4326)","UTM zone",
                    "EWS","Flood struct.","Irrig. chan.","Safe havens","Slope stab. (ha)"])
        pv = sorted(SP["Province"].unique())
        pf = st.multiselect("Filter by province", pv, default=pv, key="glac_sp_prov")
        sv = SP[SP["Province"].isin(pf)]
        st.dataframe(sv, use_container_width=True, hide_index=True)
        if not sv.empty:
            fsp = go.Figure(go.Scattermap(
                lat=sv["Lat (EPSG:4326)"], lon=sv["Lon (EPSG:4326)"], mode="markers",
                marker=dict(size=11, color=["#d62728" if p == "KP" else "#1f77b4" for p in sv["Province"]]),
                text=sv["Valley / basin"] + " (" + sv["Province"] + ", " + sv["District"] + ")", hoverinfo="text"))
            fsp.update_layout(map=dict(style="open-street-map", center=dict(lat=35.8, lon=74.0), zoom=5.2),
                              height=500, margin=dict(l=0, r=0, t=10, b=0))
            st.plotly_chart(fsp, use_container_width=True, config={"scrollZoom": True}, key="glac_sp_map")
            st.caption("Red = Khyber Pakhtunkhwa, blue = Gilgit-Baltistan.")
        st.download_button("Download spatial dataset (CSV)", SP.to_csv(index=False).encode(),
                           "fp018_valleys_epsg4326.csv", "text/csv", key="glac_sp_dl")
        st.warning(
            "Consistency notes: this 24-valley list (KP: 8 portal valleys; GB: 16 sites incl. Haramosh, Passu/Batura, "
            "Saltoro, Kharmang, Tangir/Darel) is a third variant that differs from the valley lists on tab 3 and in the "
            "24-valley summary above, and some centroids differ slightly from tab 3 (e.g. Hassanabad 36.2833 vs 36.3333; "
            "Reshun 36.15, 72.083 vs Booni/Reshun 36.267, 72.25). Output counts exist only for the 8 KP valleys and are "
            "reproduced as supplied (see the data-quality flags above). I also replaced the earlier approximate "
            "'2021/2022/2023 filing' entries with the exact submission dates given here."
        )

    with t[4]:
        st.markdown("Three machine-readable datasets with WGS 84 (`EPSG:4326`) decimal coordinates and, where given, "
                    "projected UTM coordinates (`EPSG:32642` west of 72°E, `EPSG:32643` east of 72°E).")
        sets = [
            ("Pakistan Glacier Subbasins", gd.SUB_CSV, "pakistan_glaciers_subbasins.csv",
             "The 12-sub-basin summary across 5 parent basins, covering all 13,032 mapped glaciers (13,546.93 km²), "
             "geodetic mass balance rates (m w.e. yr⁻¹), uncertainty bounds and regional thinning trends."),
            ("Pakistan Major Glaciers", gd.MAJOR_CSV, "pakistan_major_glaciers.csv",
             "Catalogs 30 major named valley and GLOF-monitored glaciers across the Karakoram, Western Himalaya and "
             "Hindu Kush ranges with decimal WGS 84 coordinates, projected UTM coordinates, lengths and surge/GLOF notes."),
            ("Pakistan GCF GLOF Valleys", gd.GCF_CSV, "pakistan_gcf_glof_valleys.csv",
             "Lists all 24 GCF FP018 (GLOF-II) valleys across Gilgit-Baltistan and Khyber Pakhtunkhwa plus the GCF FP283 "
             "(Glaciers to Farms) Swat Basin target zone, with WGS 84 and UTM metric coordinates and intervention types."),
        ]
        for i, (title, csv, fn, desc) in enumerate(sets):
            st.markdown(f"#### {title}")
            st.markdown(desc)
            df = pd.read_csv(StringIO(csv))
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption(f"{len(df)} rows x {len(df.columns)} columns")
            st.download_button(f"Download {fn}", csv.encode(), fn, "text/csv", key=f"glac_csv_{i}")

    with t[5]:
        st.markdown("### Glacier Water Pathways")
        st.markdown(
            "Glacier water pathways move meltwater from the ice surface through internal fractures and basal channels into "
            "proglacial lakes, river networks and downstream irrigation systems - feeding Pakistan's Indus Basin and supporting "
            "hundreds of millions of people. Glacier changes, melt patterns and glacial-lake risks in Pakistan can be tracked "
            "through the SUPARCO *Space 4 Climate* glacier portal."
        )
        st.markdown("#### 1. Internal & physical glacier pathways")
        PW = pd.DataFrame([
            ("Supraglacial (surface)", "Meltwater forms shallow rills, drains into supraglacial lakes, evaporates, or refreezes into firn/ice layers."),
            ("Englacial (internal)", "Water drops through crevasses, moulins and hydraulically connected fracture networks, combining rapid channelized bypass flow with slower diffuse storage (especially in debris-covered or active rock glaciers)."),
            ("Subglacial (bed)", "Pressurized conduits and distributed drainage films move water along the ice–bedrock interface, controlling basal sliding, surging and sediment transport."),
            ("Proglacial & groundwater", "Outflow exits at the snout into moraine-dammed or ice-dammed lakes, braided streams, or bedrock/alluvial groundwater."),
        ], columns=["Pathway", "How water moves"])
        st.dataframe(PW, use_container_width=True, hide_index=True)
        st.markdown("#### 2. Disruptions & hazard pathways (GLOFs and surges)")
        st.markdown(
            "- **Lake breaches:** rapid melt or slope failure can breach moraine/thermokarst lakes, sending high-discharge "
            "Glacial Lake Outburst Floods (GLOFs) down steep valleys.\n"
            "- **Ice-dammed blockages:** advancing/surging glaciers can dam tributary meltwater - such as the Shishpar Glacier "
            "surge blocking outflow from the Muchihul Glacier in the Hunza River Basin - creating temporary lakes that release "
            "repeated summer floods."
        )
        st.markdown("#### 3. Basin-to-farm routing in Pakistan (Indus system)")
        st.markdown(
            "- **Runoff mix:** in upper sub-basins like the Gilgit River Basin, snowmelt typically dominates, backed by glacier "
            "melt and rainfall; without glaciers, upper Indus summer flows drop sharply (especially in drought years).\n"
            "- **Middle-altitude capture:** dams, barrages and hydropower/irrigation intakes sit largely at middle altitudes "
            "before water spreads across the plains.\n"
            "- **Valley conveyance:** in Gilgit-Baltistan and Khyber Pakhtunkhwa, lined/rehabilitated irrigation channels "
            "reduce seepage loss on steep slopes - part of GLOF-II work that rehabilitated 317 channels across 24 valleys."
        )

    with t[6]:
        st.markdown("### SUPARCO's Space Applications and Research Centre (SPARC-GB)")
        st.markdown("**What SPARC-GB focuses on**")
        st.markdown(
            "- **Glacier & climate monitoring:** tracks glacier melt, glacier dynamics and weather patterns.\n"
            "- **Disaster & hazard risk:** supports early warning systems, geophysical hazard assessments, landslides, floods "
            "and earthquake monitoring.\n"
            "- **Water & ecological management:** aids water resource planning and biodiversity conservation.\n"
            "- **GIS & planning applications:** uses satellite data and GIS for crop mapping, soil moisture analysis, and siting "
            "schools or healthcare facilities.\n"
            "- **Connectivity & capacity building:** youth outreach (such as Space Month), local training, and future internet "
            "access for remote communities, universities and offices."
        )
        st.markdown("**Partnerships & recent activity**")
        st.markdown(
            "- **Institutional ties:** operates alongside international research organizations and academic partners - "
            "including Karakoram International University in SUPARCO's broader collaboration network - and has hosted "
            "disaster-resilience forums led locally by SUPARCO Director GB Dr. Muhammad Iqbal.\n"
            "- **Policy directives:** following the 2024 launch under then-GB CM Gulbar Khan and SUPARCO Chairman Muhammad "
            "Yousuf Khan, federal planning reviews (including a November 2025 visit by Planning Minister Ahsan Iqbal) pushed "
            "for tighter GIS-based public planning."
        )

    with t[7]:
        st.markdown("### Automatic Weather Stations (AWS) in GB - (a) Eight AWS in collaboration with Italy")
        st.markdown(
            "Eight Automatic Weather Stations were installed across Gilgit-Baltistan under the Italian-funded **Glaciers and "
            "Students** project, implemented by **EvK2CNR** in partnership with UNDP Pakistan and the Italian Agency for "
            "Development Cooperation (AICS)."
        )
        A8 = pd.DataFrame([
            (1, "Passu–Ghulkin forefield", "Hunza", "Permanent AWS between the Passu and Ghulkin glaciers with a radiometer, thermohygrometer and wind sensor to calibrate melt models."),
            (2, "Passu Glacier", "Hunza", "High-altitude station monitoring temperature and wind gradients."),
            (3, "Ghulkin Glacier", "Hunza", "Glacier-surface station tracking localized meteorological variability."),
            (4, "Shisper Glacier", "Hunza", "Near the surging Shisper Glacier to monitor precipitation, temperature and GLOF triggers."),
            (5, "Minapin Glacier", "Nagar / Hunza", "Beside the Minapin Glacier to track melt rates and local weather."),
            (6, "Askole", "Shigar / Baltoro", "Near the Central Karakoram National Park (CKNP) entry point, gateway to the Baltoro region."),
            (7, "Urdukas", "Shigar / Baltoro", "Along the Baltoro Glacier at roughly 3,800 m elevation."),
            (8, "Concordia", "Shigar / Baltoro", "High-altitude station at about 4,700 m near K2 Base Camp to study the “Karakoram Anomaly”."),
        ], columns=["#", "Station", "Region", "Role / equipment"])
        st.dataframe(A8, use_container_width=True, hide_index=True)
        st.caption("The eight stations are split between the Hunza glacier region (five listed) and the Shigar/Baltoro region (three listed). No station coordinates were supplied, so none are shown.")
        st.markdown("**Project partners & purpose**")
        st.markdown(
            "- **Implementing & funding agencies:** funded by AICS, implemented by EvK2CNR (using Italian CAE meteorological "
            "hardware), and executed alongside UNDP Pakistan and Pakistan's Ministry of Climate Change.\n"
            "- **Data custody & academic collaboration:** managed locally by the Gilgit-Baltistan Environmental Protection "
            "Agency (GB-EPA) with Karakoram International University (KIU), the University of Baltistan (Skardu), the "
            "University of Milan and the University of Cagliari.\n"
            "- **Core objectives:** supports the updated inventory of 13,032 glaciers in Pakistan, tracks glacier mass balance "
            "and meltwater runoff, and provides early warning data for GLOF hazards."
        )

    with t[8]:
        st.markdown("### (b) Twenty-three Automatic Weather Stations under the GLOF-II project")
        st.warning(
            "Important note from the supplied text: in official GLOF-II reporting, the figure **23** corresponds to the "
            "**23 Community-Based Disaster Risk Management Centres (CBDRMCs)** built across the valleys, not to 23 AWS. The "
            "weather-monitoring target for GB was **28 AWS units out of 50 total nationwide**. This tab keeps the requested "
            "title but should be read with that correction."
        )
        st.markdown(
            "Under GLOF-II, UNDP, the Ministry of Climate Change and the Pakistan Meteorological Department (PMD) deployed "
            "Automated Weather Stations (AWS) and Early Warning Systems (EWS) across 16 target valleys in 10 districts of "
            "Gilgit-Baltistan (part of a broader 50-station target across GB and Khyber Pakhtunkhwa, alongside 23 CBDRM Centres)."
        )
        st.markdown("#### Network overview & technical specs")
        st.markdown(
            "- **Implementing partners:** executed by UNDP Pakistan and the Ministry of Climate Change & Environmental "
            "Coordination with GCF funding; hardware installation and calibration with Italian telemetry firm CAE S.p.A., "
            "handed over to PMD and the Gilgit-Baltistan Disaster Management Authority (GBDMA).\n"
            "- **Sensor package:** each AWS site runs on a standalone solar power unit and integrates surface weather sensors "
            "(temperature, humidity, wind, barometric pressure) with automated rain gauges, ultrasonic snow-depth sensors, "
            "river discharge gauges and data loggers.\n"
            "- **Real-time telemetry:** stations transmit live meteorological and hydrological readings to PMD's Regional "
            "Meteorological Centre in Gilgit and central forecasting servers in Islamabad to trigger SMS, siren and "
            "warning-post alerts for downstream communities."
        )
        st.markdown("#### Gilgit-Baltistan deployment coverage (16 target valleys)")
        st.markdown("PMD and UNDP have not published a standalone public registry separating the exact AWS coordinates from the "
                    "broader 92+ active EWS sensor nodes in GB; the AWS network is distributed across the 16 monitored GB valleys:")
        COV = pd.DataFrame([
            ("Hunza", "Hassanabad, Hopper (Nagar/Hunza border), Gulmit / Ghulkin / Passu", "Shisper, Mochowar, Passu, Ghulkin"),
            ("Nagar", "Hispar, Hopar, Minapin", "Hopper, Barpu, Minapin"),
            ("Ghizer", "Ishkoman, Yasin, Gupis / Phandar", "Darkot, Karambar, Badswat"),
            ("Gilgit", "Bagrote, Danyor / Naltar", "Hinarchi, Naltar"),
            ("Skardu", "Hussainabad, Stak / Rongdo", "Biafo-Hispar corridor, local hanging glaciers"),
            ("Shigar", "Braldu (Askole), Arandu", "Baltoro, Biafo, Chogo Lungma"),
            ("Ghanche", "Hushe, Thagas / Saltoro", "Gondogoro, Masherbrum, Kondus"),
            ("Astore", "Rupal / Tarishing", "Rupal (Nanga Parbat)"),
            ("Diamer & Kharmang", "High-risk tributary catchments", "Regional snowmelt/flash-flood monitoring"),
        ], columns=["District", "Monitored GLOF-II valleys", "Key glacial & lake systems"])
        st.dataframe(COV, use_container_width=True, hide_index=True)
        c = st.columns(3)
        c[0].metric("GB AWS target", "28")
        c[1].metric("Nationwide AWS target", "50")
        c[2].metric("CBDRM Centres", "23")
        st.caption("Valley lists here differ from the other GLOF-II valley lists in this tab (for example Ishkoman, Gupis, "
                   "Gulmit and Thagas appear only here); they are reproduced as supplied.")
