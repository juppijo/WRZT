import math

beta = 0.7
alpha_rad = math.asin(beta)
alpha_deg = math.degrees(alpha_rad)
cos_alpha = math.cos(alpha_rad)
gamma = 1.0 / cos_alpha
tan_alpha = math.tan(alpha_rad)

# SVG parameters
width, height = 1100, 760
cx_source, cy_axis = 640, 380  # current source position r_Q(t)
N_rings = 5
dr = 52.0  # radius step per time step c * dt

svg_lines = []
svg_lines.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif">
  <defs>
    <radialGradient id="bgGrad" cx="55%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#060913"/>
    </radialGradient>
    <radialGradient id="sourceGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fbbf24" stop-opacity="1"/>
      <stop offset="45%" stop-color="#f59e0b" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </radialGradient>
    <marker id="arrowX" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#94a3b8"/>
    </marker>
    <marker id="arrowVel" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#f59e0b"/>
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#10b981"/>
    </marker>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#1e293b" stroke-width="0.8"/>
    </pattern>
  </defs>

  <!-- Background & Subtle Grid -->
  <rect width="{width}" height="{height}" fill="url(#bgGrad)"/>
  <rect width="{width}" height="{height}" fill="url(#grid)" opacity="0.55"/>

  <!-- Title Block -->
  <text x="40" y="48" fill="#f8fafc" font-size="22" font-weight="700" letter-spacing="0.4">WRZT: Wellenfronten &amp; Bugwinkel α bei v = 0,7 c</text>
  <text x="40" y="74" fill="#94a3b8" font-size="14">Geometrischer Zusammenhang: sin(α) = v/c = 0,700 · cos(α) = 1/γ = {cos_alpha:.3f} · γ = {gamma:.3f} · α = {alpha_deg:.2f}°</text>
''')

# Motion Axis (x-axis)
svg_lines.append(f'''
  <!-- Bewegungsachse -->
  <line x1="60" y1="{cy_axis}" x2="960" y2="{cy_axis}" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#arrowX)"/>
  <text x="968" y="{cy_axis + 5}" fill="#94a3b8" font-size="14" font-weight="600">x (v · t)</text>
''')

# Draw Concentric Shifted Wavefronts (k = 1..5)
for k in range(N_rings, 0, -1):
    R_k = k * dr
    x_k = cx_source - beta * R_k
    opacity = 0.35 + 0.1 * (N_rings - k)
    stroke_w = 2.2 if k == N_rings else 1.5
    stroke_col = "#38bdf8" if k == N_rings else "#0284c7"
    svg_lines.append(f'''
  <!-- Wellenring k={k} -->
  <circle cx="{x_k:.2f}" cy="{cy_axis}" r="{R_k:.2f}" fill="none" stroke="{stroke_col}" stroke-width="{stroke_w}" opacity="{opacity:.2f}"/>
  <circle cx="{x_k:.2f}" cy="{cy_axis}" r="3.2" fill="#38bdf8" opacity="0.85"/>
''')
    if k in (1, 3, 5):
        svg_lines.append(f'''  <text x="{x_k:.2f}" y="{cy_axis + 20}" fill="#7dd3fc" font-size="11" text-anchor="middle">r<tspan dy="3" font-size="9">{k}</tspan></text>''')

# Highlight Geometry on Outer Ring k = N_rings (k=5)
k_ref = N_rings
R_ref = k_ref * dr
x_emit = cx_source - beta * R_ref
y_perp = R_ref * cos_alpha  # transverse distance r_perp = R * cos(alpha)
px_top = cx_source
py_top = cy_axis - y_perp
py_bot = cy_axis + y_perp

# Shaded Right Triangle (r_emit -> r_Q -> P_alpha)
svg_lines.append(f'''
  <!-- Rechtwinkliges Bugwinkel-Dreieck (k={k_ref}) -->
  <polygon points="{x_emit:.2f},{cy_axis} {cx_source:.2f},{cy_axis} {px_top:.2f},{py_top:.2f}" fill="#f43f5e" fill-opacity="0.14"/>
  <!-- Symmetric lower cone guide -->
  <line x1="{x_emit:.2f}" y1="{cy_axis}" x2="{px_top:.2f}" y2="{py_bot:.2f}" stroke="#f43f5e" stroke-width="1.3" stroke-dasharray="5,5" opacity="0.6"/>
  <line x1="{cx_source:.2f}" y1="{cy_axis}" x2="{px_top:.2f}" y2="{py_bot:.2f}" stroke="#10b981" stroke-width="1.5" stroke-dasharray="4,4" opacity="0.7"/>
