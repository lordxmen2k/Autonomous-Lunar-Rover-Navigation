# Findings Report — Lunar Rover Platform Specs & Wheeled-vs-Legged

Full report with 88 source URLs saved to `/workspace/research/rover-platform-findings.md`. Tags: **[P]** primary fetched · **[S]** secondary · **[U]** unverified.

## 0. Eight corrections to the brief — read first

1. **Yutu-2 is WHEELED, not legged.** Six wheels on a rocker-bogie "similar to NASA's Mars rovers (Spirit, Opportunity, Curiosity, Perseverance)" ([PMC11258293](https://pmc.ncbi.nlm.nih.gov/articles/PMC11258293/)). **No legged/arachnid rover has ever operated on the Moon.**
2. **"MIT" attribution for Yutu-2 is unsupported.** Primary camera papers credit the CAS State Key Lab of Remote Sensing ([d-nb.info/1258960273/34](https://d-nb.info/1258960273/34)).
3. **VIPER was cancelled 2024-07-17**, re-awarded to **Blue Origin** 2025-09-19 → delivery **late 2027** ([NASA release](https://www.nasa.gov/news-release/nasa-selects-blue-origin-to-deliver-viper-rover-to-moons-south-pole/)).
4. **No rover named "Zayed"** — "Zayed Ambition 2" is an MBRSC *programme*; all rovers are "Rashid". Rashid 1 was ~10 kg, four-wheeled ([MBRSC](https://www.mbrsc.ae/missions-and-projects/)).
5. **PRIME-1 is a payload** (TRIDENT drill + MSolo), not a rover. The legged item on IM-2 is IM's **"Grace" (µNova) hopper** — and **it was never deployed** (Athena tipped over).
6. **Lunar Trailblazer never operated** — launched 2025-02-26, lost signal 2025-02-27 12:30 UT ([NSSDCA 2025-038C](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=2025-038C)).
7. **Griffin M1** lost VIPER as payload; now a commercial manifest, launch Jan 2027 (Voyager) / late 2026 (NASA) **[S]**.
8. ExoMars RF: launch **2028**, land **2030**, 310 kg, 6 wheels on independently pivoted bogies, **wheel-walking**, ~100 m/sol autonomous.

## 1. Mission specs (condensed)

| Mission | Mass | Power | Wheels/suspension | Speed | Autonomy | Cameras |
|---|---|---|---|---|---|---|
| **Perseverance** | 2,260 lb / **1,025 kg**; 3.0×2.7×2.2 m | **MMRTG ~110 W**, 14-yr | 6, rocker-bogie, 4-wheel steer, 52.5 cm wheels | **152 m/h**, <200 W drive | **AutoNav/ENav/VO**, 2nd computer + FPGA | 6 HazCams, 2 NavCams, SuperCam+2 mics, Mastcam-Z, CacheCam, MEDA/MOXIE/PIXL/SHERLOC, EDL suite, Lander Vision Cam |
| **Curiosity** | **899 kg**; 3.0×2.8×2.1 m | MMRTG | 6, rocker-bogie | ~152 m/h **[U]** | AutoNav-class, 2 RCE | **17 cameras**, 10 instruments |
| **Rosalind Franklin** | **310 kg** | Solar + NASA **RHU** | 6 on independently pivoted bogies, **wheel-walking** | **[U]** | Autonomous, **~100 m/sol** | PanCam, NavCam stereo, MOMA, WISDOM, CLUPI… |
| **Pragyan** | **27 kg**; 0.9×0.75×0.85 m | **50 W solar**, 1 lunar day | 6 | **1 cm/s**, 500 m | none (never flew) | Imaging IR spectrometer |
| **Yutu-2** | **135 kg** (table) / 140 kg (mission) | Solar + battery, heaters | 6, rocker-bogie, r=0.15 m | **200 m/h**, **20° slope**, **200 mm** obstacle | Teleop via **Queqiao** relay; onboard local DEM 0.02 m → cost-map path planning | Pancam/Navcam (FOV 46.6°, 1024², 270 mm base)/Hazcam, VNIS, LPR |
| **VIPER** | **~450 kg** | Solar, small margins | **4 wheels, 3 actuators/corner** (TRL 7) | **20 cm/s → ~1 cm/s SMG** | RFSW on **cFS** (RAD750 + SP0-S), VO + terrain-rel nav, **teleoperated** | NavCam stereo pair; MSolo/TRIDENT/NIRVSS |
| **IM-1 Odysseus** | **1,908 kg**, 4.0×1.57 m, 6 legs | Solar | lander | — | LN-1 nav demo | LRA, NDL, LN-1, SCALPSS, ROLSES — landed 2024-02-22, **tipped 30°** |
| **Blue Ghost M1** | 469 kg dry **[S]** | Solar | lander | — | — | 10 NASA payloads; landed 2025-03-02; ops = 1 lunar day + hours into night |
| **IM-2 Athena** | 100–130 kg payload | Solar | lander | — | — | PRIME-1, LRA, MAPP rover, Grace hopper, Nokia 4G — **tipped into ~20 m crater; hopper/MAPP never deployed** |
| **Apollo LRV** | 218 kg empty / **790 kg** gross | 2× **Ag-Zn, 36 V** | 4, woven wire + Ti chevron treads | 13 km/h max, 6–7 cruise | crew-driven | 16 mm + TV camera |

## 2. Wheeled vs legged — the actual penalty factor

**Headline:** against a **Mars-class rocker-bogie** (Opportunity COT = 1.3), legged costs **≈2.5–5.4× more energy per unit distance** (SpaceClimber 3.3–6.98, SCORPION 3.5–5.68). But it is **not intrinsic to legs**: ANYmal 1.2–1.3 equals Opportunity, and MIT Cheetah's dynamic run (0.517) **beats** it 2.5× — dynamic gaits exploit low gravity. Against *small* wheeled rovers legged wins: Sojourner 14.5, SOLERO 22.5. ETH's own lunar legged requirement set: **COT ≤ 1.3, 40° slopes, ≥0.4 m obstacles** ([ETH IAC 2017](https://www.research-collection.ethz.ch/server/api/core/bitstreams/a83f1052-8212-410d-a1f9-2849c951790c/content)). CMU TR-14-16: *"legged robots has a much lower energy efficiency… the Cost of Transport is much higher due to the complicated drivetrain."*

**Real wheeled baseline on the Moon:** Apollo LRV **35–56 W·hr/km** (0.05–0.08 W·hr/km/kg); Apollo 15 actually used **~52 A·h vs 102 planned** over ~80 km including an 8° climb ([LPI review](https://www.lpi.usra.edu/science/kring/lunar_exploration/briefings/lunar_mobility_review.pdf), [MSFC-LRV](https://apollojournals.org/alsj//MSFC-LRV.pdf)). Wheeled-specific: contact pressure must stay **<7–10 kPa**; roughness+compaction costs the energy of a **1½° climb**; Bekker (1969) trafficability equations *fail* for small rovers.

**Legged on regolith (simulated, modern):** MCOT 0.485 rigid vs 0.475 granular at 0.2 m/s → **36.0 vs 42.6 J/m**, i.e. **regolith adds ~18 % energy per metre** ([arXiv 2606.10273](https://arxiv.org/html/2606.10273)). ETHZ legged team handles **>25° granular slopes** ([ar5iv 2307.10079](https://ar5iv.labs.arxiv.org/html/2307.10079)).

**Terrain:** LRV 19–23° (25° loaded), 25 cm steps, 22.4-in crevasses, 12-in obstacles, 28-in craters. Perseverance 45° design tilt / **30° driving rule**, 40 cm rocks. Opportunity **32°** (steepest rover slope on Mars). Yutu-2 20°/200 mm. EthZ legged requirement **40°/0.4 m**. Spirit's 3 m Eagle Crater egress failure vs Opportunity's 10-day scale-out is the strongest real argument for legs — and for not over-engineering.

**Complexity:** ETH: harmonic drives lose **76 % of motor current**; legged needs foot force sensing, FPGA real-time control; power cost higher "due to the complicated drivetrain." Simulated lunar quadruped peak joint torque **37.4 N·m**, 7.96–8.51 W. Real legged lunar heritage is **zero** — Ambler, Scorpion, LASSIE are all Earth-side.

## 3–6. Power, thermal, radiation, comms

- **Solar:** **~1,361 W/m²** (Earth-orbit total; Moon has no appreciable atmosphere so arrays are sized with it) — Mars 588.6. ~50 % of the 27.3-day cycle is dark, so a rover has a ~14-Earth-day night problem.
- **Night survival ladder:** one lunar day only (Vikram/Pragyan) → **RHU** (Lunokhod used **two 15 Wth** radioisotope heaters) → RHU+insulation+PCM (Chang'e-3/4; Chang'e-5 with no RHU did not survive night 2) → **nuclear electricity** (MMRTG: waste heat *is* the night-survival resource; advanced dynamic-conversion RPS ≈ **4× the electric power** of a conventional RTG from the same fuel; Pu-238 half-life 88 yr).
- **Dust:** Surveyor III collected **~1 mg/cm²** (up to **8.7 µm**); models give **>2 mg/cm² after 10 missions**; **PV output halves at <3 mg/cm²**; Sojourner lost 0.28 %/day; Spirit's array fell to **89 vs ~700 W·h/day** after the 2008 storm; Opportunity/Spirit up to **30 %** loss.
- **Thermal:** Diviner equatorial **400 K day → <100 K night** (117 °C → −173 °C); **PSRs ≤ 40 K**; Apollo design point **±250 °F** in vacuum with "no air cooling." An Earth prototype does **not** face vacuum (no convection — radiation only), 14-day night, dust, 1/6 g, or MMOD — so Earth wheel/leg efficiency data under-states the problem.
- **Radiation:** Moon **0 g/cm²**; exposure ≈**0.5 mSv/day**; GCR limit **0.9 mSv/day** on surfaces vs 1.3 free space; ISS 0.65 → lunar **0.9 mSv/day**; 30-day sortie **40–60 mSv**; NASA-STD-3001 career limit 600 mSv. Shielding 5–20 g/cm² Al+PE **is** effective. A prototype needs none of it, but flight hardware does (rad-hard RCE, RAD750/SP0-S) — it's a mass penalty.
- **Comms:** **OWLT 1.28 s** to the Moon (LEO 0.24 s; ~384,400 km); round trip ≈2.56 s; TCP needs 1.5 RTT and times out at 2 min → DTN. **Measured cost of ground-in-the-loop:** VIPER's 20 cm/s becomes **~1 cm/s SMG — a 20× penalty.** NASA's own words: *"VIPER is close enough to Earth for near-real-time operation with humans in the loop."* The Moon is the easy case; Mars is 4–24 min each way.

## 7. Flagged gaps (16 in total)

**Heater power per watt of electronics** and **electronics survival temperature** — no primary number retrieved (only GSFC-STD-7000B environmental-verification test levels). **MoonCrab's measured Wh/m ratio on regolith simulant** — ScienceDirect returned HTTP 403; abstract/DOI confirmed, numbers not extractable, so no ratio is quoted. Also unverified: VIPER's max slope and array area, ExoMars RF speed/array area, Pragyan slope/step limits, Blue Ghost mass/power, Rashid mass, MMRTG thermal output. **Yutu-2 mass conflict:** 135 kg (peer-reviewed table) vs 140 kg (mission figure).