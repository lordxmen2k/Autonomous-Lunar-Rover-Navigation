import pathlib

DOI: 10.5281/zenodo.24750531

# Source ledger

Every source the book relies on, with the specific claim it supports. The
four findings reports in this directory carry the full sweep, including the
items that could not be verified.

## Primary algorithm and mission sources

| Source | Supports |
|---|---|
| Stentz & Ferguson, *Improved Path Planning Onboard the Mars Exploration Rovers*, NASA JPL, 2004 | Field D* as the MER global planner; the GESTALT arc-voting deadlock and its resolution |
| Biesiadecki et al., *Robust, Flexible Motion Control for the Mars Explorer Rovers*, NASA JPL | MER mobility flight software layering; GESTALT and AutoNav |
| Carsten et al., IEEE Aerospace Conference, 2007, doi:10.1109/AERO.2007.352683 | Field D* integration into MER flight software |
| Stentz & Ferguson, JFR 2006, doi:10.1002/rob.20109 | The Field D* algorithm itself |
| NASA, *NASA Ends VIPER Project, Continues Moon Exploration*, Release 24-094, 17 July 2024 | VIPER cancellation, and the date |
| NASA, *NASA Selects Blue Origin to Deliver VIPER Rover*, 19 September 2025 | VIPER revival and its late-2027 delivery |
| NASA Science, Opportunity mission page | Eagle Crater landing, the 22 March 2004 climb-out, 45.16 km total odometry |
| NASA Science, Perseverance rover components | 1,025 kg mass, 52.5 cm wheels, MMRTG, AutoNav |
| Zhang et al., *Nature Communications*, 2024 | Yutu-2 as a six-wheel rocker-bogie; the 135 kg parameter table |
| Zhang et al., *Science Advances* 6(39):eaaz1334, 2020 | The Chang'e 4 lander RTG and RHUs, and the Yutu-2 RTG |

## Terramechanics and energy

| Source | Supports |
|---|---|
| Bekker, *Introduction to Terrain-Vehicle Systems*, 1969 | The rolling-resistance relation and its limits |
| Wong, *Terramechanics and Off-Road Vehicle Engineering*, 2010 | The modern terramechanics reference |
| Gromov et al., *Trafficability of Lunar Micro Rovers (Part 3)*, LGI TR96-01, 1996 | The Apollo Bekker parameters (c = 1400 Pa, k = 820 Pa/mm, n = 1); the 19 percent rolling resistance and its equivalent 11 degree slope; the soft-patch case |
| NASA Glenn Research Center, *Drawbar Pull (DP) Procedures for Testing Exploration Vehicles*, 2016 | The free-body equation used in Chapter 15 and the test protocol in Chapter 23 |
| Carrier et al., *The Lunar Regolith*, 1991 | Bootprint subgrade moduli and the soft-patch percentile |
| Apollo Lunar Roving Vehicle energy analysis (MSFC-LRV) | The 0.08 Wh/kg/km reference and the 35 to 56 Wh/km achieved |

## Vision, perception and datasets

| Source | Supports |
|---|---|
| Mittlefehldt et al., Curiosity mobility and visual-odometry statistics, 2025 | Slip statistics (6.24 percent average, 16.69 percent per-sol maximum, 98.70 percent worst); the 64 Hz resolver rate |
| Loew et al., IEEE TGRS, doi:10.1109/TGRS.2018.2885280 | Orbital boulder detection performance |
| Aussel et al., 2025, doi:10.1029/2025JE008981 | The quasi-global boulder inventory |
| Castro et al., iSpaRo 2024, doi:10.1109/iSpaRo60631.2024.10687946 | Rover-scale rock, pebble and crater detection accuracy |
| Fraccaro et al., arXiv:2609.13283 | The NASA-IBM Lunar Foundation Model results |
| OmniLRS, arXiv:2309.08997 | Synthetic-only training within 5 percent of real-trained; 14 percent gain from synthetic pretraining |
| Thomas, Montalvo & Walton, LPSC 2025 #2453 | Shadow-based monocular height estimation |
| Stoken et al., LPSC 2023 #2663 | Detecting the shadow rather than the rock |
| Downes, Steiner & How, AIAA SciTech 2020, doi:10.2514/6.2020-1838 | LunaNet crater detection |
| Inal, Navard & Yilmaz, LLaVA-LE, arXiv:2603.24696 | The LUCID lunar captioning dataset |

## Hardware, simulants and simulators

| Source | Supports |
|---|---|
| Kolvenbach et al., IAC 2017, IAC-17-17.D3.3.5, doi:10.3929/ethz-b-000183684 | The cost-of-transport comparison; SpaceBok; the legged requirement set |
| Gianoglou et al., Field Robotics 2022, doi:10.55417/fr.2022030 | SpaceBok traction gain on granular slopes |
| NASA Ames, RSIM for Gazebo | Synthetic lunar terrain with realistic illumination |
| NASA lunar dust challenge; NASA/TM-20240003496 | Dust deposition, adhesion and photovoltaic output loss |
| NASA-STD-1008 (2021) | Dust hazard classification |
| CARLA 1.0 release notes, 17 November 2026 | The 64 Agentic CARLA procedures; the sensor and map inventory |
| Isaac Lab release notes and the Isaac Lab paper, arXiv:2511.04831 | The perceptive environment list; rendering-dominated throughput |

## Data

| Source | Supports |
|---|---|
| LROC crater catalogue, published with the DeepMoon project (silburt/DeepMoon) | The 19,335-crater catalogue behind Figures 1 to 4 |

## Not verified

Items that could not be confirmed from this environment are listed in the
four findings reports. The most consequential are the J/m3 specific-energy
convention (the book uses power-normalised and drawbar-efficiency metrics
instead), the MoonCrab measured Wh/m ratio, and the heater power per watt
of electronics.
