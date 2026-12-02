Sweep complete — 88 primary sources verified, full report written to `/workspace/lunar-terrain-sim-findings.md`.

**Ten things in the brief turned out to be wrong or unverifiable. The material ones:**

1. **GIBS has zero lunar layers.** I parsed both `epsg4326` and `epsg3857` WMTSCapabilities.xml — 1337 layers each, no identifier matching moon/lunar/lro/lola. GIBS and Worldview are Earth-only. Use PGDA, USGS planetarymaps, SVS, or the LROC PDS.
2. **"LLDEM-2" doesn't exist.** Real USGS names are "Moon LRO LOLA DEM 118m" and the LOLA–Kaguya 512 ppd merge. The nearest thing to a "v2" is **PGDA product 90** (60/75/80°S, 10–240 m/px) and **product 92** (Shape-from-Shading, ~30 m/px).
3. **GPR-1 and CHIPS-1 appear in no NASA simulant document** — zero hits across the M2M Data Book, Simulant User's Guide Rev A, TM-2010-216446, the 2021 LPI assessment, the 2025 Simulant Advisory Committee keynote, and the open regolith-properties DB. GPR-1 is almost certainly a transposition of **GRC-1** (the actual rover-wheel-testing standard). "CHIPS-1" has no referent; the Colorado School of Mines products are CSM-LHT-1/CSM-LMT-1.
4. **No NASA/JPL "Moon Mars" Gazebo world exists as a download**, and **no TU Delft "VirtualRover" could be found** — the real ESA artifact is 3DROV/SIMSAT.
5. **"Gazebo harmonic contact model" is not a component name** (Harmonic is the Gazebo *release* name). The genuine work is Cottiga et al.'s Augmented Contact Model plugin and the Chen–Genta spring-damper in the Archimede-rover study.
6. **CoppeliaSim Edu is legally unusable by a research institute** — its own license excludes research institutions and non-profits.
7. **MoonPlanBench has no ground-truth rover routes** — it's start/goal pairs on occupancy grids. Real traverses live in the Apollo Analyst's Notebook map.

**Best available stack, verified working:** Space ROS `demos/lunar_terrain` + `lunar_pole_exploration_rover` (Apache-2.0, ROS 2 Jazzy + Gazebo Harmonic, LOLA-DEM Shackleton and Mons Mouton worlds, ephemeris sun, power plugins, `osrf/lunar_pole_exploration_rover_demo` docker at 7.8 GB); **OmniLRS** (BSD-3, Isaac Sim) which carries the best real-time slip/sinkage model I found (arXiv 2601.04547, validated to 20° slopes); **MARE** (MIT, UE5+ROS2); **Webots** (Apache-2.0, official Xvfb-headless docker).

**Terrain data, all no-registration today:** PGDA products 78/81/90/92 (5 m/px polar DEMs with slope and LOLA-count rasters), SLDEM2015 via Imbrium, USGS Astropedia (note the lowercase-underscore slug pattern — hyphenated slugs 404), LROC PDS via `pds.lroc.asu.edu` (the old `wheretohave.nasa.gov/lroc` is dead). **For rover nav, use PGDA 81/78 — not the global SLDEM2015.**

**Simulants:** JSC-1A is **exhausted** (14 t ORBITEC batch, no longer sold). **GRC-1** is the current standard for wheel testing (NASA Glenn SLOPE Lab 12×3×0.3 m tank, VIPER mobility, the Ames slip-plugin calibration material). Real prices: Exolith LHS-1/LMS-1 **$45/kg**, LHS-1-25A $150/kg, CSM-LHT-1 **as low as $3/kg** at volume. `simulantdb.com` is a dead parked domain.

**Wheel–soil modelling:** the NASA Ames wheel-slip plugin (NTRS 20190027571) is the citable NASA reference — but it explicitly excludes sinkage and rover embedding, and its own authors report discrepancies against GRC-1 MGRU data. For physically correct deformation, Chrono::CRM or PFC3D, not Gazebo.

Two environment caveats: `pds-geosciences.wustl.edu` and `pds-imaging.jpl.nasa.gov` return 403 from this sandbox (they work in a browser), and SVS `/vis/` file GETs returned 503 — so the CGI Moon Kit's `ldem_64/16/4.tif` displacement maps are listed on the page but I could not byte-verify them.