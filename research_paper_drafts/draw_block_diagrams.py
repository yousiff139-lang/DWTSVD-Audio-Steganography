"""
Programmatically draws Transmitter & Receiver block diagrams
using matplotlib shapes, arrows, and text — publication quality.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ─── Color Palette ───
C_DARK   = '#1B2A4A'   # Dark navy (primary boxes)
C_MED    = '#2C5F8A'   # Medium blue (secondary boxes)
C_ACCENT = '#3A7CA5'   # Accent blue (pipelines)
C_GREEN  = '#2E7D32'   # Green (output)
C_ORANGE = '#E65100'   # Orange (decision)
C_PURPLE = '#6A1B9A'   # Purple (chaotic map)
C_LIGHT  = '#E3F2FD'   # Light blue background tint
C_WHITE  = '#FFFFFF'
C_TEXT   = '#FFFFFF'    # White text on dark boxes
C_BTEXT  = '#1B2A4A'   # Dark text on light bg


def draw_box(ax, x, y, w, h, text, color=C_DARK, text_color=C_TEXT, fontsize=8, style='round,pad=0.1', zorder=3):
    """Draw a rounded rectangle with centered text."""
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle=style,
                         facecolor=color, edgecolor='#0D1B2A',
                         linewidth=1.2, zorder=zorder)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, fontweight='bold', color=text_color,
            zorder=zorder+1, wrap=True,
            fontfamily='sans-serif')
    return (x, y)


def draw_diamond(ax, x, y, w, h, text, color=C_ORANGE, fontsize=7):
    """Draw a decision diamond."""
    diamond = plt.Polygon([
        (x, y + h/2),
        (x + w/2, y),
        (x, y - h/2),
        (x - w/2, y)
    ], closed=True, facecolor=color, edgecolor='#0D1B2A',
       linewidth=1.2, zorder=3)
    ax.add_patch(diamond)
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, fontweight='bold', color=C_TEXT,
            zorder=4, fontfamily='sans-serif')


def draw_arrow(ax, x1, y1, x2, y2, label='', color='#37474F', lw=1.5, style='->', fontsize=6.5):
    """Draw an arrow from (x1,y1) to (x2,y2) with optional label."""
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                connectionstyle='arc3,rad=0'),
                zorder=2)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + 0.15, my, label, fontsize=fontsize, color=color,
                ha='left', va='center', fontstyle='italic',
                fontfamily='sans-serif', zorder=5)


def draw_label(ax, x, y, text, fontsize=9, color=C_BTEXT, style='italic'):
    """Draw a standalone text label."""
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, color=color,
            fontstyle=style, fontweight='bold',
            fontfamily='sans-serif', zorder=5)


# ═══════════════════════════════════════════════════════════════
#  FIGURE 1: TRANSMITTER (EMBEDDING) BLOCK DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_transmitter():
    fig, ax = plt.subplots(1, 1, figsize=(12, 14))
    ax.set_xlim(-1, 11)
    ax.set_ylim(-1, 15)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor(C_WHITE)

    # ── Title ──
    ax.text(5, 14.5, 'TRANSMITTER (EMBEDDING SYSTEM)', ha='center', va='center',
            fontsize=14, fontweight='bold', color=C_DARK, fontfamily='sans-serif')
    ax.plot([1, 9], [14.15, 14.15], color=C_DARK, lw=2)

    # ── TOP INPUTS ──
    draw_box(ax, 2.5, 13.3, 2.8, 0.7, 'Cover Audio\n(WAV, 44.1 kHz, 16-bit)', color=C_MED, fontsize=7.5)
    draw_box(ax, 7.5, 13.3, 2.8, 0.7, 'Secret Payload\n(Text / Image / Audio)', color=C_MED, fontsize=7.5)

    # Arrows to key + router
    draw_arrow(ax, 2.5, 12.95, 2.5, 12.15)
    draw_arrow(ax, 7.5, 12.95, 7.5, 12.15)

    # ── SECRET KEY ──
    draw_box(ax, 5, 12.6, 2.5, 0.55, 'User Secret Key', color=C_PURPLE, fontsize=8)
    draw_arrow(ax, 5, 12.32, 5, 11.65, label='SHA-256')

    # ── CHAOTIC MAP ──
    draw_box(ax, 5, 11.3, 3.2, 0.65, 'Chaotic Logistic Map\nx₀ ∈ [0.1, 0.9]  ·  r ∈ [3.9, 4.0]', color=C_PURPLE, fontsize=7)

    # ── PAYLOAD TYPE ROUTER (DIAMOND) ──
    draw_diamond(ax, 5, 10.0, 2.8, 1.2, 'Payload Type\nRouter', fontsize=7.5)

    # Arrows from inputs to router
    draw_arrow(ax, 2.5, 11.8, 3.8, 10.55, color='#546E7A')
    draw_arrow(ax, 7.5, 11.8, 6.2, 10.55, color='#546E7A')

    # ── BRANCH LABELS ──
    draw_label(ax, 2.2, 9.15, 'Text → DWT-SVD Pipeline', fontsize=8.5, color=C_ACCENT)
    draw_label(ax, 7.8, 9.15, 'Media → LSB Pipeline', fontsize=8.5, color='#E65100')

    # Left arrow from diamond
    draw_arrow(ax, 3.6, 10.0, 2.5, 8.75, label='Text', color=C_ACCENT)
    # Right arrow from diamond
    draw_arrow(ax, 6.4, 10.0, 7.5, 8.75, label='Media', color='#E65100')

    # Feed chaotic indices to both branches
    draw_arrow(ax, 3.4, 11.3, 2.5, 8.75, color=C_PURPLE, style='->', lw=1.0)
    draw_arrow(ax, 6.6, 11.3, 7.5, 8.75, color=C_PURPLE, style='->', lw=1.0)

    # ═══════ LEFT BRANCH: DWT-SVD ═══════
    left_x = 2.5
    # Background panel
    panel_l = FancyBboxPatch((0.3, 1.8), 4.4, 7.2,
                              boxstyle='round,pad=0.15',
                              facecolor='#E8F0FE', edgecolor=C_ACCENT,
                              linewidth=1.5, linestyle='--', zorder=1, alpha=0.5)
    ax.add_patch(panel_l)

    steps_left = [
        (8.4, 'RS(50) Error\nCorrection Encoding'),
        (7.4, 'Byte → Bit\nConversion'),
        (6.4, '2-Level Haar\nDWT Decomposition'),
        (5.4, '4×4 Block SVD\n(A = UΣVᵀ)'),
        (4.4, 'QIM Embedding\non σ₁'),
        (3.4, 'Inverse SVD\n→ Inverse DWT'),
        (2.4, 'PCM-16\nReconstruction'),
    ]
    for i, (sy, label) in enumerate(steps_left):
        draw_box(ax, left_x, sy, 2.8, 0.65, label, color=C_DARK, fontsize=7)
        if i > 0:
            draw_arrow(ax, left_x, steps_left[i-1][0] - 0.35, left_x, sy + 0.35)

    # ═══════ RIGHT BRANCH: LSB ═══════
    right_x = 7.5
    panel_r = FancyBboxPatch((5.3, 1.8), 4.4, 7.2,
                              boxstyle='round,pad=0.15',
                              facecolor='#FFF3E0', edgecolor='#E65100',
                              linewidth=1.5, linestyle='--', zorder=1, alpha=0.5)
    ax.add_patch(panel_r)

    steps_right = [
        (8.4, 'Zlib\nCompression'),
        (7.4, 'XOR Encryption\n(SHA-256 Key Stream)'),
        (6.4, '4-Bit LSB Masking\n(S & 0xFFF0)'),
        (5.4, 'Payload Bit\nInjection (S | P₄)'),
        (4.4, 'Forced Stereo\nChannel Duplication'),
        (3.4, 'Magic Byte (0xAB)\n+ Length Header'),
        (2.4, 'PCM-16\nReconstruction'),
    ]
    for i, (sy, label) in enumerate(steps_right):
        draw_box(ax, right_x, sy, 2.8, 0.65, label, color=C_DARK, fontsize=7)
        if i > 0:
            draw_arrow(ax, right_x, steps_right[i-1][0] - 0.35, right_x, sy + 0.35)

    # ── MERGE → OUTPUT ──
    draw_arrow(ax, left_x, 2.05, 5, 1.25)
    draw_arrow(ax, right_x, 2.05, 5, 1.25)
    draw_box(ax, 5, 0.85, 3.5, 0.7, 'Stego Audio Output (WAV)', color=C_GREEN, fontsize=9)

    # Step numbers
    for i, (sy, _) in enumerate(steps_left):
        ax.text(left_x - 1.6, sy, f'L{i+1}', fontsize=6.5, ha='center', va='center',
                color=C_ACCENT, fontweight='bold', fontfamily='sans-serif',
                bbox=dict(boxstyle='round,pad=0.15', facecolor=C_WHITE, edgecolor=C_ACCENT, lw=0.8))
    for i, (sy, _) in enumerate(steps_right):
        ax.text(right_x + 1.6, sy, f'R{i+1}', fontsize=6.5, ha='center', va='center',
                color='#E65100', fontweight='bold', fontfamily='sans-serif',
                bbox=dict(boxstyle='round,pad=0.15', facecolor=C_WHITE, edgecolor='#E65100', lw=0.8))

    out_path = os.path.join(SCRIPT_DIR, 'transmitter_block_diagram.png')
    fig.savefig(out_path, dpi=200, bbox_inches='tight', facecolor=C_WHITE, pad_inches=0.3)
    plt.close(fig)
    print(f"Saved: {out_path}")


# ═══════════════════════════════════════════════════════════════
#  FIGURE 2: RECEIVER (EXTRACTION) BLOCK DIAGRAM
# ═══════════════════════════════════════════════════════════════
def draw_receiver():
    fig, ax = plt.subplots(1, 1, figsize=(12, 14))
    ax.set_xlim(-1, 11)
    ax.set_ylim(-1, 15)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor(C_WHITE)

    # ── Title ──
    ax.text(5, 14.5, 'RECEIVER (EXTRACTION SYSTEM)', ha='center', va='center',
            fontsize=14, fontweight='bold', color=C_DARK, fontfamily='sans-serif')
    ax.plot([1, 9], [14.15, 14.15], color=C_DARK, lw=2)

    # ── TOP INPUTS ──
    draw_box(ax, 3.5, 13.3, 2.8, 0.7, 'Stego Audio\n(WAV)', color=C_MED, fontsize=8)
    draw_box(ax, 7.5, 13.3, 2.5, 0.7, 'User Secret Key', color=C_PURPLE, fontsize=8)

    draw_arrow(ax, 3.5, 12.95, 5, 12.15)
    draw_arrow(ax, 7.5, 12.95, 5, 12.15)

    # ── INITIAL PROBE ──
    draw_box(ax, 5, 11.8, 3.2, 0.55, 'Extract LSBs from\nFirst 10 Samples', color=C_MED, fontsize=7)
    draw_arrow(ax, 5, 11.52, 5, 10.95)

    # ── DECISION DIAMOND ──
    draw_diamond(ax, 5, 10.3, 3.0, 1.2, 'Magic Byte\n0xAB Found?', fontsize=7.5)

    # ── BRANCH LABELS ──
    draw_label(ax, 2.2, 9.0, 'DWT-SVD Extraction', fontsize=8.5, color=C_ACCENT)
    draw_label(ax, 7.8, 9.0, 'LSB Extraction', fontsize=8.5, color='#E65100')

    # Decision arrows
    draw_arrow(ax, 3.5, 10.3, 2.5, 8.6, label='No', color=C_ACCENT)
    draw_arrow(ax, 6.5, 10.3, 7.5, 8.6, label='Yes', color='#E65100')

    # Chaotic key feeds to left branch
    draw_box(ax, 0.6, 6.3, 1.6, 0.55, 'Chaotic Map\nRegeneration', color=C_PURPLE, fontsize=6.5)
    draw_arrow(ax, 7.5, 12.6, 0.6, 6.6, color=C_PURPLE, lw=1.0)
    draw_arrow(ax, 1.4, 6.3, 2.5, 6.3, color=C_PURPLE, lw=1.0)

    # ═══════ LEFT BRANCH: DWT-SVD EXTRACTION ═══════
    left_x = 2.5
    panel_l = FancyBboxPatch((0.3, 1.3), 4.4, 7.6,
                              boxstyle='round,pad=0.15',
                              facecolor='#E8F0FE', edgecolor=C_ACCENT,
                              linewidth=1.5, linestyle='--', zorder=1, alpha=0.5)
    ax.add_patch(panel_l)

    steps_left = [
        (8.2, '2-Level Haar\nDWT Decomposition'),
        (7.2, '4×4 Block SVD\nDecomposition'),
        (6.2, 'QIM Decision\n(σ₁ Distance Check)'),
        (5.2, 'Header Extraction\n(32 Static Blocks)'),
        (4.2, 'Chaotic Index\nDeshuffle'),
        (3.2, 'Bit → Byte\nConversion'),
        (2.2, 'Reed-Solomon\nRS(50) Decoding'),
    ]
    for i, (sy, label) in enumerate(steps_left):
        draw_box(ax, left_x, sy, 2.8, 0.65, label, color=C_DARK, fontsize=7)
        if i > 0:
            draw_arrow(ax, left_x, steps_left[i-1][0] - 0.35, left_x, sy + 0.35)

    # ═══════ RIGHT BRANCH: LSB EXTRACTION ═══════
    right_x = 7.5
    panel_r = FancyBboxPatch((5.3, 1.3), 4.4, 7.6,
                              boxstyle='round,pad=0.15',
                              facecolor='#FFF3E0', edgecolor='#E65100',
                              linewidth=1.5, linestyle='--', zorder=1, alpha=0.5)
    ax.add_patch(panel_r)

    steps_right = [
        (8.2, 'Extract 4 LSBs\nper Sample'),
        (7.2, 'Parse Header\n(Magic + Length)'),
        (6.2, 'Reconstruct\nEncrypted Bytes'),
        (5.2, 'XOR Decryption\n(SHA-256 Key Stream)'),
        (4.2, 'Zlib\nDecompression'),
        (3.2, 'Payload Type\nIdentification'),
        (2.2, 'Recovered Media\n(Image / Audio)'),
    ]
    for i, (sy, label) in enumerate(steps_right):
        clr = C_GREEN if i == len(steps_right) - 1 else C_DARK
        draw_box(ax, right_x, sy, 2.8, 0.65, label, color=clr, fontsize=7)
        if i > 0:
            draw_arrow(ax, right_x, steps_right[i-1][0] - 0.35, right_x, sy + 0.35)

    # ── LEFT OUTPUT ──
    draw_box(ax, left_x, 1.2, 2.8, 0.55, 'Recovered Text', color=C_GREEN, fontsize=8)
    draw_arrow(ax, left_x, 1.85, left_x, 1.5)

    # Step numbers
    for i, (sy, _) in enumerate(steps_left):
        ax.text(left_x - 1.6, sy, f'E{i+1}', fontsize=6.5, ha='center', va='center',
                color=C_ACCENT, fontweight='bold', fontfamily='sans-serif',
                bbox=dict(boxstyle='round,pad=0.15', facecolor=C_WHITE, edgecolor=C_ACCENT, lw=0.8))
    for i, (sy, _) in enumerate(steps_right):
        ax.text(right_x + 1.6, sy, f'D{i+1}', fontsize=6.5, ha='center', va='center',
                color='#E65100', fontweight='bold', fontfamily='sans-serif',
                bbox=dict(boxstyle='round,pad=0.15', facecolor=C_WHITE, edgecolor='#E65100', lw=0.8))

    out_path = os.path.join(SCRIPT_DIR, 'receiver_block_diagram.png')
    fig.savefig(out_path, dpi=200, bbox_inches='tight', facecolor=C_WHITE, pad_inches=0.3)
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == '__main__':
    draw_transmitter()
    draw_receiver()
    print("Both block diagrams generated successfully.")
