#!/usr/bin/env python3
"""Computed book figures, drawn from the real lunar crater catalogue.

Every number plotted here comes from data/LROCCraters.csv, the LROC crater
catalogue published with the DeepMoon project (silburt/DeepMoon), which
records the diameter and selenographic position of 19,335 craters between
5 and 20 km across the Moon.

Run from the repository root:  python3 build/make_figures.py
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

INK = "#14110E"
PANEL = "#211C17"
EDGE = "#3A322A"
ACCENT = "#7FC8D8"
ACCENT_DIM = "#4A707C"
TXT = "#EDE7DE"
TXT_DIM = "#A29786"
AMBER = "#E0A458"

plt.rcParams.update({
    "figure.facecolor": INK,
    "savefig.facecolor": INK,
    "axes.facecolor": INK,
    "axes.edgecolor": EDGE,
    "axes.labelcolor": TXT_DIM,
    "text.color": TXT,
    "xtick.color": TXT_DIM,
    "ytick.color": TXT_DIM,
    "grid.color": EDGE,
    "grid.linewidth": 0.6,
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "legend.fontsize": 8,
    "figure.dpi": 300,
    # Embed TrueType, not Type 3: matplotlib defaults to pdf.fonttype 3,
    # which puts Type 3 fonts in the finished PDF.
    "pdf.fonttype": 42,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})


def style(ax, grid_axis="y"):
    ax.set_facecolor(INK)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(EDGE)
        ax.spines[side].set_linewidth(0.8)
    ax.grid(True, axis=grid_axis, alpha=0.55, zorder=0)
    ax.set_axisbelow(True)


df = pd.read_csv(DATA / "LROCCraters.csv")
df = df.rename(columns={"Diameter (km)": "d_km", "Long": "lon", "Lat": "lat"})
std = df[df["tag"] == "standard"].copy()
unclean = df[df["tag"] != "standard"].copy()
std = std[(std["d_km"] >= 5.0) & (std["d_km"] <= 20.0)]

# ---------------------------------------------------------------- figure 1
# Cumulative crater size-frequency distribution. The slope of a log-log
# cumulative count is the crater size-frequency law exponent, which is the
# observable that governs how much of the surface a rover must negotiate.
fig, ax = plt.subplots(figsize=(4.6, 3.1))
style(ax, "both")
# Cumulative count N(>D): the number of catalogued craters whose
# diameter exceeds the threshold D. This is the survival function of the
# diameter distribution, so it decreases monotonically with D.
d_sorted = np.sort(std["d_km"].values)
n = len(d_sorted) - np.arange(len(d_sorted))   # N(>d_sorted[i])
ax.plot(d_sorted, n, color=ACCENT, lw=1.8, zorder=5, label="LROC catalogue")
# Least-squares fit of log10 N(>D) = log10 k - gamma log10 D over the
# interior of the band, where the cumulative curve is well conditioned.
mask = (d_sorted >= 5.5) & (d_sorted <= 19.0)
lx = np.log10(d_sorted[mask])
ly = np.log10(np.maximum(n[mask], 1.0))
A = np.vstack([np.ones_like(lx), lx]).T
coef, *_ = np.linalg.lstsq(A, ly, rcond=None)
gamma = -coef[1]
k10 = 10.0 ** coef[0]
ax.plot(d_sorted, k10 * d_sorted ** (-gamma), color=AMBER, lw=1.4, ls="--",
        zorder=4, label=rf"fit $N(>D)\propto D^{{{-gamma:.2f}}}$")
print(f"  fitted cumulative exponent gamma = {gamma:.3f}")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("crater diameter $D$  (km)")
ax.set_ylabel("cumulative count $N(>D)$")
ax.set_title("Cumulative crater size-frequency distribution", color=TXT,
             loc="left", pad=8)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:g}"))
ax.legend(facecolor=PANEL, edgecolor=EDGE, labelcolor=TXT, framealpha=0.9)
fig.savefig(FIG / "fig_crater_sfd.pdf")
fig.savefig(FIG / "fig_crater_sfd.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------------- figure 2
# Where the catalogue's craters actually are, in an orthographic
# selenographic projection. This is the density field a planner would face
# before any route is chosen.
fig, ax = plt.subplots(figsize=(4.6, 4.6))
ax.set_facecolor(INK)
lon = np.deg2rad(std["lon"].values)
lat = np.deg2rad(std["lat"].values)
# Orthographic projection centred at 0 longitude, 0 latitude.
x = np.cos(lat) * np.sin(lon)
y = np.cos(lat0 := 0.0) * np.sin(lat) - np.sin(lat0) * np.cos(lat) * np.cos(lon)
ax.scatter(x, y, s=3.2, c=ACCENT, alpha=0.45, linewidths=0, zorder=4)
# The limb of the visible hemisphere.
th = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(th), np.sin(th), color=EDGE, lw=1.0, zorder=3)
ax.axhline(0, color=EDGE, lw=0.6, zorder=2)
ax.axvline(0, color=EDGE, lw=0.6, zorder=2)
ax.set_xlim(-1.06, 1.06)
ax.set_ylim(-1.06, 1.06)
ax.set_aspect("equal")
ax.axis("off")
# The plotted set is the standard-tagged subset, not the whole catalogue.
ax.set_title(f"{len(std):,} standard-tagged craters, 5--20 km diameter",
             color=TXT, loc="left", pad=6)
ax.text(-1.0, -1.02,
        "orthographic, centred at 0N, 0E \u2014 the visible hemisphere only",
        color=TXT_DIM, fontsize=7.5, transform=ax.transData)
# The projection compresses area towards the limb, so the bright ring is a
# projection artefact, not a concentration of craters.
near = int((np.abs(std["lon"].values) < 90).sum())
print(f"  plotted: {len(std)} craters; near-side |lon|<90: {near} "
      f"({100.0 * near / len(std):.1f}%), far-side: {len(std) - near} "
      f"({100.0 * (len(std) - near) / len(std):.1f}%)")
fig.savefig(FIG / "fig_crater_map.pdf")
fig.savefig(FIG / "fig_crater_map.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------------- figure 3
# The hazard a rover actually meets: the probability that a crater of at
# least a given diameter lies within a straight-line traverse of length L.
# For a uniform areal density n_A, the expected count in a corridor of area
# A = 2 w L is n_A A, and the probability of at least one is 1 - exp(-n_A A).
fig, ax = plt.subplots(figsize=(4.6, 3.1))
style(ax, "both")
# Areal density of catalogued craters, per square kilometre, over the
# 5-20 km band: total count divided by the lunar surface area.
lunar_area_km2 = 37_920_000.0
# Differential areal density of craters against diameter, measured from
# the catalogue over the band it actually covers, then extrapolated by the
# fitted power law down to rover scale.
#
# The measured band and the extrapolated band are separated deliberately:
# below 5 km the catalogue says nothing, and the extrapolation is a model,
# not a measurement. The figure exists to make that gap visible.
w_m = 6.0   # corridor half-width used in the encounter-probability inset
traverse_km = np.linspace(0.1, 20.0, 400)
A = 2.0 * (w_m / 1000.0) * traverse_km   # corridor area swept by the traverse

bins = np.arange(5.0, 20.0, 0.5)
counts, edges = np.histogram(std["d_km"], bins=bins)
centres = 0.5 * (edges[:-1] + edges[1:])
dD = edges[1] - edges[0]
density = counts / (lunar_area_km2 * dD)     # craters per km^2 per km of diameter

ax.plot(centres, density, "o", color=ACCENT, ms=4.2, zorder=6,
        label="measured (LROC catalogue)")

# The fitted cumulative law N(>D) = k D^-gamma implies a differential
# density that falls as D^-(gamma+1).
gamma_d = gamma + 1.0
Dfit = np.linspace(5.0, 20.0, 200)
kfit = float(np.median(density * centres ** gamma_d))
ax.plot(Dfit, kfit * Dfit ** (-gamma_d), color=AMBER, lw=1.5, ls="--",
        zorder=5, label=rf"fitted law, $dN/dD \propto D^{{{-gamma_d:.2f}}}$")

# Extrapolation down to rover scale, drawn in the dim accent and labelled.
Dext = np.logspace(-3, np.log10(5.0), 200)
ax.plot(Dext, kfit * Dext ** (-gamma_d), color=ACCENT_DIM, lw=1.3, ls=":",
        zorder=4, label="extrapolation (model, not measurement)")
ax.axvline(5.0, color=EDGE, lw=1.0, zorder=3)
ax.text(5.4, ax.get_ylim()[1] * 0.25, "catalogue limit", color=TXT_DIM,
        fontsize=7.5, rotation=90, va="bottom")
ax.axvline(1.0e-3, color=ACCENT_DIM, lw=0.8, ls=":", zorder=3)
ax.text(1.15e-3, ax.get_ylim()[1] * 0.25, "rover scale", color=ACCENT_DIM,
        fontsize=7.5, rotation=90, va="bottom")

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("crater diameter  (km)")
ax.set_ylabel(r"areal density  (craters km$^{-2}$ km$^{-1}$)")
ax.set_title("Crater density against diameter", color=TXT, loc="left", pad=14)
ax.set_ylim(top=ax.get_ylim()[1] * 0.35)
ax.legend(facecolor=PANEL, edgecolor=EDGE, labelcolor=TXT, framealpha=0.9,
          loc="lower left", bbox_to_anchor=(0.0, 0.0))
print(f"  differential exponent = -{gamma_d:.3f}")
fig.savefig(FIG / "fig_crater_hazard.pdf")
fig.savefig(FIG / "fig_crater_hazard.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------------- figure 4
# Catalogue composition: how the catalogue is qualified, and the diameter
# histogram that a planner's obstacle population is drawn from.
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.6, 2.5),
                               gridspec_kw={"width_ratios": [1.15, 1]})
style(ax1, "y")
tags = df["tag"].value_counts()
labels = ["standard", "uncertain", "other"]
vals = [tags.get("standard", 0), tags.get("?", 0),
        int(tags.sum() - tags.get("standard", 0) - tags.get("?", 0))]
ax1.bar(labels, vals, color=[ACCENT, ACCENT_DIM, EDGE], width=0.62, zorder=5)
for i, v in enumerate(vals):
    ax1.text(i, v, f"{v:,}", ha="center", va="bottom", color=TXT, fontsize=7.5)
ax1.set_ylabel("craters")
ax1.set_title("Catalogue qualification", color=TXT, loc="left", pad=6)
ax1.tick_params(axis="x", labelrotation=18)

style(ax2, "y")
ax2.hist(std["d_km"], bins=np.arange(5, 20.5, 1.0), color=ACCENT,
         edgecolor=INK, linewidth=0.5, zorder=5)
ax2.set_xlabel("diameter (km)")
ax2.set_ylabel("craters")
ax2.set_title("Diameter histogram", color=TXT, loc="left", pad=6)
fig.tight_layout()
fig.savefig(FIG / "fig_crater_catalogue.pdf")
fig.savefig(FIG / "fig_crater_catalogue.png", dpi=300)
plt.close(fig)

# ------------------------------------------------------- LROC strip figure
# The real orbital image the catalogue was built from. The point of the
# figure is the resolution limit: the catalogue covers what is visible
# from orbit, and the rover's real hazard is everything smaller, which
# the same image cannot resolve.
from PIL import Image
import numpy as np

LROC = ROOT / 'data' / 'lroc_kaguya_sample.png'
if LROC.exists():
    src = Image.open(LROC).convert('L')
    M_PER_PX = 1180.0          # the downsampled DeepMoon product

    W = 1400
    overview = src.resize((W, int(W * src.height / src.width)), Image.LANCZOS)
    ov = np.asarray(overview).astype('float32')

    best, bx, by = -1.0, 0, 0
    win = 220
    for yy in range(0, max(1, ov.shape[0] - win), 60):
        for xx in range(0, max(1, ov.shape[1] - win), 60):
            score = float(ov[yy:yy + win, xx:xx + win].std())
            if score > best:
                best, bx, by = score, xx, yy

    fig = plt.figure(figsize=(4.6, 3.5))
    ax = fig.add_axes([0.02, 0.30, 0.96, 0.64])
    ax.imshow(ov, cmap='gray', vmin=0, vmax=255, aspect='auto')
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(EDGE)
    ax.add_patch(plt.Rectangle((bx, by), win, win, fill=False,
                               edgecolor=ACCENT, linewidth=1.4, zorder=5))
    ax.set_title('Lunar Reconnaissance Orbiter wide-angle strip, 1180 m per pixel',
                 color=TXT, loc='left', pad=6, fontsize=8.2)

    ax2 = fig.add_axes([0.58, 0.05, 0.40, 0.22])
    px = int(bx / W * src.width)
    py = int(by / ov.shape[0] * src.height)
    side = max(64, int(win / W * src.width))
    crop = src.crop((px, py, px + side, py + int(side * 0.62)))
    ax2.imshow(crop, cmap='gray', vmin=0, vmax=255, aspect='auto')
    ax2.set_xticks([])
    ax2.set_yticks([])
    for s in ax2.spines.values():
        s.set_color(ACCENT)
    ax2.set_title('full resolution', color=ACCENT, loc='left', pad=3, fontsize=7)

    bar_px = 1000.0 / M_PER_PX * (W / src.width)
    x0, y0 = ov.shape[1] - 20 - bar_px, ov.shape[0] - 20
    ax.plot([x0, x0 + bar_px], [y0, y0], color=ACCENT, lw=2.4, zorder=6)
    ax.text(x0 + bar_px / 2, y0 - 12, '1000 km', color=ACCENT, ha='center',
            fontsize=7)

    ax3 = fig.add_axes([0.02, 0.05, 0.52, 0.22])
    ax3.axis('off')
    ax3.text(0.0, 1.00, 'What the catalogue can see', color=ACCENT, fontsize=7.4,
             fontweight='bold', va='top')
    ax3.text(0.0, 0.70, 'Craters above roughly 5 km are catalogued',
             color=TXT_DIM, fontsize=6.9, va='top')
    ax3.text(0.0, 0.48, 'and can be planned around. Everything',
             color=TXT_DIM, fontsize=6.9, va='top')
    ax3.text(0.0, 0.26, 'smaller is the hazard, and it is',
             color=TXT_DIM, fontsize=6.9, va='top')
    ax3.text(0.0, 0.04, 'invisible from orbit.', color=TXT_DIM, fontsize=6.9,
             va='top')

    fig.savefig(FIG / 'fig_lroc_strip.pdf')
    fig.savefig(FIG / 'fig_lroc_strip.png', dpi=300)
    plt.close(fig)
    print('wrote figures/fig_lroc_strip.pdf')

for name in ("fig_crater_sfd", "fig_crater_map", "fig_crater_hazard",
             "fig_crater_catalogue"):
    p = FIG / f"{name}.pdf"
    print(f"wrote {p}  ({p.stat().st_size // 1024} KB)")

n_5 = int((std["d_km"] >= 5.0).sum())
print(f"catalogued craters: {len(df)}  standard: {len(std)}  "
      f"areal density in 5-20 km band: {n_5 / lunar_area_km2:.3e} /km^2")
