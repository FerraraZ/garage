"""Builds the 3D model of the 2023 Land Rover Defender 130 X-Dynamic SE. Run from the repo's folder:

    python3 car-src/land-rover-defender-130-2023/build.py OUT_FOLDER

It writes base.glb and pictures. There is no scan: the shape comes from published sizes and one photo from the side.
App units: 1 = 10 cm, x to the car's left, y up, z forward, 0 at the middle of the front axle on the ground."""
import math, os, sys
sys.path.insert(0, 'car-src/tools')
import model as m  # first: it brings bpy
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

out = sys.argv[1]
os.makedirs(out, exist_ok=True)

BASE, FRONT, REAR = 30.22, 8.37, -45.12            # wheelbase, and where the car ends: the nose and the spare wheel. 535.8 cm in all
RADIUS, TIRE = 4.03, 2.75                          # 275/45R22
paint, dark = m.material('paint', (.024, .024, .027), .15, .25), m.material('dark', (.012, .012, .013), 0, .8)
trim, glass = m.material('trim', (.055, .055, .058), 0, .55), m.material('glass', (.03, .038, .045), .2, .06)
satin, rim = m.material('satin', (.2, .2, .21), .7, .4), m.material('rim', (.075, .075, .08), .7, .3)
steel, tire = m.material('steel', (.16, .16, .165), .9, .35), m.material('tire', (.017, .017, .018), 0, .9)
lamp, red = m.material('lamp', (.8, .83, .86), .3, .12), m.material('red_lens', (.42, .008, .012), 0, .18)
curve = lambda v, table: float(np.interp(v, *zip(*sorted(table))))


def smooth(o, angle=32):
    with bpy.context.temp_override(active_object=o, object=o, selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))
    return o


def loft(name, rings, mat, closed=False):
    """A solid through rings of x, y, z points. `closed`: the last ring joins the first."""
    n, k = len(rings[0]), len(rings)
    faces = [(i * n + j, i * n + (j + 1) % n, (i + 1) % k * n + (j + 1) % n, (i + 1) % k * n + j) for i in range(k - (not closed)) for j in range(n)]
    if not closed:
        faces += [tuple(range(n)), tuple(range((k - 1) * n, k * n))]
    return smooth(m.add(name, [m.at(*p) for r in rings for p in r], faces, mat))


def box(name, x, y, z, mat, edge=0):
    o = loft(name, [[(x[0], y[0], c), (x[1], y[0], c), (x[1], y[1], c), (x[0], y[1], c)] for c in z], mat)
    if edge:
        b = o.modifiers.new('edge', 'BEVEL')
        b.width, b.segments = edge, 3
        apply(o)
    return smooth(o)


def apply(o):
    with bpy.context.temp_override(active_object=o, object=o, selected_objects=[o]):
        for b in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=b.name)


def join(name, parts):
    with bpy.context.temp_override(active_object=parts[0], object=parts[0], selected_objects=parts, selected_editable_objects=parts):
        bpy.ops.object.join()
    parts[0].name = parts[0].data.name = name
    return parts[0]


def boolean(o, tools, how='DIFFERENCE'):
    for t in tools:
        b = o.modifiers.new('cut', 'BOOLEAN')
        b.object, b.operation, b.solver, b.material_mode = t, how, 'EXACT', 'TRANSFER'
        apply(o)
        bpy.data.objects.remove(t)
    return smooth(o)


def prism(outline, x0, x1):
    """A shape drawn on the side of the car as (z, y), pushed from x0 to x1."""
    return loft('tool', [[(x, y, z) for z, y in outline] for x in (x0, x1)], dark)


def twin(o):
    """The right side's copy of a part on the left, as NAME_r."""
    me = o.data.copy()
    for v in me.vertices:
        v.co.x = -v.co.x
    me.flip_normals()
    r = bpy.data.objects.new(o.name + '_r', me)
    bpy.context.scene.collection.objects.link(r)
    return r


