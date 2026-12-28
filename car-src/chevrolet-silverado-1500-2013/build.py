"""Builds the 3D model of the 2013 Silverado 1500 LT Crew Cab. Run from the repo's folder:

    python3 car-src/chevrolet-silverado-1500-2013/build.py OUT_FOLDER [SCAN.glb]

It writes base.glb and pictures. SCAN.glb, from car-src/tools/scan.py fit, is only for a picture to compare with.
App units: 1 = 10 cm, x to the truck's left, y up, z forward, 0 at the middle of the front axle on the ground."""
import math, os, sys
sys.path.insert(0, 'car-src/tools')
import model as m  # first: it brings bpy
import bpy
import numpy as np

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
scan = m.load(sys.argv[2]) if len(sys.argv) > 2 else None

paint, dark = m.material('paint', (.17, .008, .018), .35, .28), m.material('dark', (.02, .02, .022), 0, .85)
glass, chrome = m.material('glass', (.025, .035, .045), .1, .08), m.material('chrome', (.72, .73, .75), 1, .18)
lamp, red, amber = m.material('lamp', (.8, .83, .86), .3, .12), m.material('red_lens', (.5, .01, .015), 0, .2), m.material('amber_lens', (.85, .3, .02), 0, .25)
rim, liner = m.material('rim', (.55, .56, .58), .8, .35), m.material('bed_liner', (.045, .045, .05), 0, .8)
at = lambda z, table: float(np.interp(z, *zip(*sorted(table))))


def shade(o, angle=32):
    with bpy.context.temp_override(active_object=o, object=o, selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))
    return o


def loft(name, rings, mat):
    """A closed solid through rings with the same number of points, given as x, y, z."""
    n = len(rings[0])
    faces = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(rings) - 1) for j in range(n)]
    return shade(m.add(name, [m.at(*p) for r in rings for p in r], faces + [tuple(range(n)), tuple(range((len(rings) - 1) * n, len(rings) * n))], mat))


def box(name, x, y, z, mat):
    return loft(name, [[(x[0], y[0], c), (x[1], y[0], c), (x[1], y[1], c), (x[0], y[1], c)] for c in z], mat)


def sweep(name, path, profile, mat):
    """`profile`, as (outward, up), along `path`, as (x, z) seen from above, going from the truck's left to its right around the front, and back along the rear."""
    p, rings = np.array(path, float), []
    for i in range(len(p)):
        d = p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]
        nx, nz = np.array((d[1], -d[0])) / np.linalg.norm(d)
        rings.append([(p[i][0] + nx * u, y, p[i][1] + nz * u) for u, y in profile])
    return loft(name, rings, mat)


def surface(name, rows, mat):
    n = len(rows[0])
    return shade(m.add(name, [m.at(*p) for r in rows for p in r], [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(rows) - 1) for j in range(n - 1)], mat))


def join(name, parts):
    with bpy.context.temp_override(active_object=parts[0], object=parts[0], selected_objects=parts, selected_editable_objects=parts):
        bpy.ops.object.join()
    parts[0].name = parts[0].data.name = name
    return parts[0]


def cut(o, tools):
    for t in tools:
        b = o.modifiers.new('cut', 'BOOLEAN')
        b.object, b.operation, b.solver, b.material_mode = t, 'DIFFERENCE', 'EXACT', 'TRANSFER'
        with bpy.context.temp_override(active_object=o, object=o, selected_objects=[o]):
            bpy.ops.object.modifier_apply(modifier=b.name)
        bpy.data.objects.remove(t)
    return shade(o)


def side_prism(outline, x0, x1):
    """A shape drawn on the side of the truck as (z, y), pushed from x0 to x1."""
    return loft('tool', [[(x, y, z) for z, y in outline] for x in (x0, x1)], dark)


both = lambda f: [f(1), f(-1)]
mirror = lambda path: path + [(-x, z) for x, z in path[::-1] if x > 0]        # from the truck's left round to its right