''')

# Right-angle symbol at current source r_Q(t)
sq = 14
svg_lines.append(f'''
  <!-- Rechter Winkel bei r_Q(t) -->
  <polyline points="{cx_source - sq},{cy_axis} {cx_source - sq},{cy_axis - sq} {cx_source},{cy_axis - sq}" fill="none" stroke="#94a3b8" stroke-width="1.4"/>
  <circle cx="{cx_source - sq*0.48:.1f}" cy="{cy_axis - sq*0.48:.1f}" r="1.6" fill="#94a3b8"/>
''')

# Triangle Sides:
# 1. Adjacent / Source path v * tau (x_emit -> cx_source)
svg_lines.append(f'''
  <!-- Strecke v * tau (Quellenweg) -->
  <line x1="{x_emit:.2f}" y1="{cy_axis}" x2="{cx_source:.2f}" y2="{cy_axis}" stroke="#f59e0b" stroke-width="3.2"/>
  <text x="{(x_emit + cx_source)/2:.2f}" y="{cy_axis - 10}" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle">v · τ = R · sin(α)</text>
''')

# 2. Transverse leg c * tau * cos(alpha) (cx_source -> P_alpha)
svg_lines.append(f'''
  <!-- Transversale Kathete r_perp = R * cos(alpha) -->
  <line x1="{cx_source:.2f}" y1="{cy_axis}" x2="{px_top:.2f}" y2="{py_top:.2f}" stroke="#10b981" stroke-width="3.2"/>
  <text x="{cx_source + 14}" y="{(cy_axis + py_top)/2 + 4:.2f}" fill="#34d399" font-size="13" font-weight="600">r<tspan dy="3" font-size="10">⊥</tspan><tspan dy="-3"> = c·τ·cos(α) = R/γ</tspan></text>
''')

# 3. Hypotenuse c * tau (x_emit -> P_alpha) - extra thick & prominent
svg_lines.append(f'''
  <!-- Hypotenuse c * tau (Wellenausbreitung) -->
  <line x1="{x_emit:.2f}" y1="{cy_axis}" x2="{px_top:.2f}" y2="{py_top:.2f}" stroke="#f43f5e" stroke-width="4.2" stroke-linecap="round"/>
  <text x="{(x_emit + px_top)/2 - 16:.2f}" y="{(cy_axis + py_top)/2 - 12:.2f}" fill="#fb7185" font-size="14" font-weight="700" text-anchor="end">R = c · τ</text>
''')

# Angle Arc Alpha at Emission Point (x_emit, cy_axis)
# Note: In the triangle (x_emit, cy_axis) -> (cx_source, cy_axis) -> (px_top, py_top),
# the angle at (x_emit, cy_axis) between horizontal (+x) and hypotenuse is (90° - alpha),
# whereas the angle at P_alpha between vertical (r_perp) and hypotenuse is alpha!
# Let's check:
# At x_emit: horizontal length = v*tau = R*sin(alpha), vertical = R*cos(alpha), hypotenuse = R.
# So sin(angle_at_emit) = opposite/hyp = (R*cos(alpha))/R = cos(alpha) => angle_at_emit = 90° - alpha!
# And at P_alpha (top vertex): opposite = v*tau = R*sin(alpha), adjacent = R*cos(alpha) => angle_at_P = alpha!
# Wait: Let's draw BOTH or clearly mark alpha at P_alpha AND show how it tilts the wavefront!
# Let's calculate the exact arc at P_alpha (px_top, py_top):
# From P_alpha, the vertical leg goes straight down (+y, angle = +90° in SVG coords).
# The hypotenuse goes down-left to (x_emit, cy_axis): dx = x_emit - px_top = -v*tau, dy = cy_axis - py_top = +R*cos(alpha).
# Angle in SVG coords = atan2(dy, dx) = pi/2 + alpha_rad.
r_arc = 54.0
x_arc_start = px_top
y_arc_start = py_top + r_arc
x_arc_end = px_top - r_arc * math.sin(alpha_rad)
y_arc_end = py_top + r_arc * math.cos(alpha_rad)

svg_lines.append(f'''
  <!-- Winkelbogen Bugwinkel Alpha bei P_alpha -->
  <path d="M {px_top:.2f},{py_top:.2f} L {x_arc_start:.2f},{y_arc_start:.2f} A {r_arc},{r_arc} 0 0,1 {x_arc_end:.2f},{y_arc_end:.2f} Z" fill="#f43f5e" fill-opacity="0.30"/>
  <path d="M {x_arc_start:.2f},{y_arc_start:.2f} A {r_arc},{r_arc} 0 0,1 {x_arc_end:.2f},{y_arc_end:.2f}" fill="none" stroke="#fda4af" stroke-width="3.2" stroke-linecap="round"/>
  <text x="{px_top - 24:.2f}" y="{py_top + 74:.2f}" fill="#ffe4e6" font-size="16" font-weight="700" text-anchor="middle">α</text>
