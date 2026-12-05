"""Entry point contract for the Pygame simulation."""
import math
import pygame

MAXENTRIES = 2000
MAXINT = 10**9

# Set inside run(); set_pixel() draws on it.
screen = None


class EdgeRec:
    def __init__(self, x, minv, ymax):
        self.x = x
        self.minv = minv
        self.ymax = ymax


def round_(val):
    return int(round(val))


def set_pixel(x, y, color):
    x, y = round_(x), round_(y)
    w, h = screen.get_size()
    if 0 <= x < w and 0 <= y < h:
        screen.set_at((x, y), color)


def draw_line(xs, ys, xe, ye, color):
    dx = xe - xs
    dy = ye - ys
    if dx == 0:
        step = 1 if ye >= ys else -1
        for y in range(round_(ys), round_(ye) + step, step):
            set_pixel(xs, y, color)
        return
    slope = dy / dx
    if xs > xe:
        xs, xe = xe, xs
        ys, ye = ye, ys
    for x in range(round_(xs), round_(xe) + 1):
        y = round_(ys + (x - xs) * slope)
        set_pixel(x, y, color)


def simple_dda(xs, ys, xe, ye, color):
    dx = xe - xs
    dy = ye - ys
    set_pixel(xs, ys, color)
    if dx == 0 and dy == 0:
        return

    if abs(dx) >= abs(dy):
        x = xs
        xinc = 1 if dx > 0 else -1
        y = float(ys)
        yinc = (dy / dx) * xinc
        while round_(x) != round_(xe):
            x += xinc
            y += yinc
            set_pixel(x, round_(y), color)
    else:
        y = ys
        yinc = 1 if dy > 0 else -1
        x = float(xs)
        xinc = (dx / dy) * yinc
        while round_(y) != round_(ye):
            x += xinc
            y += yinc
            set_pixel(round_(x), y, color)


def midpoint_line_low_slope(xs, ys, xe, ye, color):
    xs, ys, xe, ye = round_(xs), round_(ys), round_(xe), round_(ye)
    dx = xe - xs
    dy = ye - ys
    change1 = 2 * (dy - dx)
    change2 = 2 * dy
    d = 2 * dy - dx
    x, y = xs, ys
    set_pixel(x, y, color)
    while x < xe:
        if d < 0:
            d += change2
        else:
            d += change1
            y += 1
        x += 1
        set_pixel(x, y, color)


def midpoint_line_high_slope(xs, ys, xe, ye, color):
    xs, ys, xe, ye = round_(xs), round_(ys), round_(xe), round_(ye)
    dx = xe - xs
    dy = ye - ys
    change1 = 2 * (dx - dy)
    change2 = 2 * dx
    d = 2 * dx - dy
    x, y = xs, ys
    set_pixel(x, y, color)
    while y < ye:
        if d > 0:
            d += change1
            x += 1
        else:
            d += change2
        y += 1
        set_pixel(x, y, color)


def draw_line_generic(p0, p1, color):
    simple_dda(p0[0], p0[1], p1[0], p1[1], color)


def draw_4_points(xc, yc, x, y, color):
    set_pixel(xc + x, yc + y, color)
    set_pixel(xc - x, yc + y, color)
    set_pixel(xc - x, yc - y, color)
    set_pixel(xc + x, yc - y, color)


def draw_8_points(xc, yc, x, y, color):
    draw_4_points(xc, yc, x, y, color)
    if x != y:
        draw_4_points(xc, yc, y, x, color)


def circle_direct(xc, yc, R, color):
    x, y = 0, round_(R)
    r2 = R * R
    draw_8_points(xc, yc, x, y, color)
    while x < y:
        x += 1
        y = round_(math.sqrt(max(0, r2 - x * x)))
        draw_8_points(xc, yc, x, y, color)


def circle_polar(xc, yc, R, color):
    x, y = round_(R), 0
    theta, dtheta = 0.0, 1.0 / R
    draw_8_points(xc, yc, x, y, color)
    while x > y:
        theta += dtheta
        x = round_(R * math.cos(theta))
        y = round_(R * math.sin(theta))
        draw_8_points(xc, yc, x, y, color)


def circle_iterative_polar(xc, yc, R, color):
    x, y = float(R), 0.0
    dtheta = 1.0 / R
    cdtheta = math.cos(dtheta)
    sdtheta = math.sin(dtheta)
    draw_8_points(xc, yc, round_(R), 0, color)
    while x > y:
        x1 = x * cdtheta - y * sdtheta
        y = x * sdtheta + y * cdtheta
        x = x1
        draw_8_points(xc, yc, round_(x), round_(y), color)


def circle_bresenham(xc, yc, R, color):
    x, y = 0, round_(R)
    d = 1 - R
    draw_8_points(xc, yc, x, y, color)
    while x < y:
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
        draw_8_points(xc, yc, x, y, color)