# ---- lower body: fenders, hood and doors. Half widths by height, from the scan
SIDE = [(4.3, 9.05), (5, 9.4), (6, 9.7), (7, 9.95), (7.6, 10), (8, 9.95), (9, 10.05), (10, 10), (11, 9.8), (11.6, 9.6)]
FRONT = [(0, 9.35), (2, 9.3), (4, 9.1), (5.5, 8.8), (6.8, 8.35), (7.6, 7.8), (8.4, 6.95), (9.1, 6), (9.55, 5.1)]       # the nose from above: x, z
NOSE = [(z, x) for x, z in FRONT]
HOOD = [(8.4, 11.25), (8, 11.5), (7, 11.75), (6, 11.95), (4, 12.25), (2, 12.5), (0, 12.75), (-2, 13), (-4, 13.2), (-5.2, 13.25)]
rings = []
for z in [8.35, 8, 7.5, 7, 6.5, 6, 5.5, 5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5.2, -6.4, -10, -14, -18, -22, -26, -27.45]:
    k = min(1, at(z, NOSE) / 10) if z > 5.1 else min(1, .955 + (5.1 - z) * .05)
    top, cab = at(z, HOOD), z < -6
    half = [(x * k * (.975 if z > 3.9 and y < 7.5 else 1), y) for y, x in SIDE]
    if cab:
        half += [(9.55, 12), (9.4, 12.4), (9.2, 12.7), (8.5, 12.72), (4, 12.72), (0, 12.72)]
    else:
        half = [(x, min(y, top - 1.3 + (y - 10) * .3 if y > 10 else y)) for x, y in half]
        half += [(9.25 * k, top - .55), (8.6 * k, top - .22), (7.6 * k, top - .08), (6.9 * k, top - .12), (4 * k, top), (0, top + .08)]
    rings.append([(x, y, z) for x, y in half] + [(-x, y, z) for x, y in half[-2::-1]])
body = loft('body', rings, paint)
FRONT_ARCH = [(-4.25, 4), (-4.2, 6), (-3.95, 7.4), (-3.4, 8.4), (-2.6, 8.95), (-1.4, 9.15), (1.4, 9.15), (2.6, 8.95), (3.4, 8.4), (3.95, 7.4), (4.2, 6), (4.25, 4)]
groove = lambda pts, s: [side_prism([(a[0] - .04, a[1] - .04), (b[0] - .04, b[1] + .04), (b[0] + .04, b[1] + .04), (a[0] + .04, a[1] - .04)] if a[0] == b[0] else
                                    [(a[0], a[1] - .04), (a[0], a[1] + .04), (b[0], b[1] + .04), (b[0], b[1] - .04)], s * 8.95, s * 11) for a, b in zip(pts, pts[1:])]
tools = []
for s in (1, -1):
    tools += [side_prism([(z, y - (1 if y == 4 else 0)) for z, y in FRONT_ARCH], s * 6.9, s * 11)]
    for z in (-5.9, -17, -26.3):                                                   # gaps in front of, between and behind the doors
        tools += groove([(z, 4.9), (z, 12.55 if z < -6 else 11.7)], s)
    tools += groove([(-26.3, 4.9), (-5.9, 4.9)], s)
cut(body, tools)

# ---- the hood's nose, grille and lights follow one line around the front
nose = mirror(FRONT[::-1])
sweep('nose', nose, [(-1.3, 7), (-.12, 7), (-.12, 10.3), (-.2, 10.6), (-.55, 10.85), (-1.3, 11.15)], paint)
part = lambda lo, hi: [(x, float(np.interp(x, *zip(*FRONT)))) for x in np.linspace(hi, lo, 14)]
flip = lambda path, s: path if s > 0 else [(-x, z) for x, z in path[::-1]]
grille = mirror(part(0, 6.75))
join('grille', [sweep('g', grille, [(-.3, 7.25), (-.05, 7.25), (-.05, 10.25), (-.3, 10.25)], dark)] +
     [sweep('g', grille, [(-.2, y), (.12, y), (.16, y + h / 2), (.12, y + h), (-.2, y + h)], chrome) for y, h in ((7.2, .2), (8.35, .75), (10.1, .22))] +
     [sweep('g', grille, [(-.2, y), (.02, y), (.02, y + .07), (-.2, y + .07)], chrome) for y in (7.75, 8.05, 9.4, 9.75)] +
     [sweep('g', flip(part(6.3, 6.85), s), [(-.2, 7.2), (.14, 7.2), (.14, 10.32), (-.2, 10.32)], chrome) for s in (1, -1)])
for s, e in ((1, ''), (-1, '_r')):
    join('headlight' + e, [sweep('h', flip(part(6.95, 9.55), s), [(-.3, 7.55), (.05, 7.55), (.1, 8.9), (.05, 10.2), (-.3, 10.2)], lamp),
                           sweep('h', flip(part(9.15, 9.6), s), [(-.2, 7.65), (.13, 7.65), (.16, 8.9), (.13, 10.1), (-.2, 10.1)], amber),
                           sweep('h', flip(part(7, 9.1), s), [(-.2, 8.8), (.13, 8.8), (.13, 8.92), (-.2, 8.92)], dark)])
