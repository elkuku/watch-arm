"""Writes the broken plaster rim (broken_rim.stl.txt), broken_rim.part.txt and plate.part.txt. Needs numpy.
Run it from inside this folder: python3 rim.py"""
import math, struct, base64, sys
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '..'
rng = np.random.default_rng(23)
UX, UZ = 0.74396, 0.66822            # the way the arm leans, seen from the front
T = 10                               # plate thickness
SLIDE = 3                            # room below each tab, so the rim can swing in from its top hook
GAP = 0.4
FLARE = 6                            # plate is this much wider at the wall
NA, NR = 640, 34

def ell(a, A, B, p=2.4):
    u = a - math.atan2(UZ, UX)
    return (np.abs(np.cos(u) / A) ** p + np.abs(np.sin(u) / B) ** p) ** (-1 / p)

# --- plate outline, front face
n = 26
pa = np.array([2 * math.pi * (i + rng.uniform(-.15, .15)) / n for i in range(n)])
pr = ell(pa, 75, 63) + rng.uniform(-1, 1, n)
front = [(round(float(r * math.cos(a)), 2), round(float(r * math.sin(a)), 2)) for a, r in zip(pa, pr)]
back = [(round(float((r + FLARE) * math.cos(a)), 2), round(float((r + FLARE) * math.sin(a)), 2)) for a, r in zip(pa, pr)]

def reach(poly, th, dz):
    """How far the outline, moved down by dz, reaches from the center at each angle"""
    P = np.array(poly) - [0, dz]; Q = np.roll(P, -1, 0); d = np.stack([np.cos(th), np.sin(th)], 1); best = np.zeros(len(th))
    for p, q in zip(P, Q):
        e = q - p; den = d[:, 0] * e[1] - d[:, 1] * e[0]
        with np.errstate(all='ignore'):
            r = (p[0] * e[1] - p[1] * e[0]) / den; s = (p[0] * d[:, 1] - p[1] * d[:, 0]) / den
        ok = (s >= -1e-9) & (s <= 1 + 1e-9) & (r > 0); best = np.where(ok & (r > best), r, best)
    return best

# --- noise
def lattice(seed):
    g = np.random.default_rng(seed).uniform(-1, 1, (64, 64))
    def f(x, y):
        i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j
        u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); G = lambda a, b: g[a % 64, b % 64]
        return (G(i, j) * (1 - u) + G(i + 1, j) * u) * (1 - v) + (G(i, j + 1) * (1 - u) + G(i + 1, j + 1) * u) * v
    return f
N = [lattice(s) for s in range(100, 112)]
def fbm(x, y, size, k, octs=3):
    s = 0; a = 1
    for o in range(octs): s = s + a * N[(k + o) % 12](x / size + 7.3 * k, y / size + 3.1 * k); size /= 2.1; a *= .5
    return s

th = np.linspace(0, 2 * math.pi, NA, endpoint=False); C, Sn = np.cos(th), np.sin(th)
rL = np.max([np.maximum(reach(front, th, s), 0) for s in np.linspace(0, 1, 3)], 0) + GAP * 1.4

# --- slabs: long cracks run out from the hole, and some slabs have snapped across
m = 15
g_ = np.random.default_rng(41)
ka = np.sort(2 * math.pi * (np.arange(m) + g_.uniform(-.36, .36, m)) / m)
lift = g_.uniform(-3.4, 3.4, m); side = g_.uniform(-.13, .13, m); out = g_.uniform(-.1, .1, m)
snap = np.where(g_.uniform(0, 1, m) < .75, g_.uniform(78, 95, m), 200); lean = g_.uniform(-.7, .7, m); drop = g_.uniform(.8, 3.6, m)
def crack(d, wide, deep): return deep * np.exp(-(d / wide) ** 2)
def slabs(x, z):
    r = np.hypot(x, z); a = np.arctan2(z, x) + (3.0 * fbm(x, z, 26, 1, 3) + 1.1 * fbm(x, z, 6, 4, 2)) / r
    da = (a[..., None] - ka + math.pi) % (2 * math.pi) - math.pi          # angle past each crack
    k = np.argmin(np.where(da >= 0, da, 9), -1); after = np.take_along_axis(da, k[..., None], -1)[..., 0]
    width = (np.roll(ka, -1) - ka) % (2 * math.pi); before = width[k] - after
    d = np.minimum(after, before) * r; mid = (after - width[k] / 2) * r
    rs_ = snap[k] + lean[k] * mid + 2.4 * fbm(x, z, 15, 7, 3); past = r - rs_
    h = lift[k] + side[k] * mid + out[k] * (r - 80)
    h = h - np.where(past > 0, drop[k], 0)
    near = np.clip((112 - r) / 40, .35, 1)
    return h, np.maximum(crack(d, .9 + .5 * near, 1 + 2.4 * near), crack(past, 1.1, 1.7))