def circle_faster_bresenham(xc, yc, R, color):
    x, y = 0, round_(R)
    d = 1 - R
    c1, c2 = 3, 5 - 2 * R
    draw_8_points(xc, yc, x, y, color)
    while x < y:
        if d < 0:
            d += c1
            c2 += 2
        else:
            d += c2
            c2 += 4
            y -= 1
        c1 += 2
        x += 1
        draw_8_points(xc, yc, x, y, color)


def hspan(x1, x2, y, color):
    for x in range(x1, x2 + 1):
        set_pixel(x, y, color)


def fill_circle(xc, yc, R, color):
    # Bresenham points, but fill horizontal spans between mirrored points.
    # (Concentric circles leave small holes; spans don't.)
    x, y = 0, round_(R)
    d = 1 - R
    c1, c2 = 3, 5 - 2 * R

    def spans(x, y):
        hspan(xc - x, xc + x, yc + y, color)
        hspan(xc - x, xc + x, yc - y, color)
        hspan(xc - y, xc + y, yc + x, color)
        hspan(xc - y, xc + y, yc - x, color)

    spans(x, y)
    while x < y:
        if d < 0:
            d += c1
            c2 += 2
        else:
            d += c2
            c2 += 4
            y -= 1
        c1 += 2
        x += 1
        spans(x, y)


def ellipse_midpoint(xc, yc, a, b, color):
    a2, b2 = a * a, b * b
    x, y = 0, b

    d = 4 * b2 - 4 * a2 * b + a2
    draw_4_points(xc, yc, x, y, color)
    while b2 * x < a2 * y:
        if d < 0:
            d += 4 * b2 * (2 * x + 3)
        else:
            d += 4 * b2 * (2 * x + 3) + 4 * a2 * (2 - 2 * y)
            y -= 1
        x += 1
        draw_4_points(xc, yc, x, y, color)

    d = b2 * ((2 * x + 1) ** 2) + 4 * a2 * ((y - 1) ** 2) - 4 * a2 * b2
    while y > 0:
        if d > 0:
            d += 4 * a2 * (3 - 2 * y)
        else:
            d += 4 * b2 * (2 * x + 2) + 4 * a2 * (3 - 2 * y)
            x += 1
        y -= 1
        draw_4_points(xc, yc, x, y, color)


def mat_vec_mul(M, v):
    n = len(v)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]


