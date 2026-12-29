"""Builds the 3D model of the 2023 Land Rover Defender 130 X-Dynamic SE. Run from the repo's folder:

    python3 car-src/land-rover-defender-130-2023/build.py OUT_FOLDER

It writes base.glb and pictures. There is no scan: the shape comes from published sizes, two photos of the owner's car from the front and five of other cars like it.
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
RADIUS, TIRE = 4.07, 2.55                          # 255/60R20
paint, dark = m.material('paint', (.024, .024, .027), .15, .25), m.material('dark', (.012, .012, .013), 0, .8)
trim, glass = m.material('trim', (.05, .051, .053), 0, .65), m.material('glass', (.03, .038, .045), .2, .06)
satin, rim = m.material('satin', (.2, .2, .21), .7, .4), m.material('rim', (.035, .035, .038), .5, .25)
steel, tire = m.material('steel', (.16, .16, .165), .9, .35), m.material('tire', (.017, .017, .018), 0, .9)
lamp, red = m.material('lamp', (.8, .83, .86), .3, .12), m.material('red_lens', (.42, .008, .012), 0, .18)
amber, clear, lens = m.material('amber_lens', (.85, .24, .01), 0, .25), m.material('clear_glass', (.09, .11, .12), .2, .06), m.material('lens', (.22, .23, .24), .5, .12)
curve = lambda v, table: float(np.interp(v, *zip(*sorted(table))))


def smooth(o, angle=35):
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
NOSE = [(3.4, 7.1), (4.2, 7.55), (5.2, 7.8), (7, 7.88), (9, 7.88), (10.4, 7.75), (11.6, 7.5), (12.4, 7.2), (12.9, 6.9)]     # beside the bumper, which stands out from it
TAIL = [(3.4, -40.6), (5, -41.1), (12.9, -41.15)]
EDGE = [(-6, 12.9), (-4.6, 12.35), (-3, 12.12), (1, 11.95), (4, 11.6), (5.6, 11.05), (6.6, 10.75), (6.9, 10.7)]     # where the sides turn into the hood
HOOD = [(-7, 12.91), (-5.4, 12.95), (-4.4, 12.95), (-2, 12.85), (2, 12.55), (4, 12.2), (5.4, 11.7), (6.3, 11.2), (6.9, 10.72)]
low = shell('body', lambda h: rounded(curve(h, HALF), curve(h, TAIL), curve(h, NOSE), .15, .55, .75, 2.1, 90),
            [3.4, 3.7, 4.2, 5, 6, 7, 8, 9, 10, 10.6, 11, 11.3, 11.5, 11.7, 11.95, 12.2, 12.55, 12.9], lambda z: curve(z, EDGE), lambda z: curve(z, HOOD), paint)

# the middle of the front bumper stands out from the nose
BUMPER = [(3.75, 7.3), (4.1, 7.75), (4.7, 8.1), (5.4, 8.28), (6.4, 8.35), (7.4, FRONT), (8.3, 8.34), (8.65, 8.2), (8.9, 7.9)]
bumper = shell('front_bumper', lambda h: rounded(curve(h, [(3.75, 5.5), (8.3, 5.4), (8.9, 5.2)]), 4.5, curve(h, BUMPER), .01, .3, .3, .5, 8), [h for h, _ in BUMPER], lambda z: 8.9, lambda z: 8.92, paint)

ARCH = [(4.62 * math.cos(a), 4.05 + 4.55 * math.sin(a)) for a in np.linspace(math.radians(-12), math.radians(192), 41)]
# the rear bumper goes round the corners to the wheels
STEP = [(3.7, -40.9), (4, -41.3), (4.8, -41.6), (5.8, -41.65), (6.2, -41.6), (6.4, -41.4)]
step = shell('rear_bumper', lambda h: rounded(curve(h, [(3.7, 9.45), (4.2, 9.72), (6.1, 9.78), (6.4, 9.7)]), curve(h, STEP), -BASE - 4.4, .12, .01, .8, .1, 24), [h for h, _ in STEP], lambda z: 6.4, lambda z: 6.42, paint)
boolean(step, [prism([(a - BASE, b) for a, b in ARCH] + [(-BASE - 4.5, 2), (-BASE + 4.5, 2)], s * 6.6, s * 11) for s in (1, -1)])

# ---- upper body: pillars and roof. The windshield is its sloping front
SCREEN = [(12.4, -4.05), (12.9, -4.75), (17.7, -11.05), (18.3, -12)]                                 # in the middle of the car
ROOF = [(-11.5, 18.05), (-13, 18.65), (-16, 19.05), (-22, 19.3), (-34, 19.3), (-39, 19.05), (-41, 18.75)]
upper = shell('cab', lambda h: rounded(curve(h, [(12.4, 9.36), (12.9, 9.3), (17.5, 8.55), (18.3, 8.3)]), curve(h, [(12.4, -41), (18.3, -40.75)]), curve(h, SCREEN), .15, 1.1, .7, 1.1, 70),
              [12.4, 12.9, 13.6, 14.3, 15, 15.7, 16.4, 17.1, 17.7, 18.05, 18.3], lambda z: curve(z, ROOF) - curve(z, [(-12.1, 0), (-13.2, .25), (-15, .6), (-18, .75)]), lambda z: curve(z, ROOF), paint)

# ---- openings and gaps
groove = lambda pts, s: [prism([(a[0] - dz, a[1] - dy), (b[0] - dz, b[1] - dy), (b[0] + dz, b[1] + dy), (a[0] + dz, a[1] + dy)], s * 9.12, s * 11)
                         for a, b in zip(pts, pts[1:]) for l in [math.hypot(b[0] - a[0], b[1] - a[1])] for dz, dy in [(-(b[1] - a[1]) / l * .045, (b[0] - a[0]) / l * .045)]]
tools = []
for s in (1, -1):
    for z in (0, -BASE):
        tools.append(prism([(a + z, b) for a, b in ARCH] + [(z - 4.5, 2), (z + 4.5, 2)], s * 6.6, s * 11))
    tools += groove([(-6.8, 5.4), (-6.8, 12.95)], s) + groove([(-18.1, 5.4), (-18.1, 12.95)], s)     # front door
    tools += groove([(-25.3, 5.4), (-25.3, 6.6), (-26, 8.6), (-29.05, 11.2), (-29.05, 12.95)], s)      # the rear door ends above the wheel
    tools += groove([(-25.3, 5.4), (-6.8, 5.4)], s)
    tools.append(box('tool', (s * 7.6 - .04, s * 7.6 + .04), (6.4, 14), (-42, -40.95), dark))       # tailgate
tools.append(box('tool', (-7.6, 7.6), (6.4, 6.48), (-42, -40.95), dark))
boolean(low, tools)
# the hood is a part of its own
hood_plan = [(8.45, -4.35), (8.45, 3), (8.35, 4), (8.05, 4.9), (7.5, 5.6), (6.6, 6.15), (5, 6.5), (3, 6.68), (0, 6.75)]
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
door_tools += [box('tool', (s * 7.6 - .04, s * 7.6 + .04), (12, 17.9), (-42, -40.72), dark) for s in (1, -1)] + [box('tool', (-7.6, 7.6), (17.86, 17.94), (-42, -40.72), dark)]
boolean(upper, door_tools)


# ---- thin parts that lie on the body: glass, lamps and trim
def tree():
    v, f = [], []
    for o in (low, upper, hood, bumper, step):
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
ahead = lambda x, y: ((x, y, 14), (0, 0, -1))                    # from the front

lay('windshield', quad((-8, 13.05), (8, 13.05), (7.45, 17.55), (-7.45, 17.55), 80, 30), ahead, clear, .06)
twins = [
    lay('front_door_glass', quad((-17.95, 13.1), (-9.1, 13.1), (-13, 17.5), (-17.95, 17.5)), side, clear),
    join('rear_door_glass', [lay('g', quad((-24.95, 13.1), (-18.3, 13.1), (-18.3, 17.5), (-24.95, 17.5)), side, glass), lay('g', quad((-28.85, 13.1), (-25.15, 13.1), (-25.15, 17.5), (-28.85, 17.5)), side, glass)]),
    lay('rear_side_glass', quad((-40.1, 13.1), (-31.45, 13.1), (-31.45, 17.5), (-39.9, 17.5)), side, glass),
    join('side_panel', [lay('a', quad((-31.3, 13.45), (-29.2, 13.45), (-29.2, 17.45), (-31.3, 17.45), 6, 8), side, paint, .1), lay('b', disc(-30.25, 14, .3, .18), side, satin, .14)]),
    join('side_vent', [lay('a', quad((-6.6, 8), (-5.35, 8.4), (-5.35, 11.15), (-6.6, 11.15), 5, 5), side, dark, .03)] + [lay('b', quad((-6.5, y), (-5.45, y), (-5.45, y + .1), (-6.5, y + .1), 4, 3), side, trim, .08) for y in np.arange(8.5, 11.1, .24)]
         + [lay('c', quad((z, 8.45), (z + .09, 8.45), (z + .09, 11.05), (z, 11.05), 3, 6), side, trim, .08) for z in (-6.5, -6.17, -5.84, -5.53)]),
]
lay('rear_window', quad((-7.4, 13.1), (7.4, 13.1), (7.4, 17.7), (-7.4, 17.7), 30, 14), back, glass, .05)

# ---- wheel arch trims: the square shoulders over the wheels
def flare(z0, start, end):
    """From `start` to `end`, in degrees: 0 is ahead of the wheel, 180 behind it."""
    n, rings = 41, []
    for k, a in enumerate(np.linspace(math.radians(start), math.radians(end), n)):
        i, at, wrap = edge(a, z0)
        rings.append([(x - wrap ** 2 * .22 * t, at(t)[1], at(t)[0]) for t, x in ((0, 8.9), (0, 9.86), (.12, 9.98), (.6, 9.95), (.85, 9.84), (1, 9.62), (1, 8.9))])
    return loft('arch', rings, trim)


def edge(a, z0):
    c, s = math.cos(a), math.sin(a)
    q = 1 / (abs(c / 5.6) ** 3 + abs(s / 6) ** 3) ** (1 / 3)                              # a square with very round corners
    i, o = (4.55 * c, 4.05 + 4.48 * s), (q * c, 4.05 + q * s)
    at = lambda t: (i[0] + (o[0] - i[0]) * t + z0, i[1] + (o[1] - i[1]) * t)
    return i, at, max(0, at(1)[0] - 4.6)                                                           # the last one: how far it follows the corner of the nose


for name, z, start, end in (('arch_front', 0, 8, 190), ('arch_rear', -BASE, -10, 172)):
    o = flare(z, start, end)
    o.name = o.data.name = name
    twins.append(o)
rings = []
for a in np.linspace(math.radians(17), math.radians(33), 9):                                      # the amber marker lies on the trim ahead of the wheel
    i, at, wrap = edge(a, 0)
    rings.append([(x - wrap ** 2 * .22 * k, at(k)[1], at(k)[0]) for k, x in ((.16, 9.9), (.16, 10.02), (.44, 10.0), (.44, 9.9))])
twins.append(loft('side_marker', rings, amber))
rings = []
for a in np.linspace(math.radians(148), math.radians(164), 9):                                    # and a red one behind the rear wheel
    i, at, _ = edge(a, -BASE)
    rings.append([(x, at(k)[1], at(k)[0]) for k, x in ((.16, 9.9), (.16, 10.02), (.44, 10.0), (.44, 9.9))])
twins.append(loft('side_marker_rear', rings, red))
twins += [box('mud_flap_front', (7.3, 9.75), (1.95, 4.4), (-4.78, -4.62), dark, .05), box('mud_flap_rear', (7.3, 9.75), (1.95, 4.4), (-BASE - 4.78, -BASE - 4.62), dark, .05)]

# ---- sides
def rail():
    """Follows the edge of the roof."""
    rings = []
    for z in np.linspace(-37, -16.5, 30):
        y = skin.ray_cast(m.at(7.2, 30, z), (0, 0, -1))[0].z
        h = min(.2, .04 + min(z + 37, -16.5 - z) * .3)
        rings.append([(7.05, y - .15, z), (7.35, y - .15, z), (7.3, y + h, z), (7.1, y + h, z)])
    return loft('roof_rail', rings, trim)


twins += [
    box('sill', (8.7, 9.72), (3.3, 5.05), (-25.35, -4.85), trim, .12),
    box('side_molding', (9.6, 9.86), (4.55, 4.95), (-24.6, -6), paint, .05),
    join('mirror', [box('a', (9.2, 10.1), (12.35, 12.75), (-10.6, -9.9), dark, .08), box('b', (9.55, 10.52), (12.5, 14.3), (-11.1, -9.85), paint, .35), box('c', (9.65, 10.42), (12.7, 14.1), (-11.16, -11), glass, .02)]),
    join('door_handles', [q for z in (-17.4, -27.6) for q in (box('a', (9.5, 9.86), (10.75, 11.05), (z, z + 2.4), paint, .1), lay('b', quad((z + .3, 10.35), (z + 2, 10.35), (z + 2, 10.8), (z + .3, 10.8), 4, 3), side, dark, .015))]),
    rail(),
]

# ---- nose. The hood's front edge, a slotted grille, the bumper that stands out, and lamps set back beside it
mesh = lambda x0, x1, y0, y1, aim, nx, ny, w: [lay('m', quad((x0, y), (x1, y), (x1, y + .07), (x0, y + .07), 24, 3), aim, trim, .07) for y in np.linspace(y0, y1 - .07, ny)] \
    + [lay('m', quad((x, y0), (x + w, y0), (x + w, y1), (x, y1), 3, 5), aim, trim, .07) for x in np.linspace(x0, x1 - w, nx)]
join('grille', [lay('a', quad((-4.3, 9.1), (4.3, 9.1), (4.3, 10.1), (-4.3, 10.1), 24, 5), ahead, dark, .03), lay('b', quad((-4.1, 9.42), (4.1, 9.42), (4.1, 9.8), (-4.1, 9.8), 24, 4), ahead, paint, .12),
                lay('c', disc(3.05, 9.6, .62, .36), ahead, satin, .2), lay('d', disc(3.05, 9.6, .54, .29), ahead, dark, .23)])
join('lower_grille', [lay('a', quad((-4.5, 7.55), (4.5, 7.55), (4.5, 8), (-4.5, 8), 24, 3), ahead, dark, .03), lay('b', quad((-4.5, 5.35), (4.5, 5.35), (4.5, 6.75), (-4.5, 6.75), 24, 5), ahead, dark, .03)] + mesh(-4.5, 4.5, 5.35, 6.75, ahead, 33, 7, .07))
ring_ = lambda u, v, ru, rv, k: [[(u + ru * r * math.cos(a), v + rv * r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)] for r in (k, 1)]
twins += [
    join('headlight', [lay('a', quad((43.5, 8.4), (67.5, 8.4), (68, 10.2), (43.5, 10.2), 14, 6), round_nose, glass, .03), lay('b', disc(54.6, 9.33, 4.9, .8), round_nose, lens, .1), lay('c', ring_(54.6, 9.33, 4.95, .81, .84), round_nose, lamp, .17),
                       lay('b', disc(54.6, 9.4, 2.4, .4), round_nose, glass, .15), lay('c', ring_(46.9, 9.5, 2, .52, .78), round_nose, lens, .13)]
         + [lay('d', quad((60.4, y), (65.4, y), (65.4, y + .46), (60.4, y + .46), 4, 3), round_nose, lens, .09) for y in (9.02, 9.58)]),
    join('front_vent', [lay('a', quad((44, 4.75), (60, 5.05), (62, 6.8), (44, 6.8), 10, 6), round_nose, trim, .05), lay('b', quad((46.5, 5.5), (59, 5.55), (59, 6.15), (46.5, 6.15), 8, 4), round_nose, dark, .08), lay('c', disc(56.3, 5.83, 1.5, .23), round_nose, lamp, .12),
                        lay('d', quad((44, 6.88), (62, 6.88), (62, 7.12), (44, 7.12), 10, 3), round_nose, dark, .03)] + [lay('e', quad((a, 6.88), (a + .5, 6.88), (a + .5, 7.12), (a, 7.12), 3, 3), round_nose, trim, .07) for a in np.arange(44, 62, 1.5)]),
]


def lettering(name, text, height, width, aim, mat):
    """Letters on the skin. aim(x, h): x to the reader's right, h up."""
    c = bpy.data.curves.new(name, 'FONT')
    c.body, c.size, c.extrude, c.space_character, c.resolution_u = text, 1, .5, 1.35, 3
    o = bpy.data.objects.new('t', c)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    xs, ys = [v.co.x for v in me.vertices], [v.co.y for v in me.vertices]
    out_ = []
    for v in me.vertices:
        x, h = ((v.co.x - min(xs)) / (max(xs) - min(xs)) - .5) * width, (v.co.y - min(ys)) / (max(ys) - min(ys)) * height
        o_, d = aim(x, h)
        o_, d = m.at(*o_), m.at(*d).normalized()
        out_.append(skin.ray_cast(o_, d)[0] - d * (.08 if v.co.z > 0 else -.05))
    return m.add(name, out_, [tuple(f.vertices) for f in me.polygons], mat, False)


