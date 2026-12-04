"""Show a path on a Mobius strip that avoids its centerline."""

import argparse
from pathlib import Path


OUTPUT = Path(__file__).with_name("diagonal_path.svg")


def build_svg(length, half_width):
    svg_width, svg_height = 1000, 620
    left, top, chart_width, chart_height = 110, 125, 780, 340

    def project(u, v):
        x = left + chart_width * u / length
        y = top + chart_height * (half_width - v) / (2 * half_width)
        return x, y

    start = project(length / 4, half_width / 3)
    seam_right = project(length, half_width / 3)
    seam_left = project(0, -half_width / 3)
    end = project(3 * length / 4, -2 * half_width / 3)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}"
 viewBox="0 0 {svg_width} {svg_height}">
<defs>
  <marker id="arrow" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto">
    <path d="M0,0 L10,4 L0,8 Z" fill="#2563eb"/>
  </marker>
</defs>
<style>
  text {{ font-family: sans-serif; fill: #172033; }}
  .label {{ font-size: 16px; }}
  .small {{ font-size: 14px; }}
  .bold {{ font-weight: 700; }}
</style>
<rect width="100%" height="100%" fill="#f8fafc"/>
<text x="500" y="34" text-anchor="middle" font-size="23" class="bold">
  Đường đi trên dải Möbius — không chạm v = 0
</text>
<text x="500" y="65" text-anchor="middle" class="label">
  Một lần qua mép dán (lẻ): (L, v) ~ (0, -v)
</text>
<rect x="{left}" y="{top}" width="{chart_width}" height="{chart_height}"
 fill="#eff6ff" stroke="#64748b" stroke-width="2"/>
<line x1="{left}" y1="{top + chart_height / 2}" x2="{left + chart_width}" y2="{top + chart_height / 2}"
 stroke="#dc2626" stroke-width="3" stroke-dasharray="9 6"/>
<text x="{left - 15}" y="{top + 5}" text-anchor="end" class="small">v = +w</text>
<text x="{left - 15}" y="{top + chart_height / 2 + 5}" text-anchor="end" class="small" fill="#dc2626">v = 0</text>
<text x="{left - 15}" y="{top + chart_height + 5}" text-anchor="end" class="small">v = -w</text>
<text x="{left}" y="{top + chart_height + 25}" text-anchor="middle" class="small">u = 0</text>
<text x="{left + chart_width}" y="{top + chart_height + 25}" text-anchor="middle" class="small">u = L</text>
<line x1="{start[0]}" y1="{start[1]}" x2="{seam_right[0]}" y2="{seam_right[1]}"
 stroke="#2563eb" stroke-width="5" marker-end="url(#arrow)"/>
<line x1="{seam_left[0]}" y1="{seam_left[1]}" x2="{end[0]}" y2="{end[1]}"
 stroke="#2563eb" stroke-width="5" marker-end="url(#arrow)"/>
<circle cx="{start[0]}" cy="{start[1]}" r="7" fill="#16a34a"/>
<circle cx="{end[0]}" cy="{end[1]}" r="7" fill="#7c3aed"/>
<circle cx="{seam_right[0]}" cy="{seam_right[1]}" r="7" fill="#f59e0b"/>
<circle cx="{seam_left[0]}" cy="{seam_left[1]}" r="7" fill="#f59e0b"/>
<text x="{start[0] - 8}" y="{start[1] - 13}" text-anchor="end" class="label bold">M</text>
<text x="{end[0] + 8}" y="{end[1] + 20}" class="label bold">N</text>
<text x="{seam_right[0] - 8}" y="{seam_right[1] - 13}" text-anchor="end" class="small">(L, w/3)</text>
<text x="{seam_left[0] + 8}" y="{seam_left[1] + 22}" class="small">(0, -w/3)</text>
<text x="500" y="530" text-anchor="middle" class="label bold">
  Hai điểm màu cam được dán với nhau; cả hai đoạn đều nằm hẳn về một phía của v = 0.
</text>
<text x="500" y="565" text-anchor="middle" class="small">
  Xanh lá: M = (L/4, w/3) · Tím: N = (3L/4, -2w/3)
</text>
</svg>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", type=float, default=12, help="L, strip length (default: 12)")
    parser.add_argument("--half-width", type=float, default=3, help="w, half-width (default: 3)")
    args = parser.parse_args()
    if args.length <= 0 or args.half_width <= 0:
        parser.error("L and w must be positive")

    svg = build_svg(args.length, args.half_width)
    OUTPUT.write_text(svg, encoding="utf-8")
    print("Số lần qua mép dán tối thiểu: 1 (lẻ).")
    print("Quy tắc dán: (L, v) ~ (0, -v).")
    print("Phương trình tham số:")
    print("  0 <= t <= 1/2: u = L/4 + (3L/2)t, v = w/3")
    print("  1/2 < t <= 1: u = (3L/2)(t - 1/2), v = -w/3 - (2w/3)(t - 1/2)")
    print(f"Đã tạo hình: {OUTPUT}")


if __name__ == "__main__":
    main()
