import sys, math, random, subprocess, importlib.util

# Install Pygame automatically if it is missing.
if importlib.util.find_spec("pygame") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])

import pygame

pygame.init()
W, H = 1280, 800
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("3D Solar System - Pygame")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20, bold=True)
small = pygame.font.SysFont("Arial", 14)

PLANETS = [
    ("Mercury", 75, 5, (160,153,143), 1.60),
    ("Venus", 112, 9, (218,174,105), 1.17),
    ("Earth", 154, 10, (55,112,230), 1.00),
    ("Mars", 195, 8, (205,78,48), .80),
    ("Jupiter", 255, 22, (202,158,116), .43),
    ("Saturn", 315, 18, (220,198,145), .32),
    ("Uranus", 370, 14, (112,205,210), .23),
    ("Neptune", 425, 14, (65,100,220), .17),
]
random.seed(12)
stars = [(random.randrange(W), random.randrange(H), random.choice((1,1,1,2)),
          random.randint(90,220), random.random()*math.tau) for _ in range(300)]

yaw, pitch, zoom = 0.0, .30, 1.0
elapsed, speed, paused = 0.0, 1.0, False
dragging = False
labels = True

def rotate(x, y, z):
    cy, sy = math.cos(yaw), math.sin(yaw)
    x, z = x*cy-z*sy, x*sy+z*cy
    cp, sp = math.cos(pitch), math.sin(pitch)
    return x, y*cp-z*sp, y*sp+z*cp

def project(x, y, z):
    x, y, z = rotate(x,y,z)
    depth = 900 + z
    if depth < 80: return None
    f = 900/depth*zoom
    return int(W/2+x*f), int(H/2-y*f), f

def orbit(radius):
    pts=[]
    for i in range(181):
        a=math.tau*i/180
        p=project(math.cos(a)*radius,0,math.sin(a)*radius)
        if p: pts.append((p[0],p[1]))
    if len(pts)>1: pygame.draw.lines(screen,(37,48,75),False,pts,1)

def sphere(x,y,r,c):
    r=max(2,int(r))
    pygame.draw.circle(screen,tuple(int(v*.40) for v in c),(x,y),r)
    if r>3:
        pygame.draw.circle(screen,tuple(int(min(255,v*.78)) for v in c),
                           (x-r//5,y-r//6),max(1,int(r*.82)))
        pygame.draw.circle(screen,c,(x-r//4,y-r//4),max(1,int(r*.65)))
        pygame.draw.circle(screen,tuple(min(255,int(v*1.4)) for v in c),
                           (x-r//3,y-r//3),max(1,int(r*.18)))

def draw_sun(t):
    pulse=1+.035*math.sin(t*2.2)
    for r,a in ((85,12),(68,18),(52,25)):
        glow=pygame.Surface((r*2,r*2),pygame.SRCALPHA)
        pygame.draw.circle(glow,(255,142,30,a),(r,r),r)
        screen.blit(glow,(W//2-r,H//2-r))
    pygame.draw.circle(screen,(240,105,20),(W//2,H//2),int(36*pulse))
    pygame.draw.circle(screen,(255,164,42),(W//2-2,H//2-2),int(33*pulse))
    pygame.draw.circle(screen,(255,225,140),(W//2-10,H//2-10),9)

def text(s,x,y,color=(220,230,248),f=small):
    screen.blit(f.render(s,True,color),(x,y))

running=True
while running:
    dt=clock.tick(60)/1000
    if not paused: elapsed += dt*speed

    for e in pygame.event.get():
        if e.type==pygame.QUIT: running=False
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_ESCAPE: running=False
            elif e.key==pygame.K_SPACE: paused=not paused
            elif e.key==pygame.K_UP: speed=min(8,speed+.25)
            elif e.key==pygame.K_DOWN: speed=max(0,speed-.25)
            elif e.key in (pygame.K_EQUALS,pygame.K_PLUS,pygame.K_KP_PLUS): zoom=min(1.8,zoom+.1)
            elif e.key in (pygame.K_MINUS,pygame.K_KP_MINUS): zoom=max(.55,zoom-.1)
            elif e.key==pygame.K_l: labels=not labels
            elif e.key==pygame.K_r: yaw,pitch,zoom=0,.30,1
        elif e.type==pygame.MOUSEBUTTONDOWN:
            if e.button==1: dragging=True
            elif e.button==4: zoom=min(1.8,zoom+.08)
            elif e.button==5: zoom=max(.55,zoom-.08)
        elif e.type==pygame.MOUSEBUTTONUP and e.button==1: dragging=False
        elif e.type==pygame.MOUSEMOTION and dragging:
            yaw += e.rel[0]*.006
            pitch=max(-.65,min(1.0,pitch+e.rel[1]*.004))

    screen.fill((3,5,18))
    for x,y,r,b,phase in stars:
        v=int(b*(.72+.28*math.sin(elapsed*1.8+phase)))
        pygame.draw.circle(screen,(v,v,min(255,v+20)),(x,y),r)

    for p in PLANETS: orbit(p[1])
    draw_sun(elapsed)

    positions=[]
    for i,p in enumerate(PLANETS):
        name,orb,rad,col,sp=p
        a=elapsed*sp+i*.42
        wx,wz=math.cos(a)*orb,math.sin(a)*orb
        positions.append((rotate(wx,0,wz)[2],p,wx,wz))
    positions.sort(key=lambda q:q[0],reverse=True)

    for depth,p,wx,wz in positions:
        name,orb,rad,col,sp=p
        q=project(wx,0,wz)
        if not q: continue
        x,y,f=q
        pr=max(2,int(rad*f))
        if name=="Saturn":
            rw,rh=max(5,int(pr*2.15)),max(3,int(pr*.72))
            rect=pygame.Rect(0,0,rw*2,rh*2); rect.center=(x,y)
            pygame.draw.ellipse(screen,(125,111,82),rect,2)
            pygame.draw.ellipse(screen,(184,163,119),rect.inflate(-max(4,pr//2),-max(2,pr//4)),1)
        sphere(x,y,pr,col)
        if name=="Earth":
            ma=elapsed*2.4
            moon=project(wx+math.cos(ma)*18,0,wz+math.sin(ma)*18)
            if moon: pygame.draw.circle(screen,(180,188,205),(moon[0],moon[1]),max(2,int(3*moon[2])))
        if labels and pr>=4: text(name,x+pr+5,y-8,(205,215,235))

    screen.blit(font.render("3D SOLAR SYSTEM",True,(238,242,255)),(24,20))
    status="PAUSED" if paused else "RUNNING"
    text(f"Simulation: {status}    Speed: {speed:.2f}x",27,57,(160,190,230))
    panel=pygame.Surface((285,164),pygame.SRCALPHA); panel.fill((8,13,32,190))
    screen.blit(panel,(W-305,18))
    controls=["LEFT MOUSE DRAG : Rotate view","MOUSE WHEEL / +/- : Zoom",
              "SPACE : Pause / Resume","UP / DOWN : Change speed",
              "L : Show / hide planet names","R : Reset camera","ESC : Exit"]
    for i,line in enumerate(controls): text(line,W-293,28+i*22,(195,207,230))
    text("Planet sizes and distances are stylized, not to scale.",24,H-27,(105,125,160))
    pygame.display.flip()

pygame.quit()
sys.exit()

