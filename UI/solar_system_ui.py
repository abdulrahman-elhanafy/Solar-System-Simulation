import pygame
import sys
import math

# ==========================================
# 1. إعدادات Pygame والنافذة
# ==========================================
WIDTH, HEIGHT = 1000, 650
MAXENTRIES = HEIGHT
MAXINT = 10**9

screen = None

# الألوان
BG_COLOR = (10, 14, 26)
PANEL_COLOR = (22, 30, 50)
BTN_COLOR = (37, 99, 235)
BTN_HOVER = (59, 130, 246)
BTN_SELECTED = (16, 185, 129)
BORDER_COLOR = (148, 163, 184)
TEXT_COLOR = (248, 250, 252)
SUBTEXT_COLOR = (148, 163, 184)

# الخطوط
title_font = None
header_font = None
btn_font = None
small_font = None


# ==========================================
# 2. الدوال الأساسية وخوارزميات المحاضرات
# ==========================================
def round_(val):
    return int(round(val))


def set_pixel(x, y, color):
    ix, iy = int(x), int(y)
    if 0 <= ix < WIDTH and 0 <= iy < HEIGHT:
        screen.set_at((ix, iy), color)


# --- [A] خوارزمية رسم الخطوط (Simple DDA) ---
def simple_dda(xs, ys, xe, ye, color):
    xs, ys, xe, ye = int(round(xs)), int(round(ys)), int(round(xe)), int(round(ye))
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
        while x != xe:
            x += xinc
            y += yinc
            set_pixel(x, round_(y), color)
    else:
        y = ys
        yinc = 1 if dy > 0 else -1
        x = float(xs)
        xinc = (dx / dy) * yinc
        while y != ye:
            x += xinc
            y += yinc
            set_pixel(round_(x), y, color)


def draw_line_generic(p0, p1, color):
    simple_dda(p0[0], p0[1], p1[0], p1[1], color)


# --- [B] التماثل ورسم الدائرة (Bresenham Circle) ---
def draw_8_points(xc, yc, x, y, color):
    set_pixel(xc + x, yc + y, color)
    set_pixel(xc - x, yc + y, color)
    set_pixel(xc - x, yc - y, color)
    set_pixel(xc + x, yc - y, color)
    set_pixel(xc + y, yc + x, color)
    set_pixel(xc - y, yc + x, color)
    set_pixel(xc - y, yc - x, color)
    set_pixel(xc + y, yc - x, color)


def circle_bresenham(xc, yc, R, color, filled=False):
    x, y = 0, R
    d = 1 - R
    draw_8_points(xc, yc, x, y, color)
    if filled:
        simple_dda(xc - x, yc + y, xc + x, yc + y, color)
        simple_dda(xc - x, yc - y, xc + x, yc - y, color)
        simple_dda(xc - y, yc + x, xc + y, yc + x, color)
        simple_dda(xc - y, yc - x, xc + y, yc - x, color)

    while x < y:
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
        draw_8_points(xc, yc, x, y, color)
        if filled:
            simple_dda(xc - x, yc + y, xc + x, yc + y, color)
            simple_dda(xc - x, yc - y, xc + x, yc - y, color)
            simple_dda(xc - y, yc + x, xc + y, yc + x, color)
            simple_dda(xc - y, yc - x, xc + y, yc - x, color)


# --- [C] خوارزمية القطع الناقص (Midpoint Ellipse) ---
def draw_4_points(xc, yc, x, y, color):
    set_pixel(xc + x, yc + y, color)
    set_pixel(xc - x, yc + y, color)
    set_pixel(xc - x, yc - y, color)
    set_pixel(xc + x, yc - y, color)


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


# --- [D] منحنيات Hermite (لزينة شاشة البداية) ---
HERMITE_BASIS = [
    [2, 1, -2, 1],
    [-3, -2, 3, -1],
    [0, 1, 0, 0],
    [1, 0, 0, 0],
]


def mat_vec_mul(M, v):
    n = len(v)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]