twins += [join('hood_pad', [lay('a', quad((5.3, -3.9), (7.9, -3.9), (7.7, .6), (5.3, .6), 8, 14), lambda x, z: ((x, 20, z), (0, -1, 0)), trim, .04)]
               + [lay('b', quad((x, z), (x + .52, z), (x + .52, z + .2), (x, z + .2), 3, 3), lambda x, z: ((x, 20, z), (0, -1, 0)), paint, .09) for x in (5.45, 6.2, 6.95) for z in np.arange(-3.75, .4, .42)]),
          lay('lower_intake', quad((47, 3.95), (57, 4.05), (55, 4.6), (45, 4.6), 8, 4), round_nose, dark, .04)]
join('air_intake', [lay('a', quad((-4, 4.05), (4, 4.05), (4.3, 4.75), (-4.3, 4.75), 24, 4), ahead, dark, .03)] + mesh(-4, 4, 4.1, 4.72, ahead, 29, 4, .07))
lettering('hood_lettering', 'DEFENDER', .5, 7.2, lambda x, h: ((x, 16.64 + .707 * h, 12.21 - .707 * h), (0, -1, -1)), satin)


# ---- wipers, parked along the bottom of the windshield
def wiper(x0, x1):
    path = [(x, 13.2 + .3 * t * (1 - t) * 2 + .12 * t) for t in np.linspace(0, 1, 12) for x in [x0 + (x1 - x0) * t]]
    blade = lay('w', [[(x, y + dy) for x, y in path] for dy in (0, .16)], ahead, dark, .22)
    px, foot = x0 + (.5 if x0 > x1 else -.5), skin.ray_cast(m.at(x0, 30, -4.35), (0, 0, -1))[0].z
    hit = lambda x, y: -skin.ray_cast(m.at(x, y, 14), m.at(0, 0, -1))[0].y
    arm = [(px, foot + .1, -4.45), ((x0 + x1) / 2, 13.35, hit((x0 + x1) / 2, 13.35) + .28)]
    return [blade, loft('w', [[(x, y - .1, z - .06), (x, y + .1, z - .06), (x, y + .1, z + .06), (x, y - .1, z + .06)] for x, y, z in arm], dark), box('w', (px - .22, px + .22), (foot - .1, foot + .22), (-4.65, -4.25), dark, .06)]


