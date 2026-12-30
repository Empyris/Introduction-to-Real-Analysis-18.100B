#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""fig_L14 组 3 —— 嵌套闭球套 B(2/4^{k-1}, y_k)：静态总图 + 联动动图。

数学
----
r_k = 2/4^{k-1},  y_k = 0.6 + 0.5/4^{k-1},  交 = {0.6}。
嵌套核验：|y_{k+1} - y_k| = 0.375/4^{k-1}, r_{k+1} = 0.5/4^{k-1}，
  和 0.875/4^{k-1} <= 2/4^{k-1} = r_k  (对一切 k)。
选点：x_{n_k} = 0.6 + 0.55 r_k，落在第 k 层球内，|x_{n_k} - 0.6| = 0.55 r_k -> 0。

用法：python fig_L14_3.py [static|gif]
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 同目录 common.py
import common as C
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = r"C:\Users\27063\fig_L14\out3"
os.makedirs(OUT, exist_ok=True)
PNG_PATH = os.path.join(OUT, "fig_L14_3a.png")
GIF_PATH = os.path.join(OUT, "fig_L14_3b.gif")

BLUE, ORANGE, GREEN, PURPLE, GREY, INK = (C.BLUE, C.ORANGE, C.GREEN,
                                          C.PURPLE, C.GREY, C.INK)
XSTAR = 0.6


def rk(k):
    return 2.0 / 4.0 ** (k - 1)


def yk(k):
    return 0.6 + 0.5 / 4.0 ** (k - 1)


def xsub(k):
    return XSTAR + 0.55 * rk(k)


# ---- 断言：嵌套、交唯一、子序列收敛 -------------------------------------
for _k in range(1, 16):
    _gap = abs(yk(_k + 1) - yk(_k)) + rk(_k + 1)
    assert _gap <= rk(_k) + 1e-12, (_k, _gap, rk(_k))
    assert abs(xsub(_k) - XSTAR) <= rk(_k)
    assert abs(xsub(_k) - XSTAR) < rk(_k)
with open(os.path.join(OUT, "asserts.txt"), "w", encoding="utf-8") as f:
    f.write("r_k: %s\n" % [rk(k) for k in range(1, 8)])
    f.write("nested: |dy|+r_{k+1} <= r_k for k=1..15 OK\n")
    f.write("x_{n_k} - x* = 0.55*r_k: %s\n" % [abs(xsub(k) - XSTAR)
                                               for k in range(1, 8)])

TITLE_1 = ("r_k = 2/4^{k-1}：k=1 是 2，k=2 是 0.5，k=3 是 0.125；"
           "球套一层套一层，交恰好一个点 x = 0.6")
TITLE_2 = ("|y_{k+1}-y_k| + r_{k+1} = 0.875/4^{k-1} ≤ r_k —— 嵌套成立靠的是这个不等式")
T_L = "视角 A：闭球套逐层嵌套，球心 y_k → 0.6，半径缩向 0"
T_R = "视角 B：半径 r_k 沿对数轴直落 —— 2 → 0.03125 → 4.8×10⁻⁷"
GIF_TITLE = "闭球套逐层套进来：每多一层半径 ÷4，交集被压到唯一一点 x = 0.6"
# 避免上标 Unicode（铁律 6）—— 标题里只用普通字符：
TITLE_1 = TITLE_1.replace("2/4^{k-1}", "2/4^(k-1)")
TITLE_2 = TITLE_2.replace("4^{k-1}", "4^(k-1)")
T_R = T_R.replace("4.8×10⁻⁷", "4.8e-7")


