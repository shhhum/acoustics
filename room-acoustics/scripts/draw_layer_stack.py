"""Cross-section drawing of the two presentation wall stacks, thicknesses to scale.

  A: fabric 3 | 40K x 200 | 160K x 25 | ply 6
  B: fabric 3 | 40K x 200 | 100K x 25 | ply 6

Palette is tints/shades of #5D5949 and #1E1E1E (darker = denser).
Companion to compare_caps_presentation.py (same stacks).

Run:  cd sim && uv run python ../scripts/draw_layer_stack.py
Provenance: written 2026-12-06; outputs in docs/research/figures/2026-12-06-cap-160-vs-100/
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parent.parent / "docs/research/figures/2026-12-06-cap-160-vs-100"

INK, OLIVE = "#1E1E1E", "#5D5949"
BG = "#F3F1EA"
C_FABRIC, C_40K, C_100K, C_160K, C_PLY = "#8E8A78", "#CFCBBB", "#89856F", OLIVE, INK

T = {
    "en": dict(font="Helvetica Neue", title="Wall build-up, to scale", room="ROOM", venue="VENUE",
               fabric="Fabric", wool="Rockwool", cap="Dense rockwool cap", ply="Plywood", total="total",
               a="A", b="B", file="layer_stack.png"),
    "zh": dict(font=["PingFang TC", "Heiti TC", "Arial Unicode MS"], title="牆體構造（厚度依比例繪製）", room="室內", venue="場館",
               fabric="布料", wool="岩棉", cap="高密度岩棉背層", ply="夾板", total="總厚度",
               a="方案 A", b="方案 B", file="layer_stack_zh-TW.png"),
}


def row(ax, y, h, cap_density, cap_color, name, t):
    layers = [(3, C_FABRIC), (200, C_40K), (25, cap_color), (6, C_PLY)]
    x, edges = 0.0, [0.0]
    for w, c in layers:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=c, edgecolor="none"))
        x += w
        edges.append(x)
    total = x
    ax.add_patch(Rectangle((0, y), total, h, facecolor="none", edgecolor=INK, lw=1.0))
    top = y + h

    # big layer: label inside
    ax.text(103, y + h / 2, f"{t['wool']} 40 kg/m³\n200 mm", ha="center", va="center", fontsize=15, color=INK, linespacing=1.5)
    ax.text(215.5, y + h / 2, f"{cap_density}\nkg/m³", ha="center", va="center", fontsize=11,
            color="#FFFFFF", linespacing=1.3)

    # thin layers + cap: leader labels above
    def lead(xc, xt, yt, s, ha):
        ax.plot([xc, xc, xt], [top, yt, yt], color=INK, lw=0.9, solid_capstyle="butt")
        ax.text(xt + (2 if ha == "left" else -2), yt, s, ha=ha, va="center", fontsize=12, color=INK)

    lead(1.5, 10, top + 0.32 * h, f"{t['fabric']} 3 mm", "left")
    lead(215.5, 200, top + 0.32 * h, f"{t['cap']} 25 mm", "right")
    lead(231, 240, top + 0.32 * h, f"{t['ply']} 6 mm", "left")

    # dimension line below
    yd = y - 0.16 * h
    ax.annotate("", xy=(0, yd), xytext=(total, yd), arrowprops=dict(arrowstyle="<->", color=OLIVE, lw=1.0, shrinkA=0, shrinkB=0))
    ax.text(total / 2, yd - 0.09 * h, f"{t['total']} {total:.0f} mm", ha="center", va="top", fontsize=11, color=OLIVE)

    ax.text(-34, y + h / 2, name, ha="center", va="center", fontsize=17, fontweight="bold", color=INK)
    ax.text(-10, y + h / 2, t["room"], ha="center", va="center", fontsize=11, color=OLIVE, rotation=90)
    ax.text(total + 10, y + h / 2, t["venue"], ha="center", va="center", fontsize=11, color=OLIVE, rotation=270)


def draw(lang):
    t = T[lang]
    plt.rcParams.update({"font.family": t["font"], "axes.unicode_minus": False})
    fig, ax = plt.subplots(figsize=(13, 7.2), dpi=200)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    h = 60
    row(ax, 110, h, 160, C_160K, t["a"], t)
    row(ax, 0, h, 100, C_100K, t["b"], t)
    ax.text(-46, 205, t["title"], ha="left", va="center", fontsize=18, fontweight="bold", color=INK)
    ax.set_xlim(-48, 290)
    ax.set_ylim(-28, 218)
    ax.axis("off")
    fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
    fig.savefig(OUT / t["file"], facecolor=BG)
    fig.savefig(OUT / t["file"].replace(".png", "_transparent.png"), transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in T:
        draw(lang)
    print("wrote", OUT)
