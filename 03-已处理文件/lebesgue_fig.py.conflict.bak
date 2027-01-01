import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"]=False
plt.rcParams["font.size"]=13
from matplotlib.patches import Rectangle
from matplotlib.animation import FuncAnimation, PillowWriter

# open sets on [0,1]: U1=(-0.1,0.6), U2=(0.4,1.1)
def contained(x0, d):
    # interval [x0, x0+d] with x0 in [0, 1-d]
    x1 = x0 + d
    in1 = (x0 > -0.1) and (x1 < 0.6)
    in2 = (x0 > 0.4) and (x1 < 1.1)
    return in1 or in2, in1, in2

def draw_panel(ax, x0, d, title, points=False):
    ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.5, 1.1)
    ax.set_yticks([])
    # U1 bar
    ax.add_patch(Rectangle((-0.05, 0.55), 0.65, 0.18, color="#56B4E9", label="U1=(-0.1,0.6)"))
    ax.add_patch(Rectangle((0.4, 0.30), 0.65, 0.18, color="#E69F00", label="U2=(0.4,1.1)"))
    ax.legend(loc="lower right", fontsize=11, ncol=2)
    ax.add_patch(Rectangle((0.4, 0.55), 0.2, 0.18, color="#0072B2", alpha=0.9))
    ax.plot([0,1],[0.95,0.95], color="k", lw=2)
    ax.text(-0.04, 1.00, "1", ha="center", va="bottom", fontsize=12)
    ax.text(1.04, 1.00, "1", ha="center", va="bottom", fontsize=12)
    # E block
    ok, in1, in2 = contained(x0, d)
    col = "#2ca02c" if ok else "#d62728"
    if points:
        ax.plot([x0, x0 + d], [0.12, 0.12], "o", color=col, ms=16)
    else:
        ax.add_patch(Rectangle((x0, 0.05), d, 0.14, color=col, alpha=0.85))
    ax.text(x0 + d/2, 0.22, f"diam={d:.2f}", ha="center", fontsize=13, color="k")
    ax.set_title(title, fontsize=15)
    ax.grid(False)

# ---------- static ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 9), gridspec_kw={"wspace":0.18})
fig.suptitle("Lebesgue number：U1=(-0.1,0.6), U2=(0.4,1.1) 覆盖 [0,1]，临界 δ* = 0.2", fontsize=18)
draw_panel(a1, 0.40, 0.20, "left: 坏集合 E={0.4,0.6}，diam=0.2（临界）", points=True)
a1.annotate("", xy=(0.4, 0.02), xytext=(0.6, 0.02), arrowprops=dict(arrowstyle="<->", color="crimson", lw=2))
a1.text(0.5, 0.10, "δ* = 0.2", ha="center", color="crimson", fontsize=13)
# right: threshold chart
xs = np.linspace(0, 0.4, 400)
valid = xs <= 0.2
a2.set_xlim(0, 0.4); a2.set_ylim(-0.05, 1.05)
a2.axvspan(0.0001, 0.2, color="#56B4E9", alpha=0.7)
a2.axvspan(0.2, 0.4, color="#E69F00", alpha=0.7)
a2.axvline(0.2, color="crimson", lw=2, linestyle="--")
a2.text(0.2, 1.03, "δ* = 0.2", ha="center", color="crimson", fontsize=14)
a2.text(0.10, 0.55, "δ 是 Lebesgue number", ha="center", fontsize=14)
a2.text(0.30, 0.55, "δ 不是", ha="center", fontsize=14)
a2.set_xlabel("δ", fontsize=14); a2.set_ylabel("is δ a Lebesgue number?", fontsize=13)
a2.set_title("right: 临界线（参数图）", fontsize=15)
fig.add_artist(plt.Line2D([0.5, 0.5], [0, 1], transform=fig.transFigure, color="k", lw=1))
fig.savefig("lebesgue_static.png", dpi=100)
plt.close(fig)

# ---------- animation ----------
fig, (p1, p2) = plt.subplots(1, 2, figsize=(16, 9))
fig.suptitle("联动动图：diam=0.19 的集合永不坏；diam=0.22 的集合在接缝处会坏", fontsize=17)
frames = 60
centers = np.linspace(0.1, 0.9, frames)

def animate(i):
    for ax in (p1, p2):
        ax.cla()
    c = centers[i]
    d_small = 0.19
    x0s = min(max(c - d_small/2, 0), 1 - d_small)
    draw_panel(p1, x0s, d_small, f"t={i}: diam=0.19 (<δ*)")
    d_big = 0.22
    x0b = min(max(c - d_big/2, 0), 1 - d_big)
    draw_panel(p2, x0b, d_big, f"t={i}: diam=0.22 (>δ*)")
    return p1, p2

anim = FuncAnimation(fig, animate, frames=frames, interval=80)
anim.save("lebesgue_anim.gif", writer=PillowWriter(fps=12))
plt.close(fig)
print("done")
