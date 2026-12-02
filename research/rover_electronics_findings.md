# Findings: electronics for a 2–6 kg autonomous-vision rover

Read-only sweep, 64 primary sources (manufacturer pages, datasheets, distributor listings, dated news). Full report with the complete source ledger: **/workspace/rover-electronics-findings.md**

## ⚠️ Five things that invalidate parts of the brief

| # | Finding | Evidence |
|---|---|---|
| 1 | **Jetson repriced July 2026, silently.** Orin Nano Super Dev Kit **$249 → $399** (Arrow single-unit $479). Orin NX 16GB $599 → $999. NVIDIA's own pages still say "$249" — stale copy. | [Notebookcheck price table 22 Jul 2026](https://www.notebookcheck.net/Nvidia-quietly-increases-Jetson-prices-by-up-to-101.1348323.0.html), [Arrow 945-13766-0000-000](https://www.arrow.com/en/products/945-13766-0000-000/nvidia.html) (now quotes $399, Active), [NVIDIA Marketplace](https://marketplace.nvidia.com/en-us/enterprise/robotics-edge/jetson-orin-nano-super-developer-kit/) |
| 2 | **Pi 5 8GB is $175, 16GB is $385** (1GB $45, 2GB $77.50, 4GB $110). The "$80 Pi 5" is dead. | [RPi 5 Product Brief, Nov 2026](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008348-DS-10-raspberry-pi-5-product-brief.pdf); [16GB rise notice](https://www.raspberrypi.com/news/price-rises-for-some-16gb-raspberry-pi-products/) (2 Nov 2026, +$80, 16GB DRAM) |
| 3 | **Jetson Orin Nano 2 exists but is H1 2027** — 78 TOPS, 8GB, 2× Orin Nano Super inference, 40% less power @15W. Design around it later, not now. | [NVIDIA press release 25 Aug 2026](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Jetson-Orin-Nano-2-Robotics-Computer-to-Redefine-Entry-Level-Edge-AI/) |
| 4 | **RPi Camera Module 3 is rolling shutter** (IMX708). The Pi global-shutter part is the separate **IMX296 Global Shutter Camera**. Never build stereo from two CM3s. | [CM3](https://www.raspberrypi.com/products/camera-module-3/), [Global Shutter Camera](https://www.raspberrypi.com/products/raspberry-pi-global-shutter-camera/) |
| 5 | **ROS 2 choice is tier-driven, not date-driven.** Lyrical Luth (current LTS) is **Tier 3 on Ubuntu 24.04 = source build**. Jazzy Jalisco is **Tier 1 arm64 with debs+archives**. Use **Jazzy** on Pi 5 and JetPack 7.2. | [Lyrical platforms](https://docs.ros.org/en/lyrical/Releases/lyrical/supported-platforms.html), [Jazzy](https://docs.ros.org/en/rolling/Releases/Release-Jazzy-Jalisco.html) |

Also: **"BME280" and "TS100" do not exist as charge controllers** (BME280 = Bosch humidity sensor; TS100 = a 100 W folding panel), and **"Simplified Robotics"** is not a hardware vendor (likely ODrive Robotics or SimpleFOC, a library).

## 1. Compute

| Part | TOPS | RAM | Power | Price | Verdict |
|---|---|---|---|---|---|
| **Jetson Orin Nano Super Dev Kit** (945-13766-0000-000) | 67 INT8 | 8GB LPDDR5 | 7–25 W | **$399** ($479 @1 Arrow) | ✅ **recommended mid tier** — CUDA+TensorRT+CSI+USB3, and the same carrier takes NX modules |
| Jetson Orin NX 16GB module | 157 sparse | 16 GB | 10–40 W | $999 (1KU+) | Overkill; retail price unconfirmed |
| **Jetson Orin Nano 2** | 78 | 8 GB | 15 W mode | — | H1 2027 |
| **RPi 5/8GB** (Mouser SC1432, 5,427 in stock) | 0 | 8 GB | 4.8 W idle / 11.6 W peak | **$175** | Budget path; SLAM on CPU, ~15–20 fps |
| RPi AI HAT+ 13 / 26 TOPS (Hailo-8L / Hailo-8) | 13 / 26 INT8 | uses Pi RAM | 2–4 W | **$70 / $110** | Inference only — does not do VIO |
| RPi AI HAT+ 2 (Hailo-10H) | 40 INT4 | 8 GB on-board | 4–5 W | **$200** | Gen-AI oriented |
| Radxa X4 / ROCK 4D / ROCK 5T | — | — | 6–12 W | $60 launch **sold out** / $79.90 / $179.90 | ROCK 4D is the live x86 option |

## 2. Cameras

**Global vs rolling:** a rolling sensor reads row-by-row over 10–30 ms, so a moving rover shears the frame by v×t_readout. Left/right stereo frames shear differently → depth bias and false matches; VIO sees non-rigid deformation → *biased* drift. At 0.1 m/s it's 2 mm (tolerable); at 1 m/s it's 20 mm (depth breaks). **Global shutter is mandatory above ~0.3 m/s or for metric depth.**

| Part | Shutter | Res / fps | Power | Price | Note |
|---|---|---|---|---|---|
| **OAK-D Pro** | RGB rolling IMX378 + **global OV9282** | 12MP ≤60 / 1MP ≤120 | 2.5–3 W base, **up to 15 W** w/ IR | **$429** | Best value: on-board depth pipeline, USB3 |
| OAK-D S2 (A00498/A00566) | same | stereo ≤**255 fps** | as above | **$329** | ships 18 Dec 2026 |
| OAK-D Lite (A00483) | IMX214 rolling + OV7215 global | 13MP / 0.3MP ≤200 | ~3 W | **$269** | no IMU |
| **FLIR Blackfly S BFS-U3-16S2C-CS** | **global** IMX273 | 1440×1080 @226 | 3 W | **$371** (DigiKey, 4-wk lead) | external trigger for hardware stereo sync; add lenses |
| Waveshare OV9281-160 / DFRobot OV9281 | **global** | 1MP 1280×800 | ~1.2 W | **$29.99 / $25.90** | cheap CSI stereo for a Pi |
| Arducam 1.3MP OG01A1B / 2.2MP Mira220 RGB | global | 1.3 / 2.2 MP | — | **$229.99 / $299.99** | pricey vs OAK; use for trigger pins |
| RPi Global Shutter Camera (SC0715) | **global** IMX296 | 1.58MP 1456×1088 @60 | ~1.5 W | **unconfirmed** | Pimoroni showed notify-me |
| RPi Camera Module 3 | **rolling** | 11.9MP, 1080p50/720p120 | ~1.5 W | $15 / $25 | situational-awareness camera only |

## 3. IMU + time sync

BNO055 $29.95 (in stock) / BNO085 $29.50 — same silicon, Hillcrest firmware; Adafruit warns BNO08x **violates I²C in some circumstances** (ESP32, i.MX RT1011, I²C multiplexers) → use SPI. ICM-42688-P: gyro noise 2.8 mdps/√Hz, ~$5.4 bare but **16-week DigiKey lead**; TDK eval board $34.07; SparkFun BMI270 $17.58.

**What you actually need:** IMU↔encoder = one shared loop, one monotonic clock, 100–200 Hz — no PTP needed. Camera↔IMU ≈ 1 ms (1 ms @1 rad/s = 0.06° heading) → use driver *capture* timestamps. Stereo = sub-ms → device-internal (OAK) or hardware trigger (Blackfly S). Jetson Orin supports PTP via linuxptp on Tegra MACs ([NVIDIA Orin Time Sync](https://developer.nvidia.com/docs/drive/drive-os/6.0.8.1/public/drive-os-linux-sdk/common/topics/network_stub/time_sync_details.html)); the **Pi 5's PHC cannot take an external PPS** — it must be captured on GPIO via `pps-gpio` (~5–30 µs latency under PREEMPT_RT).

## 4. Motion

Torque computed (Crr = 0.3 on regolith — **my assumption**, r = 80 mm, v = 0.1 m/s):

| Mass | Wheels | Earth flat | Earth 15° | Moon flat | 3× margin @15° |
|---|---|---|---|---|---|
| 2 kg | 4 / 6 | 0.059 / 0.039 N·m | 0.108 / 0.072 | 0.010 / 0.006 | 0.32 / 0.22 |
| 4 kg | 4 / 6 | 0.118 / 0.078 | 0.215 / 0.143 | 0.019 / 0.013 | 0.65 / 0.43 |
| 6 kg | 4 / 6 | 0.177 / 0.118 | 0.323 / 0.215 | 0.029 / 0.019 | 0.97 / 0.65 |

**Torque is not the binding constraint** — a 6 kg rover needs only ~0.32 N·m/wheel on a 15° Earth slope; on the Moon it's 6× lower. The Moon problems are traction, sinkage and dust. (Bench-floor Crr ≈ 0.02–0.05, so **bench testing understates regolith demand ~10×**.)

| Part | Spec | Price | Note |
|---|---|---|---|
| **Pololu #4693** 50:1 24V, 64 CPR encoder | 200 RPM, stall 23 kg·cm (2.26 N·m), 3 A, 12 W max, 3200 CPR out | **$60.95** | ✅ Active & Preferred |
| Pololu #2828 150:1 12V | stall 49 kg·cm, 67 RPM, 9600 CPR | $60.95 | Active |
| Pololu #2822 (19:1) | 530 RPM, 8.5 kg·cm | ~$55–60 | ⚠ **Obsolete** — low-ratio 12V line being retired |
| JGA25-370 + encoder | 170 RPM, 12 V | **$3.71–$7.85** (AliExpress) | cheap, no datasheet |
| ODrive Pro (ODv44) / S1 | 12–56 V, 70 A cont; 12–48 V, 20–40 A | **$229 / $149** | single-axis → one per wheel; **v3.6 is NRND** |
| SpeedyBee BLS 60A 4-in-1 ESC | BLHeli_S, DShot, current sense | $46.99 | ⚠ 54% US import duty |

**Wheel trap:** Pololu 80×10 mm wheels are $8.75/pair but have a **3 mm bore**; the 37D and JGA25-370 shafts are **6 mm**. Either use Pololu micro-motors (3 mm) or buy 6 mm-bore PU wheels (McMaster line confirmed, specific price **not confirmed**).

## 5. Power

Samsung 30Q $4.99 (2950 mAh, 15 A cont) · Molicel P28A $7.99 · A123 ANR26650M1B LiFePO₄ 26650 EUR8.49 (3.2 V, 2600 mAh, **70 A**, **UNPROTECTED** — needs BMS) · ER14505 Li-SOCl₂ $2.95 but **~50 mA continuous limit → cannot drive motors**, sensing only.

**Every verified solar charger is 1S-only** (bq24074 $14.95 near-MPPT; bq25185 with 5 V boost; CN3791 true MPPT; MP2636). A 2S–4S rover pack needs a real multi-cell BMS + balance charger — that's where the hidden cost lives. Panels: Adafruit 6 V 2 W $20.95 / 5 V 10 W $64.95; market 10–20 W 12 V kits $46–60.

Duty cycle (8 h day, 20 W panel, 4 peak-sun-hours × 0.7 = **56 Wh/day**, 80% DoD):

| Avg load | Day energy | Deficit | Battery needed | 18650 Li-ion | A123 LFP |
|---|---|---|---|---|---|
| 20 W | 160 Wh | 104 Wh | 130 Wh | 12 cells (133 Wh, $60) | 16 cells ($136) |
| **25 W** | 200 Wh | 144 Wh | 180 Wh | 17 cells (189 Wh, $85) | 22 cells ($187) |
| 30 W | 240 Wh | 184 Wh | 230 Wh | 21 cells ($105) | 28 cells ($238) |

Load build-up: Orin Nano Super 15–20 W + OAK-D Pro 2.5–3 W + IMU <0.05 W + drives 1–5 W + conversion 1 W = **20–30 W typical, 35–40 W peak**. **A 20 W panel does not support a 25–30 W rover for 8 h on Earth** — bigger panel, shorter day, or much larger pack. At a permanently-lit lunar pole the night problem disappears (estimate, not cited).

## 6. Chassis + BOM

Misumi HFS5-2020 profile **€4.70/m**; 6061-T6 0.04" sheet $10.52 (1×2 ft), 1/4" tread plate $106.43 (1×1 ft — buy 4×8 locally); titanium 6Al-4V 0.040" $26–209 vs ~$10.5 for 6061 (**2–20× material cost**); filament EU 2026: PLA €16/kg, PETG €18/kg, nylon/PC higher (**PETG** for structure, **nylon** for hubs/gears, PLA only for mock-ups). CNC: 6061 auto-quoted by Xometry; chassis plate + 4 motor mounts ≈ $30–120 (estimate). Duties: Mouser 8–38% on RPi/Adafruit lines.

| LOW ≈ $640–940 | MID ≈ $1,450–2,100 ✅ | HIGH ≈ $2,500–4,200 |
|---|---|---|
| Pi 5 8GB $175 | **Orin Nano Super $399** | Orin NX 16GB $999 (+$399 carrier) |
| AI HAT+ 13T $70 | **OAK-D Pro $429** | 2× FLIR Blackfly S $742 + lenses |
| 2× OV9281-160 $60 | BNO085 $29.50 | 2× EV_ICM-42688-P $68 |
| BNO055 $29.95 | 4× Pololu #4693 $244 | 4× ODrive Pro + motors $1,272 |
| 4× JGA25-370 $31 | 4× MD10C $60–596 | 8× A123 LFP + 4S BMS $85 |
| 4 wheels $32–160 | 6× 30Q + 2S3P $30 | 2× 20 W panels + 4S MPPT $130 |
| 6× 30Q $30 | CN3791 ×2 + panels $120 | machined 6061 + mounts $250 |
| bq24074 + BMS $27 | 20×20 profile + brackets $55 | regs/connectors/RC $200 |
| 10 W panel $50 | regs/connectors/RC $90 | |
| PETG chassis + fasteners $50 | | |
| misc $80 | | |
| **≈ $640–940** | **≈ $1,450–2,100** | **≈ $2,500–4,200** (≈ $4,300+ with AGX Orin at $3,499) |

## 7. Frameworks

ROS 2: **Jazzy Jalisco** (EOL May 2029) is the right target on Pi 5 and JetPack 7.2 (Ubuntu 24.04, CUDA 13); **Humble** (EOL May 2027) if you stay on JetPack 6.x/22.04; Lyrical only on Ubuntu 26.04. Nav2's own [requirements doc](https://api.nav2.org/nav2-rolling/html/md_doc_requirements_requirements.html) publishes **no minimum CPU/RAM** — practical figure is 4 cores / 4 GB min, 8 GB comfortable, USB3 for the camera. Use Cyclone DDS on a Pi if Wi-Fi discovery misbehaves; put storage on NVMe/SSD (Pi PCIe is 2.0 x1).

**Recommendation:** for a first prototype skip ROS — one Python process (capture→timestamp→VO→IMU/encoder EKF→waypoint) cuts the BOM roughly in half. Then add ROS 2 Jazzy one node at a time (`robot_state_publisher` + `robot_localization` + `nav2` + `slam_toolbox`), keeping camera/SLAM in plain Python.

## Flags

**Unconfirmed:** RPi Global Shutter Camera price (notify-me at Pimoroni) · Orin NX 16GB retail price · Cytron MD10C USD price · 6 mm-bore 80 mm PU wheel price · Pololu micro-motor-with-encoder price · OAK in-device stereo sync tolerance · OAK-D Lite power (quoted from the RVC2 platform doc) · AliExpress prices are listing snapshots only.

**Assumptions:** Crr = 0.3 on regolith (replace with a pull-test; everything in §4 scales linearly) · 4 peak-sun-hours/day · JetPack 7.2 note that the Orin Nano dev kit has no SD image this release · landed cost > list due to duties.

Findings saved to agent memory (topic `rover-electronics-sourcing`) plus a durable lesson: cross-check vendor marketing pages against live distributor listings and dated news, because 2026 silent repricings leave both stale.