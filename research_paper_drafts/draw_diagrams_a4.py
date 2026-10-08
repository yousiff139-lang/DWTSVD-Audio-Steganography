"""
A4-compatible Block Diagram Generator
Produces high-DPI, properly-sized PNG flowcharts for Transmitter & Receiver.
Output: 8.27 x 11.69 inches @ 220 DPI  =>  ~1820 x 2572 px per page.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Palette ──────────────────────────────────────────────────────────────────
C_BG      = '#ffffff'
C_BOX     = '#1e2d54'   # dark navy  – process steps
C_KEY     = '#4b2b8a'   # purple     – security / key
C_ROUTE   = '#c45a08'   # burnt orange – decision
C_OUT     = '#145c32'   # dark green – outputs
C_IN      = '#1a4a6e'   # steel blue – inputs
C_LABEL_L = '#3a7bd5'   # blue badge – DWT-SVD
C_LABEL_R = '#e07a0a'   # orange badge – LSB
C_DWT_BG  = '#e6f2ff'
C_LSB_BG  = '#fff4e0'
C_ARROW   = '#555555'
C_TEXT    = '#ffffff'


# ── Primitive helpers ─────────────────────────────────────────────────────────

def rbox(ax, cx, cy, w, h, text,
         fc=C_BOX, tc=C_TEXT, fs=9.5, bold=True,
         badge=None, badge_color=C_LABEL_L):
    """Rounded rectangle, centered at (cx, cy)."""
    x, y = cx - w / 2, cy - h / 2
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.008",
        facecolor=fc, edgecolor='#ffffff',
        linewidth=1.3, zorder=3
    )
    ax.add_patch(patch)
    ax.text(cx, cy, text,
            ha='center', va='center', color=tc,
            fontsize=fs, fontweight='bold' if bold else 'normal',
            multialignment='center', zorder=4, linespacing=1.35)
    if badge:
        bx, by = x + w - 0.005, y + h - 0.005
        ax.text(bx, by, badge,
                ha='right', va='top',
                fontsize=7, fontweight='bold', color=badge_color, zorder=5,
                bbox=dict(boxstyle='round,pad=0.12', fc='white',
                          ec=badge_color, lw=0.8))


def diamond(ax, cx, cy, w, h, text, fc=C_ROUTE, tc=C_TEXT, fs=9.5):
    """Decision diamond, centered at (cx, cy)."""
    pts = [(cx, cy + h/2), (cx + w/2, cy),
           (cx, cy - h/2), (cx - w/2, cy)]
    poly = Polygon(pts, closed=True,
                   facecolor=fc, edgecolor='white',
                   linewidth=1.5, zorder=3)
    ax.add_patch(poly)
    ax.text(cx, cy, text,
            ha='center', va='center', color=tc,
            fontsize=fs, fontweight='bold',
            multialignment='center', zorder=4, linespacing=1.35)


def arrow(ax, x1, y1, x2, y2, label='', lpos='right'):
    """Straight arrow with optional label."""
    ax.annotate(
        '', xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle='->', color=C_ARROW, lw=1.4,
            connectionstyle='arc3,rad=0.0'
        ),
        zorder=2
    )
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx = 0.018 if lpos == 'right' else -0.018
        ha = 'left' if lpos == 'right' else 'right'
        ax.text(mx + dx, my, label,
                ha=ha, va='center', fontsize=8,
                color='#777777', style='italic', zorder=5)


def h_arrow(ax, x1, y1, x2, y2, label='', lpos='top'):
    """L-shaped arrow: horizontal then vertical."""
    ax.annotate(
        '', xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle='->', color=C_ARROW, lw=1.4,
            connectionstyle='angle,angleA=0,angleB=90'
        ),
        zorder=2
    )
    if label:
        mx = (x1 + x2) / 2
        dy = 0.012 if lpos == 'top' else -0.012
        ax.text(mx, y1 + dy, label,
                ha='center', va='bottom' if lpos == 'top' else 'top',
                fontsize=8, color='#777777', style='italic', zorder=5)


def new_ax():
    fig, ax = plt.subplots(figsize=(8.27, 11.69))
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    return fig, ax


# ═══════════════════════════════════════════════════════════════════════════════
#  TRANSMITTER
# ═══════════════════════════════════════════════════════════════════════════════

def draw_transmitter():
    fig, ax = new_ax()

    # ── Title ────────────────────────────────────────────────────────────────
    ax.text(0.5, 0.966, 'TRANSMITTER (EMBEDDING SYSTEM)',
            ha='center', va='center',
            fontsize=14, fontweight='bold', color='#1a2744')
    ax.axhline(y=0.953, xmin=0.04, xmax=0.96, color='#1a2744', lw=1.8)

    # ── Row 1: Inputs ────────────────────────────────────────────────────────
    bw, bh = 0.30, 0.052
    rbox(ax, 0.25, 0.912, bw, bh, 'Cover Audio\n(WAV, 44.1 kHz, 16-bit)', fc=C_IN, fs=9)
    rbox(ax, 0.75, 0.912, bw, bh, 'Secret Payload\n(Text / Image / Audio)',  fc=C_IN, fs=9)

    # ── Row 2: User Secret Key ───────────────────────────────────────────────
    rbox(ax, 0.5, 0.840, 0.34, bh, 'User Secret Key', fc=C_KEY, fs=10)

    # arrows: both inputs → secret key
    arrow(ax, 0.25, 0.886, 0.36, 0.856)
    arrow(ax, 0.75, 0.886, 0.64, 0.856)

    # ── Row 3: Chaotic Logistic Map ──────────────────────────────────────────
    rbox(ax, 0.5, 0.768,  0.42, bh,
         'Chaotic Logistic Map\nx₀ ∈ [0.1, 0.9]   ·   r ∈ [3.9, 4.0]',
         fc=C_KEY, fs=9)
    ax.text(0.5, 0.806, 'SHA-256', ha='center', va='center',
            fontsize=7.5, color='#888888', style='italic')
    arrow(ax, 0.5, 0.814, 0.5, 0.794)

    # ── Row 4: Payload Type Router (diamond) ─────────────────────────────────
    dw, dh = 0.26, 0.072
    diamond(ax, 0.5, 0.690, dw, dh, 'Payload Type\nRouter', fs=9.5)
    arrow(ax, 0.5, 0.742, 0.5, 0.726)

    # ── Branch sub-graph backgrounds ─────────────────────────────────────────
    bg_l = FancyBboxPatch((0.035, 0.042), 0.435, 0.607,
                          boxstyle='round,pad=0.01',
                          fc=C_DWT_BG, ec=C_LABEL_L, lw=1.5, ls='--', zorder=1)
    ax.add_patch(bg_l)
    ax.text(0.055, 0.641, 'Text → DWT-SVD Pipeline',
            ha='left', va='center', fontsize=8.5,
            color=C_LABEL_L, fontstyle='italic', fontweight='bold')

    bg_r = FancyBboxPatch((0.530, 0.042), 0.435, 0.607,
                          boxstyle='round,pad=0.01',
                          fc=C_LSB_BG, ec=C_LABEL_R, lw=1.5, ls='--', zorder=1)
    ax.add_patch(bg_r)
    ax.text(0.548, 0.641, 'Media → LSB Pipeline',
            ha='left', va='center', fontsize=8.5,
            color=C_LABEL_R, fontstyle='italic', fontweight='bold')

    # ── DWT-SVD steps (left branch, cx=0.255) ────────────────────────────────
    lx  = 0.255
    bw2 = 0.36
    step = 0.081          # vertical step between box centres
    y0_l = 0.585
    ys_l = [y0_l - i * step for i in range(7)]

    left_steps = [
        ('RS(50) Error\nCorrection Encoding',      'L1'),
        ('Byte → Bit\nConversion',                 'L2'),
        ('2-Level Haar\nDWT Decomposition',         'L3'),
        ('4×4 Block SVD\n(A = UΣVᵀ)',              'L4'),
        ('QIM Embedding\non σ₁',                   'L5'),
        ('Inverse SVD\n→ Inverse DWT',             'L6'),
        ('PCM-16\nReconstruction',                 'L7'),
    ]
    for i, (txt, lbl) in enumerate(left_steps):
        rbox(ax, lx, ys_l[i], bw2, bh, txt,
             fc=C_BOX, fs=9, badge=lbl, badge_color=C_LABEL_L)
        if i > 0:
            arrow(ax, lx, ys_l[i-1] - bh/2, lx, ys_l[i] + bh/2)

    # Route diamond → left branch
    arrow(ax, 0.5 - dw/2, 0.690, lx + bw2/2 + 0.01, 0.690)
    ax.text(0.5 - dw/2 - 0.02, 0.697, 'Text', ha='right', va='bottom',
            fontsize=8, color='#777777', style='italic')
    arrow(ax, lx, 0.690, lx, ys_l[0] + bh/2)

    # ── LSB steps (right branch, cx=0.745) ───────────────────────────────────
    rx  = 0.745
    ys_r = [y0_l - i * step for i in range(7)]

    right_steps = [
        ('Zlib\nCompression',                       'R1'),
        ('XOR Encryption\n(SHA-256 Key Stream)',     'R2'),
        ('4-Bit LSB Masking\n(S & 0xFFF0)',         'R3'),
        ('Payload Bit\nInjection (S | P₄)',          'R4'),
        ('Forced Stereo\nChannel Duplication',       'R5'),
        ('Magic Byte (0xAB)\n+ Length Header',       'R6'),
        ('PCM-16\nReconstruction',                   'R7'),
    ]
    for i, (txt, lbl) in enumerate(right_steps):
        rbox(ax, rx, ys_r[i], bw2, bh, txt,
             fc=C_BOX, fs=9, badge=lbl, badge_color=C_LABEL_R)
        if i > 0:
            arrow(ax, rx, ys_r[i-1] - bh/2, rx, ys_r[i] + bh/2)

    # Route diamond → right branch
    arrow(ax, 0.5 + dw/2, 0.690, rx - bw2/2 - 0.01, 0.690)
    ax.text(0.5 + dw/2 + 0.02, 0.697, 'Media', ha='left', va='bottom',
            fontsize=8, color='#777777', style='italic')
    arrow(ax, rx, 0.690, rx, ys_r[0] + bh/2)

    # ── Output ───────────────────────────────────────────────────────────────
    out_y = 0.042
    rbox(ax, 0.5, out_y, 0.40, bh,
         'Stego Audio Output (WAV)', fc=C_OUT, fs=10.5)

    # Branches → output
    bot_y = out_y + bh/2 + 0.01   # collect line y
    arrow(ax, lx, ys_l[-1] - bh/2, lx, bot_y)
    arrow(ax, lx, bot_y, 0.5 - 0.20, out_y + bh/2)
    arrow(ax, rx, ys_r[-1] - bh/2, rx, bot_y)
    arrow(ax, rx, bot_y, 0.5 + 0.20, out_y + bh/2)

    out_path = os.path.join(SCRIPT_DIR, 'transmitter_block_diagram.png')
    plt.savefig(out_path, dpi=220, bbox_inches='tight',
                facecolor='white', pad_inches=0.15)
    plt.close()
    print(f'[✓] Transmitter saved  →  {out_path}')


# ═══════════════════════════════════════════════════════════════════════════════
#  RECEIVER
# ═══════════════════════════════════════════════════════════════════════════════

def draw_receiver():
    fig, ax = new_ax()

    # ── Title ────────────────────────────────────────────────────────────────
    ax.text(0.5, 0.966, 'RECEIVER (EXTRACTION SYSTEM)',
            ha='center', va='center',
            fontsize=14, fontweight='bold', color='#1a2744')
    ax.axhline(y=0.953, xmin=0.04, xmax=0.96, color='#1a2744', lw=1.8)

    # ── Row 1: Inputs ────────────────────────────────────────────────────────
    bw, bh = 0.30, 0.052
    rbox(ax, 0.27, 0.912, bw, bh, 'Stego Audio\n(WAV)', fc=C_IN, fs=9.5)
    rbox(ax, 0.73, 0.912, bw, bh, 'User Secret Key',     fc=C_KEY, fs=9.5)

    # ── Row 2: Extract header ─────────────────────────────────────────────────
    rbox(ax, 0.5, 0.840, 0.38, bh,
         'Extract LSBs from\nFirst 10 Samples', fc=C_BOX, fs=9.5)
    arrow(ax, 0.27, 0.886, 0.40, 0.856)
    arrow(ax, 0.73, 0.886, 0.60, 0.856)

    # ── Row 3: Magic Byte Decision ───────────────────────────────────────────
    dw, dh = 0.26, 0.072
    diamond(ax, 0.5, 0.758, dw, dh,
            'Magic Byte\n0xAB Found?', fs=9.5)
    arrow(ax, 0.5, 0.814, 0.5, 0.794)

    # ── Branch sub-graph backgrounds ─────────────────────────────────────────
    bg_l = FancyBboxPatch((0.035, 0.042), 0.435, 0.640,
                          boxstyle='round,pad=0.01',
                          fc=C_DWT_BG, ec=C_LABEL_L, lw=1.5, ls='--', zorder=1)
    ax.add_patch(bg_l)
    ax.text(0.055, 0.675, 'DWT-SVD Extraction',
            ha='left', va='center', fontsize=8.5,
            color=C_LABEL_L, fontstyle='italic', fontweight='bold')

    bg_r = FancyBboxPatch((0.530, 0.042), 0.435, 0.640,
                          boxstyle='round,pad=0.01',
                          fc=C_LSB_BG, ec=C_LABEL_R, lw=1.5, ls='--', zorder=1)
    ax.add_patch(bg_r)
    ax.text(0.548, 0.675, 'LSB Extraction',
            ha='left', va='center', fontsize=8.5,
            color=C_LABEL_R, fontstyle='italic', fontweight='bold')

    # ── Chaotic Map (shared, center — drawn on top of backgrounds) ───────────
    rbox(ax, 0.5, 0.688, 0.30, bh,
         'Chaotic Map\nRegeneration', fc=C_KEY, fs=9)

    # ── DWT-SVD steps (left, cx=0.255) ───────────────────────────────────────
    lx  = 0.255
    bw2 = 0.36
    step = 0.085
    y0_l = 0.622
    ys_l = [y0_l - i * step for i in range(7)]

    left_steps = [
        ('2-Level Haar\nDWT Decomposition',          'E1'),
        ('4×4 Block SVD\nDecomposition',             'E2'),
        ('QIM Decision\n(σ₁ Distance Check)',        'E3'),
        ('Header Extraction\n(32 Static Blocks)',    'E4'),
        ('Chaotic Index\nDeshuffle',                 'E5'),
        ('Bit → Byte\nConversion',                   'E6'),
        ('Reed-Solomon\nRS(50) Decoding',            'E7'),
    ]
    for i, (txt, lbl) in enumerate(left_steps):
        rbox(ax, lx, ys_l[i], bw2, bh, txt,
             fc=C_BOX, fs=9, badge=lbl, badge_color=C_LABEL_L)
        if i > 0:
            arrow(ax, lx, ys_l[i-1] - bh/2, lx, ys_l[i] + bh/2)

    # Decision → left branch (No)
    arrow(ax, 0.5 - dw/2, 0.758, lx + bw2/2 + 0.01, 0.758)
    ax.text(0.5 - dw/2 - 0.02, 0.765, 'No', ha='right', va='bottom',
            fontsize=8, color='#777777', style='italic')
    arrow(ax, lx, 0.758, lx, ys_l[0] + bh/2)

    # Chaotic map ↔ left branch (indices)
    arrow(ax, 0.5 - 0.15, 0.688, lx + bw2/2, 0.688)
    ax.text(0.5 - 0.075, 0.693, 'Indices', ha='center', va='bottom',
            fontsize=7.5, color='#777777', style='italic')

    # ── LSB steps (right, cx=0.745) ──────────────────────────────────────────
    rx  = 0.745
    ys_r = [y0_l - i * step for i in range(7)]

    right_steps = [
        ('Extract 4 LSBs\nper Sample',              'D1'),
        ('Parse Header\n(Magic + Length)',           'D2'),
        ('Reconstruct\nEncrypted Bytes',            'D3'),
        ('XOR Decryption\n(SHA-256 Key Stream)',    'D4'),
        ('Zlib\nDecompression',                     'D5'),
        ('Payload Type\nIdentification',            'D6'),
        ('Recovered Media\n(Image / Audio)',        'D7'),
    ]
    for i, (txt, lbl) in enumerate(right_steps):
        fc = C_OUT if i == 6 else C_BOX
        rbox(ax, rx, ys_r[i], bw2, bh, txt,
             fc=fc, fs=9, badge=lbl, badge_color=C_LABEL_R)
        if i > 0:
            arrow(ax, rx, ys_r[i-1] - bh/2, rx, ys_r[i] + bh/2)

    # Decision → right branch (Yes)
    arrow(ax, 0.5 + dw/2, 0.758, rx - bw2/2 - 0.01, 0.758)
    ax.text(0.5 + dw/2 + 0.02, 0.765, 'Yes', ha='left', va='bottom',
            fontsize=8, color='#777777', style='italic')
    arrow(ax, rx, 0.758, rx, ys_r[0] + bh/2)

    # Chaotic map → right branch (indices)
    arrow(ax, 0.5 + 0.15, 0.688, rx - bw2/2, 0.688)
    ax.text(0.5 + 0.075, 0.693, 'Indices', ha='center', va='bottom',
            fontsize=7.5, color='#777777', style='italic')

    # ── Output: Recovered Text (left branch bottom) ───────────────────────────
    rbox(ax, lx, 0.056, bw2, bh, 'Recovered Text', fc=C_OUT, fs=10)
    arrow(ax, lx, ys_l[-1] - bh/2, lx, 0.056 + bh/2)

    out_path = os.path.join(SCRIPT_DIR, 'receiver_block_diagram.png')
    plt.savefig(out_path, dpi=220, bbox_inches='tight',
                facecolor='white', pad_inches=0.15)
    plt.close()
    print(f'[✓] Receiver saved     →  {out_path}')


if __name__ == '__main__':
    draw_transmitter()
    draw_receiver()
    print('\nBoth diagrams generated successfully.')