join('wipers', wiper(7, 1.2) + wiper(.2, -6.4))

# ---- tail: tall black panels with two large lamps beside the tailgate and two small ones further out
rounded_quad = lambda u, v, w, h, k=1: [[(u + w * r_ * math.copysign(abs(math.cos(a)) ** .45, math.cos(a)), v + h * r_ * math.copysign(abs(math.sin(a)) ** .45, math.sin(a))) for a in np.linspace(0, 2 * math.pi, 41)] for r_ in ((.02, .25, .5, .75, 1) if k == 1 else (k, 1))]
rear_lamp = [lay('a', quad((7.75, 7.9), (9.3, 7.9), (9.3, 12), (7.75, 12), 8, 10), back, dark, .02)]
for x, y, w, h in ((8.12, 11, .31, .6), (8.12, 9, .31, .6), (9.02, 9.3, .2, .28), (9.02, 8.55, .2, .28)):
    rear_lamp += [lay('b', rounded_quad(x, y, w, h), back, red if w > .3 else lens, .05), lay('c', rounded_quad(x, y, w, h, .78), back, red, .1)]
twins += [join('taillight', rear_lamp), lay('rear_reflector', quad((6.9, 4.75), (8.6, 4.75), (8.6, 5), (6.9, 5), 6, 3), back, red, .05)]
join('plate_recess', [lay('a', quad((-3.2, 4.35), (3.2, 4.35), (3.2, 6), (-3.2, 6), 12, 5), back, dark, .03)])
join('fuel_flap', [lay('a', rounded_quad(-31.1, 11.2, 1.08, .78), lambda z, y: ((-14, y, z), (1, 0, 0)), dark, .03), lay('b', rounded_quad(-31.1, 11.2, 1, .7), lambda z, y: ((-14, y, z), (1, 0, 0)), paint, .06)])
box('tailgate_handle', (5.9, 7.4), (9.9, 10.4), (-41.4, -40.95), trim, .1)                          # the tailgate opens at its left edge
box('tailgate_hinges', (-8.1, -7.2), (7.3, 7.7), (-41.4, -40.95), dark, .1)
loft('exhaust_tip', [[(-5.9 + .42 * math.cos(a), 3.45 + .3 * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 25)[:-1]] for z in (-41.3, -38.8)], steel)
loft('antenna', [[(x * w, y, z) for x, y, z in ((.32, 19.05, f), (.12, 19.05 + h, f - .1), (-.12, 19.05 + h, f - .1), (-.32, 19.05, f))] for f, w, h in ((-36.1, .4, .2), (-36.9, 1, .5), (-37.7, 1, .65), (-38, .8, .62))], paint)