''')

# Also show the wavefront tangent at P_alpha!
# The circle centered at (x_emit, cy_axis) passes through (px_top, py_top).
# The radius vector from x_emit to P_alpha has angle (-alpha_complement) = -(pi/2 - alpha) from +x.
# The tangent to the wavefront at P_alpha is perpendicular to the radius vector, so it tilts by angle alpha from horizontal!
t_len = 85.0
tx1 = px_top - t_len * math.cos(alpha_rad)
ty1 = py_top - t_len * math.sin(alpha_rad)
tx2 = px_top + t_len * math.cos(alpha_rad)
ty2 = py_top + t_len * math.sin(alpha_rad)

svg_lines.append(f'''
  <!-- Wellenfront-Tangente bei P_alpha (Neigungswinkel Alpha zur Bewegungsrichtung) -->
  <line x1="{tx1:.2f}" y1="{ty1:.2f}" x2="{tx2:.2f}" y2="{ty2:.2f}" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/>
  <line x1="{px_top - 75:.2f}" y1="{py_top:.2f}" x2="{px_top + 75:.2f}" y2="{py_top:.2f}" stroke="#64748b" stroke-width="1.1" stroke-dasharray="2,3"/>
  <text x="{tx2 + 8:.2f}" y="{ty2 + 4:.2f}" fill="#cbd5e1" font-size="11">Wellenfront-Tangente (Neigung α)</text>
''')

# Points & Current Source Marker
svg_lines.append(f'''
  <!-- Punkt P_alpha auf der Wellenfront -->
  <circle cx="{px_top:.2f}" cy="{py_top:.2f}" r="5.5" fill="#f43f5e" stroke="#ffffff" stroke-width="1.5"/>
  <text x="{px_top:.2f}" y="{py_top - 14:.2f}" fill="#fda4af" font-size="13" font-weight="700" text-anchor="middle">P<tspan dy="3" font-size="10">α</tspan></text>

  <!-- Emissionspunkt r_5 -->
  <circle cx="{x_emit:.2f}" cy="{cy_axis}" r="5.5" fill="#38bdf8" stroke="#ffffff" stroke-width="1.5"/>
  <text x="{x_emit - 10:.2f}" y="{cy_axis - 12:.2f}" fill="#7dd3fc" font-size="12" font-weight="600" text-anchor="end">Emissionsort r<tspan dy="3" font-size="9">5</tspan><tspan dy="-3"> (t - τ)</tspan></text>

  <!-- Aktuelle Quellenposition r_Q(t) -->
  <circle cx="{cx_source:.2f}" cy="{cy_axis}" r="22" fill="url(#sourceGlow)"/>
  <circle cx="{cx_source:.2f}" cy="{cy_axis}" r="6.5" fill="#fbbf24" stroke="#ffffff" stroke-width="1.8"/>
  <text x="{cx_source + 12:.2f}" y="{cy_axis + 22:.2f}" fill="#fde68a" font-size="13" font-weight="700">Quelle r<tspan dy="3" font-size="10">Q</tspan><tspan dy="-3">(t)</tspan></text>

  <!-- Geschwindigkeitsvektor v -->
  <line x1="{cx_source + 14:.2f}" y1="{cy_axis - 18:.2f}" x2="{cx_source + 84:.2f}" y2="{cy_axis - 18:.2f}" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowVel)"/>
  <text x="{cx_source + 49:.2f}" y="{cy_axis - 26:.2f}" fill="#fbbf24" font-size="13" font-weight="700" text-anchor="middle">v = 0,7 c</text>