def draw_left(ax, layers, cur=None):
    """layers: 要画的层号列表; cur: 当前高亮层（None 为静态）。"""
    ax.set_xlim(-1.15, 3.25)
    ax.set_ylim(0.35, 4.05)
    ax.axis("off")
    # 数轴
    ax.annotate("", xy=(3.0, 0.62), xytext=(-1.0, 0.62),
                arrowprops=dict(arrowstyle="-|>", lw=2.4, color=INK,
                                mutation_scale=22, shrinkA=0, shrinkB=0),
                zorder=2)
    for xv in (-1.0, 0.0, 0.6, 1.0, 2.0, 3.0):
        ax.plot([xv, xv], [0.58, 0.66], color=INK, lw=1.8, zorder=3)
        ax.text(xv, 0.50, ("%.1f" % xv).rstrip("0").rstrip(".") if xv != 0.6
                else "0.6", ha="center", va="top", fontsize=10.5, color=INK)
    # 竖直参考线 x = 0.6（交集唯一一点）
    ax.plot([XSTAR, XSTAR], [0.68, 3.90], color=PURPLE, lw=2.4,
            linestyle=(0, (5, 3)), zorder=1, alpha=0.9)
    ax.plot([XSTAR], [0.62], marker="o", ms=8, color=PURPLE, zorder=8)
    ax.text(XSTAR + 0.06, 3.86, "交集 = {0.6}（唯一一点）", ha="left", va="top",
            fontsize=12.5, color=PURPLE, weight="bold")
    # 各层闭球（横线段 + 端点竖帽）
    for j, k in enumerate(layers):
        yy = 3.55 - 0.78 * j          # 行高
        lo, hi = yk(k) - rk(k), yk(k) + rk(k)
        col = BLUE if cur is None or k != cur else ORANGE
        lw = 5.0 if (cur is not None and k == cur) else 3.6
        ax.plot([lo, hi], [yy, yy], color=col, lw=lw, zorder=5,
                solid_capstyle="butt", alpha=0.95)
        for e in (lo, hi):             # 闭球端点：闭 => 实心竖帽
            ax.plot([e, e], [yy - 0.09, yy + 0.09], color=col, lw=lw, zorder=5)
        ax.plot([yk(k)], [yy], marker="|", ms=13, mew=2.2, color=INK, zorder=6)
        ax.plot([xsub(k)], [yy], marker="o", ms=6.5, color=GREEN, zorder=7)
        ax.text(-1.12, yy + 0.15, r"$\bar{B}_{r_k}(y_k)$  k=%d" % k,
                ha="left", va="bottom", fontsize=11.5, color=INK)
        ax.text(hi + 0.05, yy, "r_k = %.4g" % rk(k), ha="left", va="center",
                fontsize=11, color=col)
    # 选点标注（只写一条，贴身放在第一行右端）
    ax.text(-1.12, 0.14,
            "绿点 = 第 k 层选出的 x_(n_k)（0.6 + 0.55·r_k，越靠后离 0.6 越近）",
            ha="left", va="bottom", fontsize=11.5, color=GREEN)
    ax.text(1.05, 0.98,
            "k=4: r=0.03125  k=5: 0.0078\nk=12: 2/4^11 = 4.8e-7",
            ha="left", va="bottom", fontsize=10.8, color=INK,
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#dddddd",
                      lw=1.0, alpha=0.95))


KS = np.arange(1, 13)


def draw_right(ax, upto=None, cur=None):
    ks = KS if upto is None else KS[:upto]
    rs = np.array([rk(k) for k in ks])
    ax.set_yscale("log")
    ax.set_xlim(0.7, 14.6)
    ax.set_ylim(1e-7, 6.0)
    ax.set_xlabel("层号 k（每层半径 r_k = 2/4^(k-1)）", fontsize=12.5)
    ax.set_ylabel("闭球半径 r_k（对数轴）", fontsize=12.5)
    ax.grid(True, which="major", color="#e6e6e6", lw=0.9)
    ax.axhline(1e-6, color=GREY, lw=1.7, ls=(0, (4, 3)), zorder=1)
    ax.text(1.2, 1.5e-6, "1e-6 门槛：k ≥ 12 越过", ha="left", va="bottom",
            fontsize=11, color=GREY)
    ax.plot(ks, rs, color=BLUE, lw=2.4, zorder=4,
            marker="o", ms=6, mfc="white", mec=BLUE, mew=1.8)
    # 数值贴点标注：k=1,2,3,5,12
    for kk, dx, dy, ha in ((1, 5, 8, "left"), (2, 5, 8, "left"),
                           (3, 5, 8, "left"), (5, 5, 8, "left"),
                           (12, -6, 10, "right")):
        if kk > ks.max():
            continue
        ax.annotate("k=%d: %.4g" % (kk, rk(kk)), xy=(kk, rk(kk)),
                    xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va="bottom", fontsize=10.5, color=INK,
                    zorder=9)
    if cur is not None:
        ax.plot([cur], [rk(cur)], marker="o", ms=11, color=ORANGE, zorder=8)
        ax.annotate("k=%d  r=%s" % (cur, ("%.4g" % rk(cur))),
                    xy=(cur, rk(cur)), xytext=(-8, -20),
                    textcoords="offset points", ha="right", va="top",
                    fontsize=12, color="#8A5F00", weight="bold",
                    bbox=dict(boxstyle="round,pad=0.22", fc="white",
                              ec="#e2c9a0", lw=1.0),
                    zorder=10)
    ax.text(0.985, 0.955,
            r"$d(x,y)\leq 2r_k \to 0$  → 交里至多一个点",
            transform=ax.transAxes, ha="right", va="top", fontsize=12,
            color=INK,
            bbox=dict(boxstyle="round,pad=0.32", fc="white", ec="#dddddd",
                      lw=1.0, alpha=0.96))