# ---- wheels
spin = lambda r, a: (r * math.sin(a), r * math.cos(a))


def ring_solid(shape, mat, k=64):
    """A shape drawn as (radius, outward), turned around the middle of the wheel."""
    return loft('w', [[(u, *spin(r, 2 * math.pi * i / k)) for r, u in shape] for i in range(k)], mat, True)


def wheel_parts():
    """Tire, rim and nuts, with the middle of the outside of the wheel at 0, 0, 0."""
    R, W = RADIUS, TIRE
    rubber = ring_solid([(2.62, -.14), (2.9, -.02), (3.4, 0), (3.85, -.08), (R, -.32), (R, -.66), (R - .07, -.68), (R - .07, -.76), (R, -.78), (R, -W + .78), (R - .07, -W + .76), (R - .07, -W + .68), (R, -W + .66), (R, -W + .32), (3.85, -W + .08), (3.4, -W), (2.62, -W + .14)], tire)
    metal = [ring_solid([(2.44, -.3), (2.53, -.12), (2.64, -.08), (2.68, -.2), (2.64, -W + .1), (2.5, -W + .1), (2.46, -W + .3), (2.42, -.7)], rim),
             ring_solid([(.02, -.26), (.3, -.24), (.36, -.34), (.8, -.36), (.92, -.5), (.92, -1.1), (.02, -1.1)], rim), ring_solid([(.02, -.24), (.2, -.23), (.24, -.27), (.02, -.3)], satin)]
    for i in range(5):                                                                         # five pairs of spokes, as on the owner's car
        a = 2 * math.pi * i / 5
        for s in (-1, 1):
            rings = []
            for r, mid, half, u in ((.7, .27, .15, -.36), (1.3, .33, .14, -.33), (2, .39, .14, -.26), (2.55, .44, .17, -.18)):
                rings.append([(u + du, r * math.cos(a) - (s * mid + w) * math.sin(a), r * math.sin(a) + (s * mid + w) * math.cos(a)) for w, du in ((-half, -.08), (-half + .05, 0), (half - .05, 0), (half, -.08), (half * .8, -.45), (-half * .8, -.45))])
            metal.append(loft('w', rings, rim))
    metal += [ring_solid([(.8, -1.05), (1.9, -1.05), (1.9, -1.4), (.8, -1.4)], steel)]                 # brake disc
    nuts = []
    for i in range(5):
        a = 2 * math.pi * (i + .5) / 5
        nuts.append(loft('n', [[(u, .6 * math.cos(a) + r * math.cos(b), .6 * math.sin(a) + r * math.sin(b)) for b in np.linspace(0, 2 * math.pi, 7)[:-1]] for u, r in ((-.45, .11), (-.24, .11), (-.2, .08))], steel))
    return rubber, join('w', metal), join('n', nuts)