def shell(name, plan, levels, line, crown, mat, caps=14):
    """Walls that follow a line seen from above, level by level, closed by a crowned top.
    plan(level) gives (x, z) from the middle of the rear round the left side to the middle of the nose. line(z): height of the walls' top edge. crown(z): height of the top in the middle of the car."""
    first, last, rings = levels[0], levels[-1], []
    top = plan(last)
    for h in levels:
        rings.append([(x, first + (h - first) * (line(t[1]) - first) / (last - first) if h > first else h, z) for (x, z), t in zip(plan(h), top)])
    for s in np.linspace(1, 0, caps + 1)[1:]:
        rings.append([(x * s, line(z) + (crown(z) - line(z)) * (1 - s ** 2.6), z) for x, z in top])
    full = [r + [(-x, y, z) for x, y, z in r[-2:0:-1]] for r in rings]
    n = len(full[0])
    faces = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(full) - 1) for j in range(n)] + [tuple(range(n))]
    return smooth(m.add(name, [m.at(*p) for r in full for p in r], faces, mat))


def rounded(half, back, front, bow_back, bow_front, r_back, r_front, sides):
    """Half of a box seen from above with round corners, and with a front and a back that bow out by the given amount."""
    p = [(x, back + bow_back * (x / half) ** 2) for x in np.linspace(0, half - r_back, 9)]
    p += [(half - r_back + r_back * math.sin(a), back + bow_back + r_back - r_back * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)[1:]]
    p += [(half, z) for z in np.linspace(back + bow_back + r_back, front - bow_front - r_front, sides)[1:-1]]
    p += [(half - r_front + r_front * math.cos(a), front - bow_front - r_front + r_front * math.sin(a)) for a in np.linspace(0, math.pi / 2, 13)]
    return p + [(x, front - bow_front * (x / half) ** 2) for x in np.linspace(half - r_front, 0, 12)[1:]]


# ---- lower body: from the sills up to the bottom of the windows, with the hood
HALF = [(3.4, 9.2), (4, 9.5), (5, 9.6), (8, 9.66), (10.6, 9.7), (11.3, 9.68), (11.7, 9.55), (12.2, 9.5), (12.9, 9.44)]
NOSE = [(3.4, 7.5), (4.2, 8), (5.2, 8.4), (7, FRONT), (9, 8.3), (10.4, 8.2), (11.6, 7.95), (12.4, 7.6), (12.9, 7.25)]
TAIL = [(3.4, -40.6), (5, -41.1), (12.9, -41.15)]
EDGE = [(-6, 12.9), (-4.6, 12.35), (-3, 12.12), (1, 11.95), (4, 11.6), (6, 11.05), (7.3, 10.55)]     # where the sides turn into the hood
HOOD = [(-7, 12.91), (-5.4, 12.95), (-4.4, 12.95), (-2, 12.85), (2, 12.55), (4, 12.25), (5.6, 11.75), (6.6, 11.2), (7.3, 10.75)]
low = shell('body', lambda h: rounded(curve(h, HALF), curve(h, TAIL), curve(h, NOSE), .15, .55, .75, 2.1, 90),
            [3.4, 3.7, 4.2, 5, 6, 7, 8, 9, 10, 10.6, 11, 11.3, 11.5, 11.7, 11.95, 12.2, 12.55, 12.9], lambda z: curve(z, EDGE), lambda z: curve(z, HOOD), paint)

# ---- upper body: pillars and roof. The windshield is its sloping front
SCREEN = [(12.4, -4.05), (12.9, -4.75), (17.7, -11.05), (18.3, -12)]                                 # in the middle of the car
ROOF = [(-11.5, 18.05), (-13, 18.65), (-16, 19.05), (-22, 19.3), (-34, 19.3), (-39, 19.05), (-41, 18.75)]
upper = shell('cab', lambda h: rounded(curve(h, [(12.4, 9.36), (12.9, 9.3), (17.5, 8.55), (18.3, 8.3)]), curve(h, [(12.4, -41), (18.3, -40.75)]), curve(h, SCREEN), .15, 1.1, .7, 1.1, 70),
              [12.4, 12.9, 13.6, 14.3, 15, 15.7, 16.4, 17.1, 17.7, 18.05, 18.3], lambda z: curve(z, ROOF) - curve(z, [(-12, .06), (-13.2, .3), (-15, .6), (-18, .75)]), lambda z: curve(z, ROOF), paint)