def dot_product(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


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
        vt = [t ** 3, t ** 2, t, 1.0]
        x = dot_product(xcoeff, vt)
        y = dot_product(ycoeff, vt)
        if prev is not None:
            draw_line_generic(prev, (x, y), color)
        prev = (x, y)


# --- [E] تعبئة المضلعات (Convex Polygon Fill) لرسم الأزرار واللوحات ---
def init_entries():
    return [[MAXINT, -MAXINT] for _ in range(MAXENTRIES)]


def scan_edge(v1, v2, table):
    if v1[1] == v2[1]:
        return
    if v1[1] > v2[1]:
        v1, v2 = v2, v1
    minv = (v2[0] - v1[0]) / (v2[1] - v1[1])
    x = float(v1[0])
    y = int(v1[1])
    while y < int(v2[1]):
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
        if xmin <= xmax:
            for x in range(xmin, xmax + 1):
                set_pixel(x, y, color)


def convex_fill(polygon, color):
    table = init_entries()
    v1 = polygon[-1]
    for v2 in polygon:
        scan_edge(v1, v2, table)
        v1 = v2
    draw_scan_lines(table, color)


# ==========================================
# 3. دوال مساعدة لبناء عناصر الواجهة (UI)
# ==========================================
def draw_cg_button(rect, text, mouse_pos, is_selected=False, custom_color=None):
    """رسم زر وتلوينه باستخدام convex_fill وإطار simple_dda"""
    if custom_color:
        fill_col = custom_color
    elif is_selected:
        fill_col = BTN_SELECTED
    elif rect.collidepoint(mouse_pos):
        fill_col = BTN_HOVER
    else:
        fill_col = BTN_COLOR

    # نقاط المضلع الخاص بالزر (مع شطف بسيط للزوايا لإعطائه شكلاً هندسياً)
    c = 8
    x, y, w, h = rect.x, rect.y, rect.width, rect.height
    poly = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]

    # تعبئة الزر بخوارزمية Scanline
    convex_fill(poly, fill_col)

    # رسم حدود الزر بخوارزمية DDA
    for i in range(len(poly)):
        p1 = poly[i]
        p2 = poly[(i + 1) % len(poly)]
        simple_dda(p1[0], p1[1], p2[0], p2[1], BORDER_COLOR)

    # كتابة النص في المنتصف
    txt_surf = btn_font.render(text, True, TEXT_COLOR)
    screen.blit(txt_surf, txt_surf.get_rect(center=rect.center))


# ==========================================
# 4. بيانات الكواكب وأزرار الشاشات
# ==========================================
PLANETS = [
    {"name": "Sun", "color": (250, 204, 21), "r": 18, "ring": False},
    {"name": "Mercury", "color": (168, 162, 158), "r": 10, "ring": False},
    {"name": "Venus", "color": (251, 191, 36), "r": 13, "ring": False},
    {"name": "Earth", "color": (56, 189, 248), "r": 14, "ring": False},
    {"name": "Mars", "color": (239, 68, 68), "r": 12, "ring": False},
    {"name": "Jupiter", "color": (217, 119, 6), "r": 20, "ring": False},
    {"name": "Saturn", "color": (234, 179, 8), "r": 16, "ring": True},
    {"name": "Uranus", "color": (34, 211, 238), "r": 15, "ring": False},
    {"name": "Neptune", "color": (59, 130, 246), "r": 15, "ring": False},
]

# ==========================================
# 5. دوال رسم الشاشات
# ==========================================
def render_start_screen(mouse_pos):
    screen.fill(BG_COLOR)

    # رسم زينة مدارية باستخدام Midpoint Ellipse و Bresenham Circle
    cx, cy = WIDTH // 2, 220
    circle_bresenham(cx, cy, 32, (250, 204, 21), filled=True)
    ellipse_midpoint(cx, cy, 130, 45, (71, 85, 105))
    ellipse_midpoint(cx, cy, 210, 75, (71, 85, 105))
    circle_bresenham(cx + 130, cy, 8, (56, 189, 248), filled=True)
    circle_bresenham(cx - 210, cy, 10, (239, 68, 68), filled=True)

    # رسم منحنى Hermite كزينة سفلية
    draw_hermite_curve((80, 580), (200, -120), (920, 580), (200, 120), 40, (56, 189, 248))

    # العناوين
    title_surf = title_font.render("SOLAR SYSTEM EXPLORER", True, TEXT_COLOR)
    screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, 325)))

    sub_surf = small_font.render("2D & 3D Graphics Simulation - User Interface", True, SUBTEXT_COLOR)
    screen.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, 368)))

    # الأزرار
    draw_cg_button(btn_start, "START EXPLORING", mouse_pos)
    draw_cg_button(btn_exit_start, "EXIT", mouse_pos, custom_color=(185, 28, 28))


