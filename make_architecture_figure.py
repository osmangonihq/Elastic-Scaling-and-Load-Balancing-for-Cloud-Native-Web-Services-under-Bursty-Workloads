# coding=utf-8
"""Draw a clean, publication-quality architecture and control-loop diagram for Fig. 1."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures", "fig1_architecture.png")
plt.rcParams.update({"font.family": "serif", "font.size": 10, "figure.dpi": 180})

fig, ax = plt.subplots(figsize=(11.5, 6.6))
ax.set_xlim(0, 14); ax.set_ylim(0, 8.6); ax.axis("off")
BLUE = "#1f4e79"; LBLUE = "#dce6f1"; ORANGE = "#f2b632"; LORANGE = "#fff2cc"
GREEN = "#548235"; LGREEN = "#e2f0d9"; GREY = "#f5f6f7"; RED = "#c0504d"


def box(x, y, w, h, text, fc=LBLUE, ec=BLUE, fs=9, lw=1.4):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.015,rounding_size=0.06",
                       linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs, zorder=3)
    return p


def arrow(x1, y1, x2, y2, color=BLUE, dashed=False, lw=1.7, scale=13):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=scale,
                        linewidth=lw, linestyle=((0,(4,3)) if dashed else "-"),
                        color=color, zorder=4, connectionstyle="arc3,rad=0")
    ax.add_patch(a)


ax.text(7.0, 8.28, "Simulated cloud-native service: data plane and elastic control loop",
        ha="center", va="center", fontsize=13, weight="bold", color=BLUE)
ax.text(4.6, 7.92, "DATA PLANE (request path)", ha="center", fontsize=8.8, color=BLUE, weight="bold")
ax.text(11.75, 7.92, "CONTROL PLANE (feedback loop)", ha="center", fontsize=8.8, color=RED, weight="bold")

# --- clients ---
box(0.3, 6.55, 2.5, 0.95, "Clients / Workload generator\nPoisson arrivals  λ(t)", fc=GREY, fs=9)
ax.text(1.55, 6.28, "burst: 8 → 32 req/s", ha="center", fontsize=8, color=BLUE)
# --- load balancer ---
box(3.35, 6.55, 2.6, 0.95, "Load Balancer\nRR / Least-Conn / Random", fs=9)
arrow(2.8, 7.02, 3.35, 7.02)

# --- replica pool ---
pool = FancyBboxPatch((6.45, 4.75), 3.25, 2.75,
                      boxstyle="round,pad=0.04,rounding_size=0.08",
                      linewidth=1.4, edgecolor=BLUE, facecolor="#f7faff",
                      linestyle="--", zorder=1)
ax.add_patch(pool)
ax.text(8.07, 7.22, "Elastic replica pool  (N = 1 … 12)", ha="center", fontsize=8.8,
        color=BLUE, weight="bold")
for x, label in [(6.60,"Replica 1\nqueue+CPU"),(7.90,"Replica 2\nqueue+CPU"),(9.20,"… N")]:
    w = 1.20 if x != 9.20 else 0.40
    box(x, 5.95, w, 0.9, label, fs=8 if x != 9.12 else 9)
arrow(5.95, 7.02, 7.3, 6.55, lw=1.5)
arrow(5.95, 7.02, 8.75, 6.55, lw=1.5)
arrow(5.95, 7.02, 9.35, 6.55, lw=1.5)
box(6.65, 4.95, 2.85, 0.72,
    "Telemetry: backlog · utilisation · RT · SLA", fc=LGREEN, ec=GREEN, fs=7.8)
for x in [7.20, 8.50, 9.40]:
    arrow(x, 5.95, x, 5.67, color=GREEN, lw=1.2, scale=10)

# --- controller column ---
ax.text(11.75, 7.45, "Elastic Controller", ha="center", va="center",
        fontsize=10.5, weight="bold", color=RED)
ctrl = FancyBboxPatch((10.35, 3.0), 2.8, 4.05,
                      boxstyle="round,pad=0.04,rounding_size=0.08",
                      linewidth=1.6, edgecolor=RED, facecolor=LORANGE, zorder=1)
ax.add_patch(ctrl)
for y, txt in [(6.35,"Monitor\nevery 10 s"),
               (5.25,"Decide\nthreshold / trend forecast"),
               (4.15,"Act\ncooldown 20 s · startup 15 s"),
               (3.10,"Objective\nSLA ≤ 0.5 s · cost 0.15 $/h")]:
    box(10.55, y, 2.4, 0.85, txt, fc=LORANGE, ec=RED, fs=8, lw=1.0)
for y in [6.2, 5.1, 4.0]:
    arrow(11.75, y, 11.75, y-0.1, color=RED, lw=1.0, scale=8)

# feedback paths
arrow(9.5, 5.3, 10.35, 6.55, color=GREEN, dashed=True, lw=1.5)      # telemetry -> monitor
arrow(10.35, 4.55, 9.7, 5.0, color=RED, dashed=True, lw=1.5)        # act -> pool
arrow(10.35, 7.70, 4.65, 7.70, color=RED, dashed=True, lw=1.5)      # decide -> LB (over the top)
arrow(4.65, 7.70, 4.65, 7.5, color=RED, dashed=True, lw=1.5, scale=10)

# --- evaluation metrics ---
box(2.0, 1.55, 9.7, 1.15,
    "Evaluation metrics: mean RT · P95 RT · SLA violation rate · mean utilisation · active instances · cost\n"
    "Five fixed seeds (11, 22, 33, 44, 55) → mean ± standard deviation over 5 replications",
    fc=GREY, fs=8.2)
arrow(8.07, 4.95, 8.07, 2.7, lw=1.4)

# --- legend ---
arrow(0.5, 0.85, 1.6, 0.85, lw=1.8); ax.text(1.75, 0.85, "request flow", va="center", fontsize=8.5)
arrow(3.6, 0.85, 4.7, 0.85, color=RED, dashed=True, lw=1.6); ax.text(4.85, 0.85, "control action", va="center", fontsize=8.5)
arrow(6.9, 0.85, 8.0, 0.85, color=GREEN, dashed=True, lw=1.6); ax.text(8.15, 0.85, "telemetry", va="center", fontsize=8.5)
ax.text(0.35, 0.25, "Solid arrows = data plane; dashed arrows = monitoring and control feedback.",
        fontsize=8, color="#555555")

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("Saved", OUT)