def dot_product(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


HERMITE_BASIS = [
    [2, 1, -2, 1],
    [-3, -2, 3, -1],
    [0, 1, 0, 0],
    [1, 0, 0, 0],
]


def get_hermite_coeff(x0, s0, x1, s1):
    return mat_vec_mul(HERMITE_BASIS, [x0, s0, x1, s1])


def draw_hermite_curve(p0, t0, p1, t1, numpoints, color):
    xcoeff = get_hermite_coeff(p0[0], t0[0], p1[0], t1[0])
    ycoeff = get_hermite_coeff(p0[1], t0[1], p1[1], t1[1])
    if numpoints < 2:
        return
    prev = None
    for i in range(numpoints):
        t = i / (numpoints - 1)
        vt = [t**3, t**2, t, 1.0]
        x = dot_product(xcoeff, vt)
        y = dot_product(ycoeff, vt)
        if prev is not None:
            draw_line_generic(prev, (x, y), color)
        prev = (x, y)


def init_entries():
    return [[MAXINT, -MAXINT] for _ in range(MAXENTRIES)]


def scan_edge(v1, v2, table):
    if v1[1] == v2[1]:
        return
    if v1[1] > v2[1]:
        v1, v2 = v2, v1
    minv = (v2[0] - v1[0]) / (v2[1] - v1[1])
    x = float(v1[0])
    y = round_(v1[1])
    while y < round_(v2[1]):
        if 0 <= y < MAXENTRIES:
            if x < table[y][0]:
                table[y][0] = int(math.ceil(x))
            if x > table[y][1]:
                table[y][1] = int(math.floor(x))
        y += 1
        x += minv


def draw_scan_lines(table, color):
    for y in range(MAXENTRIES):
        xmin, xmax = table[y]
        if xmin < xmax:
            for x in range(xmin, xmax + 1):
                set_pixel(x, y, color)


def convex_fill(polygon, color):
    table = init_entries()
    v1 = polygon[-1]
    for v2 in polygon:
        scan_edge(v1, v2, table)
        v1 = v2
    draw_scan_lines(table, color)


def init_edge_rec(v1, v2):
    if v1[1] > v2[1]:
        v1, v2 = v2, v1
    minv = (v2[0] - v1[0]) / (v2[1] - v1[1])
    rec = EdgeRec(float(v1[0]), minv, v2[1])
    return rec, v1, v2


def init_edge_table(polygon):
    table = [[] for _ in range(MAXENTRIES)]
    v1 = polygon[-1]
    for v2 in polygon:
        if v1[1] == v2[1]:
            v1 = v2
            continue
        rec, lo, _ = init_edge_rec(v1, v2)
        table[round_(lo[1])].append(rec)
        v1 = v2
    return table


def general_polygon_fill(polygon, color):
    table = init_edge_table(polygon)
    y = 0
    while y < MAXENTRIES and not table[y]:
        y += 1
    if y == MAXENTRIES:
        return
    active = list(table[y])
    while active:
        active.sort(key=lambda e: e.x)
        for i in range(0, len(active) - 1, 2):
            x1 = int(math.ceil(active[i].x))
            x2 = int(math.floor(active[i + 1].x))
            for x in range(x1, x2 + 1):
                set_pixel(x, y, color)
        y += 1
        active = [e for e in active if round_(e.ymax) != y]
        for e in active:
            e.x += e.minv
        if y < MAXENTRIES:
            active.extend(table[y])


def scan_edge_gouraud(v1, v2, table):
    if v1[1] == v2[1]:
        return
    if v1[1] > v2[1]:
        v1, v2 = v2, v1
    idy = 1.0 / (v2[1] - v1[1])
    minv = (v2[0] - v1[0]) * idy
    cslope = tuple((v2[2][k] - v1[2][k]) * idy for k in range(3))
    x, y, color = float(v1[0]), round_(v1[1]), v1[2]
    while y < round_(v2[1]):
        if 0 <= y < MAXENTRIES:
            if x < table[y][0]:
                table[y][0] = int(math.ceil(x))
                table[y][2] = color
            if x > table[y][1]:
                table[y][1] = int(math.floor(x))
                table[y][3] = color
        y += 1
        x += minv
        color = tuple(color[k] + cslope[k] for k in range(3))


def draw_scan_lines_gouraud(table):
    for y in range(MAXENTRIES):
        xmin, xmax, cmin, cmax = table[y]
        if xmin < xmax:
            idx = 1.0 / (xmax - xmin)
            cslope = tuple((cmax[k] - cmin[k]) * idx for k in range(3))
            color = cmin
            for x in range(xmin, xmax + 1):
                set_pixel(x, y, color)
                color = tuple(color[k] + cslope[k] for k in range(3))


def draw_solar_system():
    cx, cy = 525, 410
    orbit_color = (70, 85, 120)

    circle_bresenham(cx, cy, 65, orbit_color)
    circle_polar(cx, cy, 100, orbit_color)
    circle_iterative_polar(cx, cy, 135, orbit_color)
    circle_direct(cx, cy, 175, orbit_color)
    circle_faster_bresenham(cx, cy, 225, orbit_color)
    circle_bresenham(cx, cy, 275, orbit_color)
    circle_bresenham(cx, cy, 315, (140, 170, 220))
    circle_faster_bresenham(cx, cy, 355, (140, 170, 220))
    fill_circle(cx, cy, 30, (255, 200, 40))

    fill_circle(cx + 65, cy, 5, (180, 180, 180))
    fill_circle(cx, cy - 100, 8, (230, 175, 95))
    fill_circle(cx - 135, cy, 9, (70, 145, 255))
    fill_circle(cx, cy + 175, 7, (220, 85, 65))
    fill_circle(cx + 225, cy, 15, (210, 155, 105))

    sat_x, sat_y = cx - 275, cy
    ellipse_midpoint(sat_x, sat_y, 24, 9, (210, 185, 125))
    fill_circle(sat_x, sat_y, 12, (235, 200, 125))

    fill_circle(cx, cy + 315, 12, (0, 255, 255))
    fill_circle(cx + 355, cy, 11, (60, 130, 255))

    simple_dda(30, 30, 160, 70, (100, 150, 220))
    midpoint_line_low_slope(30, 90, 170, 120, (120, 200, 160))
    midpoint_line_high_slope(30, 140, 65, 250, (220, 150, 90))
    draw_line(30, 270, 160, 300, (190, 120, 220))

    draw_hermite_curve((740, 80), (-140, 40), (940, 180), (-110, 120), 50, (130, 190, 255))

    convex_fill([(880, 680), (950, 695), (935, 750), (865, 735)], (255, 140, 60))
    general_polygon_fill([(50, 680), (110, 660), (145, 715), (95, 755), (45, 725)], (80, 190, 170))


def run() -> None:
    """Open the Pygame window and return when it is closed."""
    global screen
    pygame.init()
    try:
        screen = pygame.display.set_mode((1050, 820))
        pygame.display.set_caption("2D Solar System")
        clock = pygame.time.Clock()

        # The scene is static, so draw it once instead of every frame.
        screen.fill((12, 16, 30))
        draw_solar_system()

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            pygame.display.flip()
            clock.tick(30)
    finally:
        pygame.quit()


if __name__ == "__main__":
    run()