# ---- openings and gaps
ARCH = [(4.62 * math.cos(a), 4.05 + 4.55 * math.sin(a)) for a in np.linspace(math.radians(-12), math.radians(192), 41)]
groove = lambda pts, s: [prism([(a[0] - dz, a[1] - dy), (b[0] - dz, b[1] - dy), (b[0] + dz, b[1] + dy), (a[0] + dz, a[1] + dy)], s * 9.12, s * 11)
                         for a, b in zip(pts, pts[1:]) for l in [math.hypot(b[0] - a[0], b[1] - a[1])] for dz, dy in [(-(b[1] - a[1]) / l * .045, (b[0] - a[0]) / l * .045)]]
tools = []
for s in (1, -1):
    for z in (0, -BASE):
        tools.append(prism([(a + z, b) for a, b in ARCH] + [(z - 4.5, 2), (z + 4.5, 2)], s * 6.6, s * 11))
    tools += groove([(-6.8, 5.4), (-6.8, 12.95)], s) + groove([(-18.1, 5.4), (-18.1, 12.95)], s)     # front door
    tools += groove([(-25.3, 5.4), (-25.3, 6.6), (-26, 8.6), (-29.05, 11.2), (-29.05, 12.95)], s)      # the rear door ends above the wheel
    tools += groove([(-25.3, 5.4), (-6.8, 5.4)], s)
    tools.append(box('tool', (s * 8.05 - .04, s * 8.05 + .04), (5.6, 14), (-42, -40.95), dark))       # tailgate
tools.append(box('tool', (-8.05, 8.05), (5.56, 5.64), (-42, -40.95), dark))
boolean(low, tools)
# the hood is a part of its own
hood_plan = [(8.45, -4.35), (8.45, 3.4), (8.35, 4.4), (8.05, 5.3), (7.5, 6), (6.6, 6.5), (5, 6.85), (3, 7.02), (0, 7.1)]
hood_tool = lambda grow, y: loft('tool', [[(x + (grow if x > 0 else -grow), h, z + (grow if z > 0 else -grow)) for x, z in hood_plan + [(-a, b) for a, b in hood_plan[-2::-1]]] for h in (y, 14)], dark)
hood = low.copy()
hood.data = low.data.copy()
hood.name = hood.data.name = 'hood'
bpy.context.scene.collection.objects.link(hood)
boolean(hood, [hood_tool(0, 10)], 'INTERSECT')
boolean(low, [hood_tool(.05, 9.95)])
door_tools = []
for s in (1, -1):
    door_tools += groove([(-18.1, 12.3), (-18.1, 17.75)], s) + groove([(-29.05, 12.3), (-29.05, 17.75)], s) + groove([(-29.05, 17.75), (-13.1, 17.75)], s)
for t in door_tools:                                                                             # the pillars lean in, so these reach deeper
    for v in t.data.vertices:
        v.co.x = math.copysign(8.35 + (17.75 - v.co.z) * .15, v.co.x) if abs(v.co.x) < 10 else v.co.x
boolean(upper, door_tools)