BUMPER = [(10.05, 4.35), (10, 5.2), (9.8, 6), (9.45, 7), (8.9, 7.9), (8.2, 8.6), (7, 9.15), (5, 9.5), (2.5, 9.7), (0, 9.75)]
front = mirror(BUMPER)
lower = lambda lo, hi, up: [(x, z + up) for x, z in BUMPER if lo <= x <= hi]
join('front_bumper', [sweep('b', front, [(-.9, 5.6), (-.05, 5.55), (0, 6.2), (-.05, 6.9), (-.3, 7.2), (-.9, 7.2)], chrome),
                      sweep('b', mirror(lower(0, 7, 0)), [(-.9, 3.6), (-.3, 3.6), (-.1, 4.2), (-.1, 5.6), (-.9, 5.6)], paint),
                      sweep('b', mirror(lower(0, 5, 0)), [(-.5, 4.2), (-.04, 4.2), (-.04, 5.1), (-.5, 5.1)], dark),
                      sweep('b', mirror(lower(0, 9.5, -.35)), [(-.9, 2.9), (-.2, 2.9), (0, 3.6), (-.9, 3.6)], dark)] +
     [sweep('b', flip(lower(7, 11, 0), s), [(-.9, 3.6), (-.2, 3.5), (-.03, 4.4), (-.03, 5.6), (-.9, 5.6)], chrome) for s in (1, -1)] +
     [sweep('b', flip(lower(7, 8.6, 0), s), [(-.3, 4.1), (.02, 4.1), (.02, 5.1), (-.3, 5.1)], dark) for s in (1, -1)])

# ---- cab: rings lie flat, one over the other. Height: half width, windshield, back
CAB = [(12.6, 9.2, -4.9, -27.45), (13.2, 8.95, -5.6, -27.4), (14, 8.65, -6.55, -27.3), (15, 8.3, -7.7, -27.15), (16, 7.95, -8.85, -27), (17, 7.6, -10, -26.85), (17.7, 7.35, -10.85, -26.8), (18.1, 7, -11.5, -26.7), (18.4, 6.3, -12.4, -26.3), (18.58, 5, -13.8, -25.2), (18.65, 3, -16, -23)]
wide, bow = (lambda y: at(y, [(a, b) for a, b, _, _ in CAB])), (lambda x, w: 1.35 * (abs(x) / w) ** 2.4)
shield, back = (lambda y: at(y, [(a, c) for a, _, c, _ in CAB])), (lambda y: at(y, [(a, d) for a, _, _, d in CAB]))
rings = []
for y, w, f, b in CAB:
    across = np.linspace(-1, 1, 21) * (w - .35)
    ring = [(x, y, f - bow(x, w)) for x in across] + [(w - .08, y, f - 1.75), (w, y, f - 2.2)] + [(w, y, z) for z in np.linspace(f - 3, b + .9, 12)] + [(w - .1, y, b + .35), (w - .4, y, b + .08)]
    ring += [(x, y, b) for x in np.linspace(w - 1, -w + 1, 12)] + [(-w + .4, y, b + .08), (-w + .1, y, b + .35)] + [(-w, y, z) for z in np.linspace(b + .9, f - 3, 12)] + [(-w, y, f - 2.2), (-w + .08, y, f - 1.75)]
    rings.append(ring)
