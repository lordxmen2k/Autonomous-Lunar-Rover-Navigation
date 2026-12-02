#!/usr/bin/env python3
"""Schematic diagrams for the book, laid out in inches at 4.6 in wide."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

INK = "#14110E"; PANEL = "#211C17"; EDGE = "#3A322A"
ACCENT = "#7FC8D8"; ACCENT_DIM = "#4A707C"; TXT = "#EDE7DE"
TXT_DIM = "#A29786"; AMBER = "#E0A458"

plt.rcParams.update({
    "figure.facecolor": INK, "savefig.facecolor": INK,
    "font.family": "DejaVu Sans", "font.size": 8,
    "figure.dpi": 300,
    # Embed TrueType, not Type 3: matplotlib defaults to pdf.fonttype 3,
    # which puts Type 3 fonts in the finished PDF.
    "pdf.fonttype": 42, "savefig.dpi": 300,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def box(ax, x, y, w, h, label, sub=None, fc=PANEL, ec=EDGE, tc=TXT, lw=1.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
                                facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3))
    if sub:
        ax.text(x + w / 2, y + h * 0.62, label, ha="center", va="center",
                color=tc, fontsize=8.4, fontweight="bold", zorder=4)
        ax.text(x + w / 2, y + h * 0.26, sub, ha="center", va="center",
                color=TXT_DIM, fontsize=6.6, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                color=tc, fontsize=8.0, zorder=4)


def arrow(ax, p0, p1, color=ACCENT, style="-", lw=1.2, rad=0.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9,
                                 color=color, linestyle=style, linewidth=lw,
                                 connectionstyle=f"arc3,rad={rad}", zorder=5))


# ------------------------------------------------------------------ stack
fig, ax = plt.subplots(figsize=(4.6, 3.4))
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
ax.set_facecolor(INK)
rows = [
    (0.80, "Control", "wheel velocity, traction, watchdog", ACCENT),
    (0.58, "Planning", "global route, local trajectory, refusal", ACCENT),
    (0.36, "State", "visual odometry, IMU + encoder fusion, slip", ACCENT),
    (0.14, "Perception", "stereo depth, elevation map, detection", ACCENT),
]
for y, name, sub, col in rows:
    box(ax, 0.10, y, 0.80, 0.16, name, sub, fc=PANEL, ec=col, lw=1.1)
for i in range(len(rows) - 1):
    arrow(ax, (0.50, rows[i][0]), (0.50, rows[i + 1][0] + 0.16), color=ACCENT_DIM)
ax.text(0.5, 0.045, "sense and act upward   \u2192   perceive and decide downward",
        ha="center", color=TXT_DIM, fontsize=6.8)
ax.set_title("The autonomy stack", color=TXT, loc="left", pad=8)
fig.savefig(FIG / "fig_stack.pdf"); plt.close(fig)

# ------------------------------------------------------------- perception
fig, ax = plt.subplots(figsize=(4.6, 2.6))
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
box(ax, 0.02, 0.62, 0.24, 0.26, "Stereo pair", "global shutter")
box(ax, 0.02, 0.10, 0.24, 0.26, "IMU", "100-200 Hz")
box(ax, 0.31, 0.36, 0.22, 0.26, "Elevation map", "height + variance")
box(ax, 0.59, 0.36, 0.22, 0.26, "Cost map", "cost + occlusion")
box(ax, 0.84, 0.36, 0.14, 0.26, "Planner", "route", fc=PANEL, ec=ACCENT)
arrow(ax, (0.26, 0.75), (0.31, 0.56))
arrow(ax, (0.26, 0.23), (0.31, 0.40))
arrow(ax, (0.53, 0.49), (0.59, 0.49))
arrow(ax, (0.81, 0.49), (0.84, 0.49))
ax.text(0.5, 0.01, "unknown terrain is forbidden, not flat",
        ha="center", color=AMBER, fontsize=6.8)
ax.set_title("Perception to plan", color=TXT, loc="left", pad=6)
fig.savefig(FIG / "fig_perception.pdf"); plt.close(fig)

# --------------------------------------------------------------- rocker
fig, ax = plt.subplots(figsize=(4.6, 2.9))
ax.set_xlim(-0.12, 1.12); ax.set_ylim(-0.30, 1.15); ax.axis("off")
ax.set_aspect("equal", adjustable="box")
ax.set_facecolor(INK)
# differential bar
ax.plot([0.44, 0.56], [0.96, 0.96], color=ACCENT, lw=2.4,
        solid_capstyle="round", zorder=4)
ax.text(0.50, 1.03, "differential", ha="center", va="bottom",
        color=ACCENT, fontsize=7.2)
# body
ax.add_patch(FancyBboxPatch((0.30, 0.60), 0.40, 0.20,
                            boxstyle="round,pad=0.008,rounding_size=0.02",
                            facecolor=PANEL, edgecolor=EDGE, lw=1.1, zorder=3))
ax.text(0.50, 0.70, "body (held level)", ha="center", va="center",
        color=TXT, fontsize=7.2, zorder=4)
# rocker: pivot at body, forward to front wheel, back to bogie pivot
ax.plot([0.50, 0.50], [0.96, 0.72], color=ACCENT_DIM, lw=1.4, zorder=2)
ax.plot([0.50, 0.86], [0.64, 0.16], color=ACCENT, lw=2.2, zorder=3)
ax.plot([0.50, 0.26], [0.64, 0.30], color=ACCENT, lw=2.2, zorder=3)
ax.add_patch(Circle((0.50, 0.64), 0.022, facecolor=ACCENT_DIM,
                    edgecolor=ACCENT, lw=0.8, zorder=5))
# bogie: from bogie pivot to middle and rear wheels
ax.plot([0.26, 0.16], [0.30, 0.16], color=ACCENT, lw=2.2, zorder=3)
ax.plot([0.26, 0.38], [0.30, 0.16], color=ACCENT, lw=2.2, zorder=3)
ax.add_patch(Circle((0.26, 0.30), 0.020, facecolor=ACCENT_DIM,
                    edgecolor=ACCENT, lw=0.8, zorder=5))
# wheels
for wx in (0.16, 0.38, 0.86):
    ax.add_patch(Circle((wx, 0.13), 0.075, facecolor=PANEL,
                        edgecolor=ACCENT, lw=1.5, zorder=4))
# ground
ax.plot([0.02, 0.98], [0.055, 0.055], color=TXT_DIM, lw=1.0, zorder=1)
ax.text(0.50, -0.10, "side view: three wheels, mirrored on the far side",
        ha="center", color=TXT_DIM, fontsize=6.6)
ax.text(0.50, -0.20, "a level body is a perception benefit",
        ha="center", color=AMBER, fontsize=6.6)
ax.set_title("The rocker-bogie suspension", color=TXT, loc="left", pad=4)
fig.savefig(FIG / "fig_rocker.pdf"); plt.close(fig)

# --------------------------------------------------------------- energy
fig, ax = plt.subplots(figsize=(4.6, 2.7))
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
ax.set_facecolor(INK)
ax.text(0.5, 0.93, "E  =  E_grade  +  E_soil  +  E_slip", ha="center",
        color=TXT, fontsize=9.4, family="DejaVu Sans")
labels = [("E_grade", "mg sin a ds", "falls 6x on the Moon", 0.62),
          ("E_soil", "int R(x) ds", "unchanged by gravity", 0.36),
          ("E_slip", "E/eta - E", "measured from the wheels", 0.10)]
for name, formula, note, y in labels:
    ax.text(0.06, y + 0.06, name, color=ACCENT, fontsize=8.2, fontweight="bold")
    ax.text(0.34, y + 0.06, formula, color=TXT, fontsize=8.0)
    ax.text(0.34, y - 0.03, note, color=TXT_DIM, fontsize=6.8)
ax.text(0.5, 0.005, "on the Moon the soil term dominates",
        ha="center", color=AMBER, fontsize=7.0)
fig.savefig(FIG / "fig_energy.pdf"); plt.close(fig)

for name in ("fig_stack", "fig_perception", "fig_rocker", "fig_energy"):
    p = FIG / f"{name}.pdf"
    print(f"wrote {p}  ({p.stat().st_size // 1024} KB)")