# --- tabs of the plate, x0 x1 z0 z1, and the screws in them
E_ = 90
TABS = {'top': (-26, 2, 40, 92), 'left': (-E_, -40, 10, 34), 'right': (40, E_, -34, -10), 'bottom': (-18, 6, -E_, -40)}
SCREWS = [(-12, 81), (-80, 22), (80, -22), (-6, -80)]
SLOTS = [(a - GAP, b + GAP, c - GAP - SLIDE, d + GAP) for a, b, c, d in TABS.values()]

# --- ragged outlines, straight between random corners as plaster snaps
def snapped(k, lo, hi, seed):
    g = np.random.default_rng(seed); a = 2 * math.pi * (np.arange(k) + g.uniform(-.38, .38, k)) / k; v = g.uniform(lo, hi, k)
    return np.interp(th, np.r_[a[-1] - 2 * math.pi, a, a[0] + 2 * math.pi], np.r_[v[-1], v, v[0]])
jag = np.clip(snapped(43, .6, 8, 5) + .5 * fbm(C * 70, Sn * 70, 4, 6, 2), .8, 8)
cover = np.zeros(NA)                 # the top coat has to reach past every slot
for x0, x1, z0, z1 in SLOTS:
    b_ = 3.2; cover = np.maximum(cover, reach([(x0 - b_, z0 - b_), (x1 + b_, z0 - b_), (x1 + b_, z1 + b_), (x0 - b_, z1 + b_)], th, 0))
r1 = np.minimum(np.maximum(cover, snapped(41, 87, 107, 8)) + .5 * fbm(C * 110, Sn * 110, 4, 5, 2) + .3, 109)       # top coat ends
for k in range(1, 40):               # no notch steeper than the mesh can follow
    r1 = np.maximum(r1, np.maximum(np.roll(r1, k), np.roll(r1, -k)) - 1.3 * k)
ro = np.clip(np.maximum(r1 + 2, snapped(39, 100, 115, 12) + .5 * fbm(C * 110, Sn * 110, 4, 3, 2)), 99, 113.4)

def top(r, x, z, i):
    """Height of the broken top coat at radius r"""
    r0 = rL[i] - 3; t = np.clip((r - r0) / (103 - r0), 0, 1.1)
    slab, groove = slabs(x, z)
    h = 24.5 + 2 * fbm(x, z, 40, 8, 1) - 15.5 * t ** .9 + slab * np.clip(1.25 - .75 * t, 0, 1)
    # why: at least 3 mm of plaster over the slots for the plate's tabs
    need, floor = 0, 4
    for x0, x1, z0, z1 in SLOTS:
        dd = np.hypot(np.maximum(np.maximum(x0 - x, x - x1), 0), np.maximum(np.maximum(z0 - z, z - z1), 0))
        need = np.maximum(need, 14.6 + .12 * slab - .55 * np.maximum(dd - 2.5, 0)); floor = np.where(dd < 2.5, 13.5, floor)
    k = 1.5; h = np.where(np.abs(h - need) < k, np.maximum(h, need) + (k - np.abs(h - need)) ** 2 / (4 * k), np.maximum(h, need))
    h = h - groove + .22 * fbm(x, z, 11, 0, 1) + .16 * fbm(x, z, 2.7, 9, 1)
    return np.clip(np.maximum(h, floor), 4, 30)

def skirt(x, z):
    """Height of the thin rough coat left round the outside"""
    return np.clip(3.3 + 1.3 * fbm(x, z, 16, 2, 2) + .7 * fbm(x, z, 4.2, 9, 2) - .5 * slabs(x, z)[1], 1.8, 5.5)