''')

# Wavelength compression / stretching brackets at front and rear
# Front (between ring 1 and ring 2 on +x side):
x_front_1 = (cx_source - beta * dr) + dr
x_front_2 = (cx_source - beta * 2 * dr) + 2 * dr
# Rear (between ring 1 and ring 2 on -x side):
x_rear_1 = (cx_source - beta * dr) - dr
x_rear_2 = (cx_source - beta * 2 * dr) - 2 * dr

svg_lines.append(f'''
  <!-- Doppler-Wellenlängen vorne & hinten -->
  <line x1="{x_front_1:.2f}" y1="{cy_axis + 52}" x2="{x_front_2:.2f}" y2="{cy_axis + 52}" stroke="#38bdf8" stroke-width="2"/>
  <line x1="{x_front_1:.2f}" y1="{cy_axis + 46}" x2="{x_front_1:.2f}" y2="{cy_axis + 58}" stroke="#38bdf8" stroke-width="1.5"/>
  <line x1="{x_front_2:.2f}" y1="{cy_axis + 46}" x2="{x_front_2:.2f}" y2="{cy_axis + 58}" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="{(x_front_1 + x_front_2)/2:.2f}" y="{cy_axis + 74}" fill="#7dd3fc" font-size="11" text-anchor="middle">λ<tspan dy="3" font-size="9">vorne</tspan><tspan dy="-3"> = 0,3 λ</tspan><tspan dy="3" font-size="9">0</tspan></text>

  <line x1="{x_rear_2:.2f}" y1="{cy_axis + 52}" x2="{x_rear_1:.2f}" y2="{cy_axis + 52}" stroke="#38bdf8" stroke-width="2"/>
  <line x1="{x_rear_2:.2f}" y1="{cy_axis + 46}" x2="{x_rear_2:.2f}" y2="{cy_axis + 58}" stroke="#38bdf8" stroke-width="1.5"/>
  <line x1="{x_rear_1:.2f}" y1="{cy_axis + 46}" x2="{x_rear_1:.2f}" y2="{cy_axis + 58}" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="{(x_rear_1 + x_rear_2)/2:.2f}" y="{cy_axis + 74}" fill="#7dd3fc" font-size="11" text-anchor="middle">λ<tspan dy="3" font-size="9">hinten</tspan><tspan dy="-3"> = 1,7 λ</tspan><tspan dy="3" font-size="9">0</tspan></text>
''')

# Info / Formula Card at Bottom Left
svg_lines.append(f'''
  <!-- Formel- & Parameterbox -->
  <rect x="40" y="615" width="1020" height="115" rx="10" fill="#0f172a" stroke="#1e293b" stroke-width="1.5"/>
  
  <text x="64" y="644" fill="#f8fafc" font-size="14" font-weight="700">1. Trigonometrie des Bugwinkels α</text>
  <text x="64" y="668" fill="#cbd5e1" font-size="13">sin(α) = (v · τ) / (c · τ) = v / c = 0,700</text>
  <text x="64" y="690" fill="#cbd5e1" font-size="13">cos(α) = r<tspan dy="3" font-size="10">⊥</tspan><tspan dy="-3"> / R = √(1 - 0,7²) = 0,7141 = 1 / γ</tspan></text>
  <text x="64" y="712" fill="#fda4af" font-size="13" font-weight="600">α = arcsin(0,7) = 44,43°  |  γ = 1,400</text>

  <line x1="420" y1="630" x2="420" y2="715" stroke="#1e293b" stroke-width="1.5"/>

  <text x="444" y="644" fill="#f8fafc" font-size="14" font-weight="700">2. Energie-Impuls-Beziehung (WRZT)</text>
  <text x="444" y="668" fill="#cbd5e1" font-size="13">E = γ · m · c² = (m · c²) / cos(α) = 1,400 · m c²</text>
  <text x="444" y="690" fill="#cbd5e1" font-size="13">p = γ · m · v = m · c · tan(α) = 0,980 · m c</text>
  <text x="444" y="712" fill="#34d399" font-size="13" font-weight="600">E² = (m c²)² + (p c)²  ⇔  1 + tan²(α) = 1 / cos²(α)</text>

  <line x1="810" y1="630" x2="810" y2="715" stroke="#1e293b" stroke-width="1.5"/>

  <text x="832" y="644" fill="#f8fafc" font-size="14" font-weight="700">Legende</text>
  <line x1="832" y1="664" x2="862" y2="664" stroke="#f43f5e" stroke-width="4" stroke-linecap="round"/>
  <text x="872" y="668" fill="#cbd5e1" font-size="12">Hypotenuse R = c · τ &amp; Winkel α</text>
  <line x1="832" y1="686" x2="862" y2="686" stroke="#10b981" stroke-width="3"/>
  <text x="872" y="690" fill="#cbd5e1" font-size="12">Transversal r<tspan dy="3" font-size="9">⊥</tspan><tspan dy="-3"> = R · cos(α)</tspan></text>
  <line x1="832" y1="708" x2="862" y2="708" stroke="#f59e0b" stroke-width="3"/>
  <text x="872" y="712" fill="#cbd5e1" font-size="12">Quellenweg v · τ = R · sin(α)</text>
</svg>
''')

svg_content = "\n".join(svg_lines)
with open("wrzt_bugwinkel_v07c.svg", "w", encoding="utf-8") as f:
    f.write(svg_content)

print("SVG erfolgreich erstellt:", len(svg_content), "Bytes")
