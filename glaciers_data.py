"""CSV datasets for the Glaciers tab (embedded so no extra data folder is needed)."""

MAJOR_CSV = """name,mountain_range,sub_basin,location,length_km,latitude,longitude,utm_epsg,utm_easting_m,utm_northing_m,notes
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

GCF_CSV = """gcf_project_id,project_name,valley_or_target,district,province_region,latitude,longitude,utm_epsg,utm_easting_m,utm_northing_m,intervention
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

SUB_CSV = """sub_basin,parent_basin,mountain_range,mapped_glaciers,area_km2,geodetic_mb_m_we_yr,mb_uncertainty,regional_trend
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