# ---- thin parts that lie on the body: glass, lamps and trim
def tree():
    v, f = [], []
    for o in (low, upper, hood):
        n = len(v)
        v += [p.co.copy() for p in o.data.vertices]
        f += [[n + i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(v, f)


skin = tree()


def lay(name, grid, aim, mat, up=.03):
    """A thin plate on the skin. grid: rows of (u, v), aim(u, v): a point outside and the direction to the skin, in app units."""
    outer, inner = [], []
    for u, v in [p for r in grid for p in r]:
        o, d = aim(u, v)
        o, d = m.at(*o), m.at(*d).normalized()
        hit = skin.ray_cast(o, d)
        if not hit[0]:
            raise SystemExit(f'STOPPED: {name} misses the body at {u}, {v}')
        outer.append(hit[0] - d * up)
        inner.append(hit[0] + d * .12)
    r, c = len(grid), len(grid[0])
    n, i = r * c, lambda a, b: a * c + b
    f = [q for a in range(r - 1) for b in range(c - 1) for q in ((i(a, b), i(a, b + 1), i(a + 1, b + 1), i(a + 1, b)), (n + i(a, b), n + i(a + 1, b), n + i(a + 1, b + 1), n + i(a, b + 1)))]
    rim_ = [i(0, b) for b in range(c)] + [i(a, c - 1) for a in range(1, r)] + [i(r - 1, b) for b in range(c - 2, -1, -1)] + [i(a, 0) for a in range(r - 2, 0, -1)]
    f += [(a, n + a, n + b, b) for a, b in zip(rim_, rim_[1:] + rim_[:1])]
    return smooth(m.add(name, outer + inner, f, mat))


def quad(a, b, c, d, nu=12, nv=8):
    """Rows between four corners: a to b along the bottom, d to c along the top."""
    a, b, c, d = map(np.array, (a, b, c, d))
    return [[tuple((a + (b - a) * u) * (1 - v) + (d + (c - d) * u) * v) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, 1, nv)]


def disc(u, v, ru, rv, k=28, flat=9):
    """A round plate, as rings. `flat` cuts its top off."""
    return [[(u + ru * r * math.cos(a), min(v + rv * r * math.sin(a), v + flat * r)) for a in np.linspace(0, 2 * math.pi, k)] for r in (.02, .5, 1)]


side = lambda z, y: ((14, y, z), (-1, 0, 0))                    # from the left
back = lambda x, y: ((x, y, -50), (0, 0, 1))                    # from behind
round_nose = lambda a, y: ((14 * math.sin(math.radians(a)), y, 2 + 14 * math.cos(math.radians(a))), (-math.sin(math.radians(a)), 0, -math.cos(math.radians(a))))
round_tail = lambda a, y: ((14 * math.sin(math.radians(a)), y, -35 - 14 * math.cos(math.radians(a))), (-math.sin(math.radians(a)), 0, math.cos(math.radians(a))))
screen = lambda x, y: ((x, y + 6, curve(y, SCREEN) + 6), (0, -1, -1))

lay('windshield', quad((-8, 13.05), (8, 13.05), (7.45, 17.55), (-7.45, 17.55), 30, 14), lambda x, y: ((x, y, 4), (0, 0, -1)), glass)
twins = [
    lay('front_door_glass', quad((-17.95, 13.1), (-9.1, 13.1), (-13, 17.5), (-17.95, 17.5)), side, glass),
    join('rear_door_glass', [lay('g', quad((-24.95, 13.1), (-18.3, 13.1), (-18.3, 17.5), (-24.95, 17.5)), side, glass), lay('g', quad((-28.85, 13.1), (-25.15, 13.1), (-25.15, 17.5), (-28.85, 17.5)), side, glass)]),
    lay('rear_side_glass', quad((-40, 13.1), (-29.3, 13.1), (-29.3, 17.5), (-39.85, 17.5)), side, glass),
    lay('side_vent', quad((-6.55, 8), (-5.3, 8), (-5.3, 11.1), (-6.55, 11.1), 5, 5), side, trim, .06),
]
lay('rear_window', quad((-7.2, 13.2), (7.2, 13.2), (6.8, 17.2), (-6.8, 17.2)), back, glass)

# ---- wheel arch trims: the square shoulders over the wheels
def flare(z0):
    n, rings = 41, []
    for k, a in enumerate(np.linspace(math.radians(-10), math.radians(190), n)):
        c, s = math.cos(a), math.sin(a)
        q = 1 / (abs(c / 5.75) ** 3.2 + abs(s / 6.35) ** 3.2) ** (1 / 3.2)                          # a square with very round corners
        i, o = (4.55 * c, 4.05 + 4.48 * s), (q * c, 4.05 + q * s)
        at = lambda t: (i[0] + (o[0] - i[0]) * t + z0, i[1] + (o[1] - i[1]) * t)
        wrap = max(0, at(1)[0] - 4.6)                                                              # follows the corner of the nose
        rings.append([(x - wrap ** 2 * .22 * t, at(t)[1], at(t)[0]) for t, x in ((0, 8.9), (0, 9.86), (.12, 9.98), (.6, 9.95), (.85, 9.84), (1, 9.62), (1, 8.9))])
    return loft('arch', rings, paint)


for name, z in (('arch_front', 0), ('arch_rear', -BASE)):
    o = flare(z)
    o.name = o.data.name = name
    twins.append(o)

# ---- sides
def rail():
    """Follows the edge of the roof."""
    rings = []
    for z in np.linspace(-37, -16.5, 30):
        y = skin.ray_cast(m.at(7.2, 30, z), (0, 0, -1))[0].z
        h = min(.28, .05 + min(z + 37, -16.5 - z) * .3)
        rings.append([(7.05, y - .15, z), (7.35, y - .15, z), (7.3, y + h, z), (7.1, y + h, z)])
    return loft('roof_rail', rings, trim)


twins += [
    box('sill', (8.7, 9.72), (3.3, 5.05), (-25.35, -4.85), trim, .12),
    box('side_molding', (9.6, 9.86), (4.55, 4.95), (-24.6, -6), satin, .05),
    join('mirror', [box('a', (9.2, 10.1), (12.35, 12.75), (-10.6, -9.9), dark, .08), box('b', (9.55, 10.52), (12.5, 14.3), (-11.1, -9.85), paint, .35), box('c', (9.65, 10.42), (12.7, 14.1), (-11.16, -11), glass, .02)]),
    join('door_handles', [q for z in (-17.4, -27.6) for q in (box('a', (9.5, 9.86), (10.75, 11.05), (z, z + 2.4), paint, .1), lay('b', quad((z + .3, 10.35), (z + 2, 10.35), (z + 2, 10.8), (z + .3, 10.8), 4, 3), side, dark, .015))]),
    rail(),
]

# ---- nose
join('grille', [lay('a', quad((-43, 8.75), (43, 8.75), (43, 10.05), (-43, 10.05), 40, 5), round_nose, dark, .04)]
     + [lay('a', quad((-26, y), (26, y), (26, y + .17), (-26, y + .17), 24, 3), round_nose, trim, .14) for y in (8.95, 9.32, 9.69)])
twins += [
    join('headlight', [lay('a', quad((43.5, 8.5), (69, 8.5), (69, 10.15), (43.5, 10.15), 12, 5), round_nose, dark, .06), lay('b', disc(59.5, 9.3, 5.6, .78, flat=.58), round_nose, satin, .1), lay('c', disc(59.5, 9.3, 4.5, .63, flat=.45), round_nose, lamp, .16)]
         + [lay('d', quad((48, y), (51.4, y), (51.4, y + .5), (48, y + .5), 3, 3), round_nose, lamp, .1) for y in (8.72, 9.42)]),
    join('front_vent', [lay('a', quad((48, 5), (62, 5), (62, 7), (48, 7), 8, 6), round_nose, dark, .03)] + [lay('b', quad((49, y), (61, y), (61, y + .14), (49, y + .14), 8, 3), round_nose, satin if y == 5.3 else trim, .09) for y in (5.3, 5.85, 6.4)]),
]
join('front_bumper', [lay('a', quad((-40, 4.75), (40, 4.75), (40, 6.35), (-40, 6.35), 36, 5), round_nose, dark, .03)] + [lay('b', quad((-38, y), (38, y), (38, y + .15), (-38, y + .15), 32, 3), round_nose, trim, .1) for y in (5.15, 5.75)]
     + [box('c', (-4.6, 4.6), (3.05, 4.55), (6.2, 8.0), satin, .25)])

# ---- tail
rear_lamp = []
for y in (9.2, 10.75):
    rear_lamp += [lay('a', quad((52.5, y), (64, y), (64, y + 1.2), (52.5, y + 1.2), 8, 5), round_tail, red, .1), lay('b', quad((56, y + .35), (60.5, y + .35), (60.5, y + .85), (56, y + .85), 4, 3), round_tail, lamp, .13)]
twins.append(join('taillight', [lay('c', quad((51.5, 8.9), (65, 8.9), (65, 12.2), (51.5, 12.2), 10, 8), round_tail, dark, .04)] + rear_lamp))
join('rear_bumper', [box('a', (-9.05, 9.05), (4.1, 5.3), (-41.6, -39.8), paint, .4), box('b', (-6.6, 6.6), (3.2, 4.3), (-41.4, -39.4), trim, .2)])
box('tailgate_handle', (5.9, 7.7), (9.9, 10.4), (-41.4, -40.95), trim, .1)                          # the tailgate opens at its left edge
box('tailgate_hinges', (-8.6, -7.5), (8.2, 8.8), (-41.45, -40.95), trim, .1)
loft('antenna', [[(x * w, y, z) for x, y, z in ((.32, 19.05, f), (.12, 19.05 + h, f - .1), (-.12, 19.05 + h, f - .1), (-.32, 19.05, f))] for f, w, h in ((-36.1, .4, .2), (-36.9, 1, .5), (-37.7, 1, .65), (-38, .8, .62))], paint)

# ---- wheels
spin = lambda r, a: (r * math.sin(a), r * math.cos(a))


def ring_solid(shape, mat, k=64):
    """A shape drawn as (radius, outward), turned around the middle of the wheel."""
    return loft('w', [[(u, *spin(r, 2 * math.pi * i / k)) for r, u in shape] for i in range(k)], mat, True)


def wheel_parts():
    """Tire, then rim, with the middle of the outside of the wheel at 0, 0, 0."""
    R, W = RADIUS, TIRE
    rubber = ring_solid([(2.82, -.12), (3.1, -.02), (3.6, 0), (3.88, -.1), (R, -.35), (R, -.7), (R - .07, -.72), (R - .07, -.8), (R, -.82), (R, -W + .82), (R - .07, -W + .8), (R - .07, -W + .72), (R, -W + .7), (R, -W + .35), (3.88, -W + .1), (3.6, -W), (2.82, -W + .12)], tire)
    metal = [ring_solid([(2.62, -.3), (2.72, -.1), (2.86, -.08), (2.88, -.2), (2.84, -W + .1), (2.7, -W + .1), (2.66, -W + .3), (2.6, -.7)], rim),
             ring_solid([(.02, -.22), (.32, -.2), (.4, -.3), (.78, -.34), (.85, -.5), (.85, -1.1), (.02, -1.1)], rim)]
    for i in range(7):                                                                         # seven spokes, as in the photo
        a, rings = 2 * math.pi * i / 7, []
        for r, half, u in ((.6, .24, -.36), (1.2, .27, -.33), (2.1, .37, -.24), (2.74, .47, -.14)):
            rings.append([(u + du, r * math.cos(a) - side_ * math.sin(a), r * math.sin(a) + side_ * math.cos(a)) for side_, du in ((-half, -.09), (-half + .07, 0), (half - .07, 0), (half, -.09), (half * .8, -.5), (-half * .8, -.5))])
        metal.append(loft('w', rings, rim))
    metal += [ring_solid([(.8, -1.05), (1.95, -1.05), (1.95, -1.4), (.8, -1.4)], steel)]                # brake disc
    return rubber, join('w', metal)


def place(o, name, spot):
    o.name = o.data.name = name
    o.data.transform(__import__('mathutils').Matrix.Translation(m.at(*spot)))
    return o


for name, z, track in (('wheel_front', 0, 17.07), ('wheel_rear', -BASE, 17.02)):
    rubber, metal = wheel_parts()
    spot = (track / 2 + TIRE / 2, RADIUS, z)
    twins += [place(rubber, name, spot), place(metal, name + '_rim', spot)]
spare = wheel_parts()
for o, name in zip(spare, ('spare_wheel', 'spare_wheel_rim')):
    for v in o.data.vertices:                                                                  # turned to face the rear
        x, y, z = v.co.x, v.co.z, -v.co.y
        v.co = m.at(z, y, -x)
    place(o, name, (0, 11.55, REAR))
box('spare_carrier', (-1.3, 1.3), (10.2, 12.9), (REAR + 1.1, -40.95), dark, .1)

# ---- underneath: an outline only
under = [box('a', (-6.5, 6.5), (2.75, 4.2), (-39, 5.6), dark, .2)]
for z in (0, -BASE):
    under.append(loft('a', [[(x, RADIUS + .35 * math.sin(a), z + .35 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)[:-1]] for x in (-7.8, 7.8)], dark))
join('underbody', under)

for o in twins:
    twin(o)
views = {'side': ((90, 9, -18.3), (0, 9, -18.3)), 'front': ((26, 14, 34), (0, 8.5, -14)), 'rear': ((30, 17, -72), (0, 8.5, -20)), 'nose': ((7, 10, 34), (0, 8, 0))}
if '--no-pictures' not in sys.argv:
    for name, (eye, look) in views.items():
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(1400, 800))
m.export(f'{out}/base.glb')