loft('cab', rings, paint)
ys = np.linspace(13.35, 17.6, 9)
surface('windshield', [[(x, y, shield(y) - bow(x, wide(y)) + .05) for x in np.linspace(-1, 1, 25) * (wide(y) - .75)] for y in ys], glass)
surface('rear_window', [[(x, y, back(y) - .05) for x in np.linspace(-1, 1, 9) * (wide(y) - 1.5)] for y in np.linspace(13.9, 17.4, 7)], glass)
for s, e in ((1, ''), (-1, '_r')):
    pane = lambda name, y0, y1, a, b: surface(name + e, [[(s * (wide(y) + .04), y, z) for z in np.linspace(a(y), b(y), 6)] for y in np.linspace(y0, y1, 9)], glass)
    lean = lambda y: at(y, [(12.85, -8), (14, -8.9), (15, -10), (16, -11.3), (16.9, -12.9), (17.35, -14.2)])
    pane('front_door_glass', 12.85, 17.35, lean, lambda y: -16.3)
    pane('rear_door_glass', 12.85, 17.45, lambda y: -17.8, lambda y: at(y, [(12.85, -25.5), (15, -25.4), (17, -24.9), (17.45, -24.4)]))
    join('mirror' + e, [loft('k', [[(s * x, 13.45 + h * math.sin(t), -7.9 + d * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)] for x, h, d in ((9.75, .5, .4), (10, .75, .6), (10.6, .85, .7), (11.4, .8, .65), (11.75, .5, .4))], dark),
                        box('k', sorted((s * 8.9, s * 9.9)), (12.75, 13.3), (-8.2, -7.5), dark),
                        box('k', sorted((s * 10.05, s * 11.5)), (12.9, 14), (-8.58, -8.5), chrome)])
    join('door_handles' + e, [box('k', sorted((s * 9.6, s * 10.1)), (y, y + .34), (z, z + 2.1), chrome) for y, z in ((10.75, -16.1), (11.15, -25.6))])
    join('running_board' + e, [loft('k', [[(s * (9.35 + r * math.cos(t)), 3.5 + r * .8 * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)] for z, r in ((-27.1, .25), (-26.8, .5), (-5.9, .5), (-5.6, .25))], chrome)] +
         [box('k', sorted((s * 8.95, s * 9.75)), (3.86, 3.94), (z - 2.2, z + 2.2), dark) for z in (-11.2, -21.5)] + [box('k', sorted((s * 6.8, s * 9.2)), (3.4, 3.7), (z - .2, z + .2), dark) for z in (-8, -16.5, -25)])
    box('side_molding' + e, sorted((s * 9.85, s * 10.08)), (7.2, 7.65), (-26, -6.2), paint)

# ---- bed: open on top
WIDE = [(-27.75, .985), (-30, 1), (-42, 1), (-44, .985), (-45, .965), (-46, .94), (-46.6, .915)]
rings = []
for z in [-27.75, -29, -30, -33, -36, -39, -42, -43, -44, -45, -45.6, -46.2, -46.6]:
    k, rail = at(z, WIDE), 13.4 + (-27.75 - z) * .032
    low = .96 if z < -44.5 else 1                                                  # room for the bumper
    half = [(x * k * (low if y < 8 else 1), y) for y, x in SIDE[:-1]] + [(9.95 * k, 11.7), (9.8 * k, 12.4), (9.55 * k, rail - .4), (9.25 * k, rail - .06), (9.0 * k, rail), (8.35, rail), (8.2, rail - .15), (8.2, 8.3), (0, 8.3)]
    rings.append([(x, y, z) for x, y in half] + [(-x, y, z) for x, y in half[-2::-1]])
bed = loft('bed', rings, paint)
bed.data.materials.append(liner)
for f in bed.data.polygons:
    c = f.center
    if abs(c.x) < 8.3 and c.z > 8.2 and abs(f.normal.y) < .5:
        f.material_index = 1
REAR_ARCH = [(z * 1.06 - 36.45, y if y < 5 else y * 1.09) for z, y in FRONT_ARCH]
cut(bed, [side_prism([(z, y - (1 if y == 4 else 0)) for z, y in REAR_ARCH], s * 6.9, s * 11) for s in (1, -1)])
for s, e in ((1, ''), (-1, '_r')):                                                # the housings that stand up inside the bed
    loft('wheel_housing' + e, [[(s * x, y, z) for z, y in ((-41, 8.2), (-40.4, 10.2), (-39.3, 10.9), (-33.6, 10.9), (-32.5, 10.2), (-31.9, 8.2))] for x in (6.3, 8.3)], liner)
box('bed_front', (-8.3, 8.3), (8.2, 13.35), (-28.05, -27.75), paint)
tail = [(-8.3, -46.8), (-4, -46.95), (0, -47), (4, -46.95), (8.3, -46.8)]
join('tailgate', [sweep('t', tail, [(-.75, 7.95), (-.05, 7.95), (0, 8.3), (0, 12.9), (.12, 13.3), (.12, 13.85), (0, 14), (-.75, 14)], paint),
                  box('t', (-1.35, 1.35), (11.85, 12.75), (-47.08, -46.9), chrome), box('t', (-1.1, 1.1), (11.98, 12.35), (-47.12, -47), dark)])
