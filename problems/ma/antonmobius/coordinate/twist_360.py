"""Generate a dependency-free SVG model of a strip with one full twist."""

import math
from pathlib import Path


RADIUS = 3.0
HALF_WIDTH = 1.0
THETA_STEPS = 72
WIDTH_STEPS = 12
OUTPUT = Path(__file__).with_name("twist_360.svg")


def point(theta, v, center_x, center_y):
    """Map strip coordinates to an isometric SVG projection."""
    x = (RADIUS + v * math.cos(theta)) * math.cos(theta)
    y = (RADIUS + v * math.cos(theta)) * math.sin(theta)
    z = v * math.sin(theta)
    return center_x + 25 * (x - y), center_y + 15 * (x + y) - 30 * z


def surface_polygons(center_x, center_y, v_min, v_max, color):
    polygons = []
    for i in range(THETA_STEPS):
        theta0 = 2 * math.pi * i / THETA_STEPS
        theta1 = 2 * math.pi * (i + 1) / THETA_STEPS
        for j in range(WIDTH_STEPS):
            v0 = v_min + (v_max - v_min) * j / WIDTH_STEPS
            v1 = v_min + (v_max - v_min) * (j + 1) / WIDTH_STEPS
            corners = [
                (theta0, v0),
                (theta1, v0),
                (theta1, v1),
                (theta0, v1),
            ]
            projected = [point(t, v, center_x, center_y) for t, v in corners]
            depth = sum(x + y for x, y in projected) / len(projected)
            points = " ".join(f"{x:.1f},{y:.1f}" for x, y in projected)
            polygons.append(
                (depth, f'<polygon points="{points}" fill="{color}" '
                 'stroke="#ffffff" stroke-opacity="0.55" stroke-width="0.6"/>')
            )
    return [polygon for _, polygon in sorted(polygons)]


def path_for_v(center_x, center_y, v):
    points = [
        point(2 * math.pi * i / 180, v, center_x, center_y)
        for i in range(181)
    ]
    return " ".join(
        ("M" if i == 0 else "L") + f" {x:.1f} {y:.1f}"
        for i, (x, y) in enumerate(points)
    )


def panel(center_x, title, v_min, v_max, color, show_center=False):
    center_y = 250
    content = [
        f'<text x="{center_x}" y="42" class="title" text-anchor="middle">{title}</text>'
    ]
    content.extend(surface_polygons(center_x, center_y, v_min, v_max, color))
    if show_center:
        content.append(
            f'<path d="{path_for_v(center_x, center_y, 0)}" fill="none" '
            'stroke="#dc2626" stroke-width="4"/>'
        )
    return "\n".join(content)


def main():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="480"
 viewBox="0 0 1200 480">
<style>
  text {{ font-family: sans-serif; fill: #172033; }}
  .title {{ font-size: 19px; font-weight: 700; }}
  .note {{ font-size: 15px; }}
</style>
<rect width="1200" height="480" fill="#f8fafc"/>
<text x="600" y="24" text-anchor="middle" class="note">
  Một vòng xoắn 360°: (L, v) ~ (0, v) — đường giữa không đổi mặt
</text>
{panel(200, "Dải nguyên — vạch đỏ ở v = 0", -HALF_WIDTH, HALF_WIDTH, "#72b7df", True)}
{panel(600, "Sau khi cắt — nửa v dương", 0, HALF_WIDTH, "#f5b942")}
{panel(1000, "Sau khi cắt — nửa v âm", -HALF_WIDTH, 0, "#88c98b")}
<text x="600" y="440" text-anchor="middle" class="note">
  Không bước qua v = 0: hai miền liên thông riêng; cắt theo v = 0 thu được 2 dải.
</text>
</svg>
"""
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"Đã tạo mô phỏng: {OUTPUT}")


if __name__ == "__main__":
    main()