def place(o, name, spot):
    o.name = o.data.name = name
    o.data.transform(__import__('mathutils').Matrix.Translation(m.at(*spot)))
    return o


for name, z, track in (('wheel_front', 0, 17.07), ('wheel_rear', -BASE, 17.02)):
    rubber, metal, nuts = wheel_parts()
    spot = (track / 2 + TIRE / 2, RADIUS, z)
    twins += [place(rubber, name, spot), place(metal, name + '_rim', spot), place(nuts, name + '_nuts', spot)]
def to_rear(o, name):
    """Turns a part of a wheel to face the rear and puts it on the tailgate."""
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.z, -v.co.y
        v.co = m.at(z, y, -x)
    return place(o, name, (0, 11.55, REAR + .2))


for o, name in zip(wheel_parts(), ('spare_wheel', 'spare_wheel_rim', 'spare_wheel_nuts')):
    to_rear(o, name)
# the hard cover: a shallow bowl over the face and the shoulder of the tire
cover = to_rear(ring_solid([(.02, .2), (1.5, .19), (2.6, .16), (3.3, .08), (3.75, -.06), (4.05, -.32), (4.16, -.7), (4.16, -1), (4.1, -1), (4.1, -.7), (3.98, -.28), (3.6, .03), (2.6, .08), (.02, .1)], paint, 96), 'spare_cover')
skin = BVHTree.FromPolygons([v.co.copy() for v in cover.data.vertices], [tuple(f.vertices) for f in cover.data.polygons])
band = lay('b', quad((-2.3, 11.1), (2.3, 11.1), (2.3, 11.85), (-2.3, 11.85), 24, 5), back, dark, .015)
letters = lettering('l', 'DEFENDER', .42, 3.9, lambda x, h: ((-x, 11.27 + h, -50), (0, 0, 1)), trim)
join('spare_cover', [cover, band, letters])
box('spare_carrier', (-1.3, 1.3), (10.2, 12.9), (REAR + 1.3, -40.95), dark, .1)

# ---- underneath: an outline only
under = [box('a', (-6.5, 6.5), (2.75, 4.2), (-39, 5.6), dark, .2)]
for z in (0, -BASE):
    under.append(loft('a', [[(x, RADIUS + .35 * math.sin(a), z + .35 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)[:-1]] for x in (-7.8, 7.8)], dark))
join('underbody', under)

for o in twins:
    twin(o)
views = {'side': ((90, 9, -18.3), (0, 9, -18.3)), 'front': ((26, 14, 34), (0, 8.5, -14)), 'rear': ((30, 17, -72), (0, 8.5, -20)), 'nose': ((15, 11, 24), (1.5, 7.5, 2))}
if '--no-pictures' not in sys.argv:
    for name, (eye, look) in views.items():
        m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(1400, 800))
m.export(f'{out}/base.glb')