def build_static():
    fig = plt.figure(figsize=(15.4, 8.0), dpi=150)
    gs = fig.add_gridspec(1, 2, left=0.045, right=0.975, bottom=0.085,
                          top=0.795, wspace=0.13)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])
    fig.text(0.5, 0.985, TITLE_1, ha="center", va="top",
             fontsize=17.0, color=INK, weight="bold")
    fig.text(0.5, 0.938, TITLE_2, ha="center", va="top",
             fontsize=16.0, color=INK, weight="bold")
    fig.add_artist(Line2D([0.035, 0.965], [0.878, 0.878], color="#d8d8d8",
                          lw=1.4, transform=fig.transFigure))
    C.seam(fig, x=0.505, y0=0.085, y1=0.795)
    draw_left(axL, [1, 2, 3])
    draw_right(axR, upto=None)
    axL.set_title(T_L, loc="left", fontsize=14.5, color=BLUE,
                  weight="bold", pad=10)
    axR.set_title(T_R, loc="left", fontsize=14.5, color=GREEN,
                  weight="bold", pad=10)
    C.save_static(fig, PNG_PATH, dpi=150, max_kb=320)
    plt.close(fig)


def save_gif_shared_palette(fdir, outpath, fps=12, width=1240, colors=64,
                            max_kb=1950):
    from PIL import Image
    files = sorted(glob.glob(os.path.join(fdir, "f*.png")))
    assert len(files) > 60, "帧数 %d 不足 61" % len(files)
    kb = None
    for col, wdt in ((colors, width), (48, width), (96, int(width * 0.90)),
                     (64, int(width * 0.82))):
        imgs = []
        for f in files:
            im = Image.open(f).convert("RGB")
            if im.width != wdt:
                im = im.resize((wdt, round(im.height * wdt / im.width)),
                               Image.LANCZOS)
            imgs.append(im)
        base = imgs[0].quantize(colors=col, method=Image.MEDIANCUT,
                                dither=Image.NONE)
        pal = [base] + [im.quantize(palette=base, dither=Image.NONE)
                        for im in imgs[1:]]
        pal[0].save(outpath, save_all=True, append_images=pal[1:],
                    duration=int(1000 / fps), loop=0, optimize=True,
                    disposal=1, interlace=False)
        kb = os.path.getsize(outpath) / 1024.0
        if kb <= max_kb:
            break
    print("[GIF] %s  %d frames  %dx%dpx  %.1f KB" %
          (outpath, len(files), pal[0].width, pal[0].height, kb))
    assert kb <= max_kb, "GIF %.0f KB 超上限 %d KB" % (kb, max_kb)
    return outpath


def build_gif(n_frames=72, fps=12):
    fig = plt.figure(figsize=(13.4, 6.6), dpi=110)
    gs = fig.add_gridspec(1, 2, left=0.045, right=0.972, bottom=0.135,
                          top=0.790, wspace=0.15)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])
    fig.text(0.5, 0.960, GIF_TITLE, ha="center", va="top",
             fontsize=15.5, color=INK, weight="bold")
    fig.add_artist(Line2D([0.03, 0.97], [0.872, 0.872], color="#d8d8d8",
                          lw=1.3, transform=fig.transFigure))
    C.seam(fig, x=0.505, y0=0.135, y1=0.790)
    prog_bg = Line2D([0.045, 0.972], [0.045, 0.045], color="#e2e2e2", lw=4.5,
                     solid_capstyle="round", transform=fig.transFigure, zorder=1)
    prog_fg = Line2D([0.045, 0.045], [0.045, 0.045], color=BLUE, lw=4.5,
                     solid_capstyle="round", transform=fig.transFigure, zorder=2)
    fig.add_artist(prog_bg)
    fig.add_artist(prog_fg)
    fdir = C.frame_dir("3b")
    for i in range(n_frames):
        cur = 1 + int(i * 4 / n_frames)        # 当前层 k = 1..4
        layers = [1, 2, 3]
        axL.clear()
        axR.clear()
        draw_left(axL, layers, cur=cur if cur in layers else None)
        draw_right(axR, upto=None, cur=cur)
        axL.set_title("视角 A：闭球套逐层嵌套，第 %d 层高亮" % cur, loc="left",
                      fontsize=12.5, color=BLUE, weight="bold", pad=8)
        axR.set_title("视角 B：r_k = 2/4^(k-1)，当前 k=%d" % cur, loc="left",
                      fontsize=12.5, color=GREEN, weight="bold", pad=8)
        prog_fg.set_xdata([0.045, 0.045 + 0.927 * i / (n_frames - 1)])
        C.capture(fig, fdir, i)
    plt.close(fig)
    save_gif_shared_palette(fdir, GIF_PATH, fps=fps, width=1600)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "static"):
        build_static()
    if mode in ("all", "gif"):
        build_gif()