if __name__ == '__main__':
    idx = np.arange(NA)
    rings = []                       # each: radius, height at every angle
    rings.append((rL + FLARE * (T + GAP) / T, np.zeros(NA)))
    rings.append((rL, np.full(NA, T + GAP)))
    tip = rL - jag
    rings.append((tip, T + GAP + jag * 1.15))
    r_lip = tip + 2.2 + .8 * fbm(C * 70, Sn * 70, 9, 10, 2)
    h_lip = top(r_lip + .8, (r_lip + .8) * C, (r_lip + .8) * Sn, idx)
    lo = T + GAP + jag * 1.15
    for f in (.22, .42, .62, .82):   # the broken inside edge, in rough layers
        rr = tip + (r_lip - tip) * f + .7 * fbm(C * 70 + 40 * f, Sn * 70, 4.5, 3 + int(9 * f), 2)
        rings.append((np.maximum(rr, tip - .3), lo + (h_lip - .6 - lo) * f))
    for k in range(NR):
        f = (k / (NR - 1)) ** 1.0; r = r_lip + (r1 - r_lip) * f
        rings.append((r, top(r, r * C, r * Sn, idx) - (.6 if k == 0 else 0)))
    e = rings[-1][1]; r = r1 + .9 + .5 * fbm(C * 110 + 9, Sn * 110, 5, 1, 2)
    foot = skirt(r * C, r * Sn)
    rings.append((r1 + .5 * (r - r1) + .3 * fbm(C * 110, Sn * 110 + 30, 4, 2, 1), (e + foot) / 2)); rings.append((r, np.minimum(foot, e - 1)))
    for f in (.35, .7, 1):
        q_ = r + (ro - r) * f; rings.append((q_, skirt(q_ * C, q_ * Sn) - (.3 if f == 1 else 0)))
    rings.append((ro + .35, np.full(NA, .8))); rings.append((ro, np.zeros(NA)))
    V = [np.stack([r * C, -h, r * Sn], 1) for r, h in rings]
    tri = []; q = (idx + 1) % NA; M = len(V)
    for j in range(M):
        A, B = V[j], V[(j + 1) % M]; a, b, c, d = A, A[q], B[q], B
        s = np.linalg.norm(a - c, axis=1) < np.linalg.norm(b - d, axis=1)
        t1 = np.where(s[:, None, None], np.stack([a, b, c], 1), np.stack([a, b, d], 1))
        t2 = np.where(s[:, None, None], np.stack([a, c, d], 1), np.stack([b, c, d], 1))
        tri += [t1, t2]
    tri = np.concatenate(tri).astype('<f4').astype(float)
    if np.einsum('ij,ij->i', tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() < 0: tri = tri[:, ::-1]
    print('volume cm3', np.einsum('ij,ij->i', tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6000, 'triangles', len(tri), 'box', tri.min((0, 1)), tri.max((0, 1)))
    nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nn /= np.maximum(np.linalg.norm(nn, axis=1), 1e-12)[:, None]
    rec = np.zeros(len(tri), dtype=[('v', '<f4', 12), ('a', '<u2')]); rec['v'] = np.concatenate([nn[:, None], tri], 1).reshape(-1, 12)
    open(OUT + '/broken_rim.stl.txt', 'w').write(base64.b64encode(b'\0' * 80 + struct.pack('<I', len(tri)) + rec.tobytes()).decode())

    g = lambda L: ', '.join('[%g, %g]' % p for p in L)
    box = lambda t, up=0, dn=0: 'rect(%g, %g, center: [%g, %g])' % (t[1] - t[0], t[3] + up - t[2] - dn, (t[0] + t[1]) / 2, (t[3] + up + t[2] + dn) / 2)
    sl = dict(zip(TABS, SLOTS)); HOOK = 6
    open(OUT + '/plate.part.txt', 'w').write(f'''partdown 2
part "Wall plate" {{
  // Dark floor of the hole, with the post that carries the arm. Four tabs hold the wall screws, out of sight under the rim.
  material "PLA"
  color "#57514b"
  made by print(walls: 6, infill: 60)
  param thick: length = {T} in {T}..{T} "Plate thickness, matched to the rim"
  param screw_d: length = 4.5 in 3.5..6 "Wall screw hole"
  param head_d: length = 12 in 8..14 "Wall screw head recess"
  param post_d: length = 50 in 30..50 "Post diameter"
  param post_flat: length = 5 in 3..8 "How deep the flat on the post is cut"
  param post_len: length = 45 in 30..50 "How far the post runs up the arm"
  let seat_x = -6
  let seat_z = -6

  // Irregular floor, wider at the wall than at the front, so the rim drops over it
  sketch at_wall on xz {{ outline = polygon([{g(back)}]) }}
  sketch at_front on xz(thick) {{ outline = polygon([{g(front)}]) }}
  plate = loft([at_wall, at_front])

  // Tabs for the side and bottom screws, under the rim
  sketch tab_plan on xz {{ left = {box(TABS['left'])}
    right = {box(TABS['right'])}
    bottom = {box(TABS['bottom'])} }}
  tabs = extrude(tab_plan, thick)

  // Top tab. The rim hangs on its overhanging top edge.
  sketch hook_wall on xz {{ outline = {box(TABS['top'], -HOOK)} }}
  sketch hook_front on xz({HOOK}) {{ outline = {box(TABS['top'])} }}
  hook = loft([hook_wall, hook_front])
  hook_face = extrude(hook_front, thick - {HOOK})

  // Where the arm is glued on
  frame arm_seat = place(origin: [seat_x, -thick, seat_z], z: [0.55667, -0.66341, 0.50000], x: [0.42027, -0.29428, -0.85836])

  // Round post along the arm, with one flat side. The arm has a hole to match and is glued over it.
  // why: the flat faces out from the wall, so the arm goes on one way only and can't turn in the wet glue
  // Its outline starts 32 mm behind the seat, so it meets the slanted plate all round, and is trimmed flush with the wall
  frame seat_below = place(origin: [seat_x - 32 * 0.55667, -thick + 32 * 0.66341, seat_z - 32 * 0.50000], z: [0.55667, -0.66341, 0.50000], x: [0.42027, -0.29428, -0.85836])
  sketch post_plan on seat_below {{ outline = circle(d: post_d, center: [0, 2]) - rect(post_d + 2, 20, center: [0, 2 - post_d / 2 + post_flat - 10]) }}
  post = extrude(post_plan, post_len + 32)
  sketch wall_side on xz {{ all = rect(400, 400) }}
  flush_back = cut(wall_side, depth: 200)

  // Four screws into the wall, heads sunk below the face so the rim can cover them
  // why: each stands clear of the arm seen from the front, so a straight screwdriver reaches it with the arm glued on
  wall_screws = hole(plate.end, at: [{g(SCREWS)}], d: screw_d, counterbore_d: head_d, counterbore_depth: 3.5)

  frame wall_center = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])
  frame print_bed = place(plate.start, at: [0, 0])
}}
''')
    top_ = sl['top']; low = (top_[0], top_[1], top_[2], top_[3] - HOOK)
    open(OUT + '/broken_rim.part.txt', 'w').write(f'''partdown 2
part "Broken wall rim" {{
  // Ring of cracked plaster round the hole. It goes on last, hangs on the plate's top tab and hides the four wall screws.
  material "PLA"
  color "#efece5"
  made by print(walls: 3, infill: 10)
  // rough: fixed shape made for the plate's outline; it does not follow the plate's sizes
  rim = import("broken_rim.stl")

  // Slots in the back for the plate's tabs, with {SLIDE} mm to spare below each tab, so the rim can swing in from its top hook
  sketch slot_plan on xz({T + GAP}) {{ left = {box(sl['left'])}
    right = {box(sl['right'])}
    bottom = {box(sl['bottom'])} }}
  slots = cut(slot_plan, depth: {T + GAP + 1})

  // Top slot. Its lip at the wall goes behind the tab's overhanging edge. The bottom then swings in, which stops the rim lifting off.
  sketch lip_wall on xz {{ outline = {box(low)} }}
  sketch lip_front on xz({HOOK}) {{ outline = {box(top_)} }}
  hook_slope = cut(loft: [lip_wall, lip_front])
  sketch hook_plan on xz({T + GAP}) {{ outline = {box(top_)} }}
  hook_slot = cut(hook_plan, depth: {round(T + GAP - HOOK, 3)})

  frame wall_center = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])
  frame print_bed = place(origin: [0, 0, 0], z: [0, 1, 0], x: [1, 0, 0])
}}
''')