def render_menu_screen(mouse_pos, selected_planet, selected_mode, status_msg):
    screen.fill(BG_COLOR)

    # العنوان العلوي
    header_surf = header_font.render("Select a Planet & Simulation Mode", True, TEXT_COLOR)
    screen.blit(header_surf, (60, 45))
    simple_dda(60, 85, 920, 85, BORDER_COLOR)

    # عنوان قائمة الكواكب
    list_lbl = small_font.render("1. PLANETS LIST (Click to Select):", True, SUBTEXT_COLOR)
    screen.blit(list_lbl, (60, 115))

    # رسم بطاقات الكواكب
    for idx, planet in enumerate(PLANETS):
        rect = planet_rects[idx]
        is_sel = (selected_planet == planet["name"])
        bg = (30, 58, 95) if is_sel else (28, 38, 62) if rect.collidepoint(mouse_pos) else PANEL_COLOR
        border = BTN_SELECTED if is_sel else BORDER_COLOR

        # تعبئة البطاقة بـ convex_fill
        poly = [(rect.x, rect.y), (rect.right, rect.y), (rect.right, rect.bottom), (rect.x, rect.bottom)]
        convex_fill(poly, bg)

        # إطار البطاقة بـ simple_dda
        for i in range(4):
            simple_dda(poly[i][0], poly[i][1], poly[(i + 1) % 4][0], poly[(i + 1) % 4][1], border)

        # رسم أيقونة الكوكب بـ circle_bresenham
        px, py = rect.centerx, rect.centery - 15
        circle_bresenham(px, py, planet["r"], planet["color"], filled=True)

        # رسم حلقة زحل بـ ellipse_midpoint
        if planet["ring"]:
            ellipse_midpoint(px, py, planet["r"] + 12, 6, (253, 224, 71))

        # اسم الكوكب
        name_surf = btn_font.render(planet["name"], True, TEXT_COLOR)
        screen.blit(name_surf, name_surf.get_rect(center=(rect.centerx, rect.bottom - 25)))

    # لوحة التحكم اليمنى (الأزرار)
    mode_lbl = small_font.render("2. CHOOSE VIEW MODE:", True, SUBTEXT_COLOR)
    screen.blit(mode_lbl, (620, 145))

    draw_cg_button(btn_mode_2d, "2D ORBITS VIEW", mouse_pos, is_selected=(selected_mode == "2D"))
    draw_cg_button(btn_mode_3d, "3D SPHERES VIEW", mouse_pos, is_selected=(selected_mode == "3D"))

    draw_cg_button(btn_launch, "LAUNCH SIMULATION", mouse_pos, custom_color=(14, 116, 144))
    draw_cg_button(btn_back, "BACK TO START", mouse_pos, custom_color=(71, 85, 105))

    # شريط الحالة بالأسفل (يوضح الاختيار الحالي للربط مع باقي الفريق)
    status_surf = small_font.render(status_msg, True, (52, 211, 153))
    screen.blit(status_surf, (60, 600))


# ==========================================
# 6. الحلقة الرئيسية (Main Loop)
# ==========================================
def run_ui():
    global screen, title_font, header_font, btn_font, small_font
    global btn_start, btn_exit_start, btn_mode_2d, btn_mode_3d, btn_launch, btn_back, planet_rects

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Solar System - Step 7: UI (Computer Graphics Algorithms)")
    title_font = pygame.font.SysFont("arial", 42, bold=True)
    header_font = pygame.font.SysFont("arial", 24, bold=True)
    btn_font = pygame.font.SysFont("arial", 20, bold=True)
    small_font = pygame.font.SysFont("arial", 16)

    # أزرار شاشة البداية
    btn_start = pygame.Rect(WIDTH // 2 - 130, 410, 260, 55)
    btn_exit_start = pygame.Rect(WIDTH // 2 - 130, 485, 260, 50)
    
    # أزرار القائمة الرئيسية
    btn_mode_2d = pygame.Rect(620, 180, 300, 55)
    btn_mode_3d = pygame.Rect(620, 255, 300, 55)
    btn_launch = pygame.Rect(620, 360, 300, 65)
    btn_back = pygame.Rect(620, 450, 300, 50)
    
    # إنشاء مستطيلات قائمة الكواكب (شبكة 3×3)
    planet_rects = []
    start_x, start_y = 60, 150
    card_w, card_h = 160, 130
    gap = 18
    
    for idx in range(len(PLANETS)):
        row = idx // 3
        col = idx % 3
        rx = start_x + col * (card_w + gap)
        ry = start_y + row * (card_h + gap)
        planet_rects.append(pygame.Rect(rx, ry, card_w, card_h))

    current_screen = "START"
    selected_planet = "Earth"
    selected_mode = "2D"
    status_msg = f"Ready | Selected Planet: {selected_planet} | Mode: {selected_mode}"

    clock = pygame.time.Clock()
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if current_screen == "START":
                    if btn_start.collidepoint(mouse_pos):
                        current_screen = "MENU"
                    elif btn_exit_start.collidepoint(mouse_pos):
                        running = False

                elif current_screen == "MENU":
                    # فحص الضغط على أي كوكب في القائمة
                    for idx, rect in enumerate(planet_rects):
                        if rect.collidepoint(mouse_pos):
                            selected_planet = PLANETS[idx]["name"]
                            status_msg = f"Selected Planet: {selected_planet} | Mode: {selected_mode}"

                    # فحص أزرار الأوضاع والتحكم
                    if btn_mode_2d.collidepoint(mouse_pos):
                        selected_mode = "2D"
                        status_msg = f"Selected Planet: {selected_planet} | Mode: {selected_mode}"
                    elif btn_mode_3d.collidepoint(mouse_pos):
                        selected_mode = "3D"
                        status_msg = f"Selected Planet: {selected_planet} | Mode: {selected_mode}"
                    elif btn_back.collidepoint(mouse_pos):
                        current_screen = "START"
                    elif btn_launch.collidepoint(mouse_pos):
                        return selected_mode, selected_planet

        if current_screen == "START":
            render_start_screen(mouse_pos)
        elif current_screen == "MENU":
            render_menu_screen(mouse_pos, selected_planet, selected_mode, status_msg)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    return None


if __name__ == "__main__":
    run_ui()