corner = [(8.35, -46.75), (8.8, -46.72), (9.2, -46.55), (9.48, -46.1), (9.68, -45.4), (9.85, -44.6)]
for s, e in ((1, ''), (-1, '_r')):
    c = [(x * s, z) for x, z in corner][::s]
    join('taillight' + e, [sweep('l', c, [(-.35, 8.85), (.12, 8.85), (.17, 10.9), (.05, 13), (-.35, 13)], red), sweep('l', [(x * s, z) for x, z in corner[:4]][::s], [(-.1, 10.5), (.2, 10.5), (.2, 11.15), (-.1, 11.15)], lamp)])
REAR = [(9.95, -44.75), (9.85, -45.8), (9.5, -46.9), (8.6, -47.6), (7, -48.1), (4, -48.35), (0, -48.4)]
rear = [(-x, z) for x, z in REAR] + REAR[-2::-1]
join('rear_bumper', [sweep('r', rear, [(-1.1, 5.7), (-.15, 5.6), (0, 6), (0, 7.4), (-.12, 7.7), (-1.1, 7.7)], chrome), sweep('r', [p for p in rear if abs(p[0]) < 9], [(-1.6, 7.68), (-.2, 7.68), (-.2, 7.8), (-1.6, 7.8)], dark),
                     box('r', (-1.6, 1.6), (6.1, 7.3), (-48.44, -48.2), dark), box('r', (-.35, .35), (4.5, 5.2), (-48, -45), dark), box('r', (-6, 6), (5.2, 5.7), (-47.6, -45), dark)])

# ---- under the truck: only a dark block, an estimate, so that nobody looks through it
join('underbody', [box('u', (-6.8, 6.8), (3.6, 8), (-46, 7.8), dark)] + [box('u', (s * 4.2 - .4, s * 4.2 + .4), (3, 4.4), (-46.5, 7), dark) for s in (1, -1)] + [box('u', (-8, 8), (3.6, 4.3), (z - .35, z + .35), dark) for z in (0, -36.45)])

# ---- wheels: 275/55R20 as on the scanned truck
for name, x, z in (('wheel_front', 10.0, 0), ('wheel_rear', 9.92, -36.45)):
    m.wheel(name, x=x, y=3.93, z=z, radius=3.93, width=2.75, rim=.646)
    for s, e in ((1, ''), (-1, '_r')):
        disc = bpy.data.objects[name + '_rim' + e]
        disc.data.materials[0] = dark
        spokes = []
        for i in range(5):
            a = 2 * math.pi * i / 5 + math.pi / 2
            ring = lambda r, w, u: [(s * (x - u - d), 3.93 + r * math.sin(a) + q * math.cos(a), z + r * math.cos(a) - q * math.sin(a)) for q, d in ((-w, .25), (-w * .7, 0), (w * .7, 0), (w, .25), (w, .5), (-w, .5))]
            spokes.append(loft('s', [ring(.25, .4, .3), ring(1.2, .42, .22), ring(2.45, .62, .12)], rim))
        spokes.append(loft('s', [[(s * (x - u), 3.93 + r * math.sin(t), z + r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)] for u, r in ((.6, .75), (.25, .75), (.15, .6), (.12, .1))], rim))
        n, prof = 48, ((2.3, .5), (2.36, .12), (2.52, .02), (2.56, .1), (2.56, .5))
        pts = [m.at(s * (x - u), 3.93 + r * math.sin(2 * math.pi * i / n), z + r * math.cos(2 * math.pi * i / n)) for i in range(n) for r, u in prof]
        spokes.append(shade(m.add('s', pts, [(i * 5 + j, i * 5 + (j + 1) % 5, (i + 1) % n * 5 + (j + 1) % 5, (i + 1) % n * 5 + j) for i in range(n) for j in range(5)], rim)))
        join(name + '_rim' + e, [disc] + spokes)

m.export(f'{out}/base.glb')
for name, eye, look in (('front', (30, 17, 34), (0, 7, -17)), ('rear', (-30, 24, -78), (0, 7, -20)), ('side', (75, 12, -19), (0, 8.5, -19)), ('nose', (6, 11, 38), (0, 8, 0))):
    m.picture(f'{out}/{name}.png', eye=eye, look=look, size=(960, 600))
    if scan:
        m.picture(f'{out}/{name}_scan.png', scan, eye=eye, look=look, size=(960, 600))
