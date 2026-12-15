"""Animated GIFs for the slide decks, drawn with Pillow (no external images)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1400, 611  # same aspect ratio as the slide image area (11.93 x 5.2 in)

NAVY = (11, 31, 58)
BLUE = (31, 111, 235)
GREEN = (22, 163, 74)
RED = (220, 38, 38)
ORANGE = (234, 138, 14)
GRAY = (226, 232, 240)
DARK = (30, 41, 59)
MUTED = (100, 116, 139)
WHITE = (255, 255, 255)
BG = (248, 250, 252)

_FONT_DIRS = ["C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu", "/Library/Fonts"]


def font(name, size):
    candidates = {
        "regular": ["calibri.ttf", "arial.ttf", "DejaVuSans.ttf"],
        "bold": ["calibrib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"],
        "mono": ["consola.ttf", "cour.ttf", "DejaVuSansMono.ttf"],
    }[name]
    for d in _FONT_DIRS:
        for c in candidates:
            p = os.path.join(d, c)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def new_frame():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def node(d, cx, cy, w, h, text, fill, fg=WHITE, size=30, outline=None):
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2),
                        radius=18, fill=fill, outline=outline, width=3)
    d.text((cx, cy), text, font=font("bold", size), fill=fg, anchor="mm", align="center")


def save(frames, path, durations):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=durations,
                   loop=0, optimize=True)
    return path


# ---------------------------------------------------------------- pipeline
def pipeline_gif(path):
    """Continuous Delivery waits for a human. Continuous Deployment does not."""
    xs = [190, 460, 730, 1000, 1270]
    names = ["Commit", "Build", "Test", "Approve", "Deploy"]
    rows = [(200, "Continuous Delivery: a human approves the release"),
            (450, "Continuous Deployment: every passing change goes live")]
    seg = 5
    frames, durations = [], []

    def pos(s):
        i = min(int(s), 3)
        frac = s - i
        return xs[i] + (xs[i + 1] - xs[i]) * frac

    total = 8 * seg + 12
    for t in range(total + 1):
        if t <= 2 * seg:
            s1 = t / seg
        elif t <= 6 * seg:
            s1 = 2.0
        else:
            s1 = 2 + (t - 6 * seg) / seg
        s1 = min(s1, 4.0)
        s2 = min(t / seg, 4.0)
        img, d = new_frame()
        for r, (cy, label) in enumerate(rows):
            s = s1 if r == 0 else s2
            d.text((60, cy - 105), label, font=font("bold", 30), fill=NAVY)
            for i in range(4):
                d.line((xs[i] + 95, cy, xs[i + 1] - 95, cy), fill=MUTED, width=4)
            for i, (x, n) in enumerate(zip(xs, names)):
                lit = s >= i - 0.01
                if n == "Approve" and r == 1:
                    node(d, x, cy, 190, 90, "skipped\n(automatic)", GRAY, MUTED, 24)
                    continue
                if n == "Approve":
                    waiting = abs(s - 2.0) < 0.01 and t > 2 * seg
                    fill = ORANGE if (lit or waiting) else GRAY
                    txt = "Approve\n(manual)"
                elif n == "Deploy":
                    fill = GREEN if lit else GRAY
                    txt = n
                else:
                    fill = BLUE if lit else GRAY
                    txt = n
                node(d, x, cy, 190, 90, txt, fill, WHITE if lit or fill != GRAY else DARK, 28)
            px = pos(s)
            d.ellipse((px - 14, cy - 76, px + 14, cy - 48), fill=RED, outline=WHITE, width=3)
        if 2 * seg < t <= 6 * seg:
            d.text((1000, 275), "waiting for a human...", font=font("bold", 26),
                   fill=ORANGE, anchor="mm")
        frames.append(img)
        durations.append(90)
    durations[-1] = 2200
    return save(frames, path, durations)


# --------------------------------------------------------------- grep | wc
def pipe_gif(path):
    """grep ERROR app.log | wc -l, shown as lines flowing through two commands."""
    kinds = ["I", "E", "I", "I", "E", "I", "E", "I", "I", "E"]
    names = {"I": "INFO auth", "E": "ERROR payment"}
    file_x, grep_x, wc_x, y = 300, 640, 1010, 330
    speed, gap = 40, 5
    frames, durations = [], []
    total = len(kinds) * gap + (wc_x - file_x) // speed + 14
    for t in range(total):
        img, d = new_frame()
        d.text((700, 40), "grep ERROR app.log | wc -l", font=font("mono", 40),
               fill=NAVY, anchor="mm")
        # file
        d.rounded_rectangle((40, 190, file_x, 470), radius=18, fill=WHITE, outline=MUTED, width=3)
        d.text((170, 215), "app.log", font=font("bold", 30), fill=NAVY, anchor="mm")
        for k in range(6):
            col = RED if k % 3 == 1 else MUTED
            d.rounded_rectangle((70, 260 + k * 33, 270 - (k % 3) * 25, 280 + k * 33),
                                radius=6, fill=col)
        # moving lines are drawn first, so the command boxes hide them as they pass through
        count = 0
        for i, kind in enumerate(kinds):
            start = i * gap
            if t < start:
                continue
            x = file_x + 80 + (t - start) * speed
            if kind == "I" and x >= grep_x:
                continue
            if kind == "E" and x >= wc_x + 90:
                count += 1
                continue
            color = RED if kind == "E" else (96, 165, 250)
            d.rounded_rectangle((x - 75, y - 17, x + 75, y + 17), radius=8, fill=color)
            d.text((x, y), names[kind], font=font("bold", 20), fill=WHITE, anchor="mm")
        node(d, grep_x, y, 220, 260, "grep\nERROR", BLUE, size=34)
        node(d, wc_x + 130, y, 260, 260, "wc -l", NAVY, size=34)
        d.text((grep_x, y + 165), "keeps only ERROR lines", font=font("regular", 24),
               fill=MUTED, anchor="mm")
        d.text((wc_x + 130, y + 165), "counts the lines", font=font("regular", 24),
               fill=MUTED, anchor="mm")
        d.text((wc_x + 130, y + 60), str(count), font=font("bold", 60), fill=WHITE, anchor="mm")
        d.text((700, 560), "INFO lines are dropped by grep. ERROR lines reach wc, which counts them.",
               font=font("regular", 26), fill=DARK, anchor="mm")
        frames.append(img)
        durations.append(80)
    durations[-1] = 2200
    return save(frames, path, durations)


# ------------------------------------------------------------------ chmod
def chmod_gif(path):
    modes = [
        ("644", "rw-r--r--", "Normal files", GREEN),
        ("755", "rwxr-xr-x", "Scripts and programs", GREEN),
        ("750", "rwxr-x---", "Shared with the group, closed to others", GREEN),
        ("600", "rw-------", "Private files such as SSH keys", GREEN),
        ("777", "rwxrwxrwx", "Anyone can change it. Avoid this.", RED),
    ]
    frames, durations = [], []
    groups = ["owner", "group", "others"]
    for mode, sym, note, color in modes:
        img, d = new_frame()
        d.text((700, 60), f"chmod {mode} file", font=font("mono", 64), fill=NAVY, anchor="mm")
        for gi in range(3):
            gx = 250 + gi * 400
            d.text((gx + 100, 150), groups[gi], font=font("bold", 34), fill=DARK, anchor="mm")
            for bi, letter in enumerate("rwx"):
                on = sym[gi * 3 + bi] != "-"
                x0 = gx + bi * 70
                d.rounded_rectangle((x0, 200, x0 + 60, 270), radius=10,
                                    fill=color if on else GRAY)
                d.text((x0 + 30, 235), letter, font=font("bold", 36),
                       fill=WHITE if on else MUTED, anchor="mm")
            digit = mode[gi]
            d.text((gx + 100, 320), f"= {digit}", font=font("bold", 44), fill=NAVY, anchor="mm")
        d.text((700, 430), sym, font=font("mono", 56), fill=color, anchor="mm")
        d.text((700, 510), note, font=font("bold", 36), fill=color, anchor="mm")
        d.text((700, 570), "r = 4   w = 2   x = 1", font=font("regular", 26), fill=MUTED, anchor="mm")
        frames.append(img)
        durations.append(1800)
    return save(frames, path, durations)


# ----------------------------------------------------------------- report
def report_gif(path):
    commands = ["uname -r ; uptime -p", "df -h", "getent group sudo",
                "find . -perm -o+w", "grep -c ERROR app.log", "your analysis"]
    sections = [
        ("== 1. System ==", "kernel 5.15, up 2 hours"),
        ("== 2. Disk ==", "/ is 62% used"),
        ("== 3. Users ==", "sudo: alice, bob"),
        ("== 4. Permissions ==", "keys/test.pem is mode 644"),
        ("== 5. Logs ==", "ERROR lines: 43"),
        ("== 6. Findings ==", "(you write this part)"),
    ]
    frames, durations = [], []
    for step in range(1, 7):
        img, d = new_frame()
        d.text((300, 40), "Commands", font=font("bold", 34), fill=NAVY, anchor="mm")
        d.text((1000, 40), "audit-report.txt", font=font("bold", 34), fill=NAVY, anchor="mm")
        d.rounded_rectangle((40, 80, 600, 590), radius=18, fill=WHITE, outline=MUTED, width=3)
        d.rounded_rectangle((650, 80, 1360, 590), radius=18, fill=WHITE, outline=MUTED, width=3)
        for i, c in enumerate(commands):
            y = 130 + i * 78
            active = i == step - 1
            done = i < step - 1
            fill = BLUE if active else (GRAY if done else WHITE)
            d.rounded_rectangle((70, y - 28, 570, y + 28), radius=12, fill=fill,
                                outline=MUTED if not active else BLUE, width=2)
            d.text((90, y), f"$ {c}", font=font("mono", 26),
                   fill=WHITE if active else (DARK if done else MUTED), anchor="lm")
        y = 125
        for i in range(step):
            head, body = sections[i]
            color = ORANGE if i == 5 else NAVY
            d.text((680, y), head, font=font("mono", 26), fill=color, anchor="lm")
            d.text((700, y + 38), body, font=font("mono", 24), fill=DARK, anchor="lm")
            y += 78
        frames.append(img)
        durations.append(1300)
    durations[-1] = 2500
    return save(frames, path, durations)


# ---------------------------------------------------------------- signals
def signal_gif(path):
    """SIGTERM lets a process clean up. SIGKILL does not."""
    rows = [
        (170, "kill 1234", "SIGTERM (15): please stop",
         ["signal received", "saving data...", "closing connections...", "stopped cleanly (exit 0)"],
         [BLUE, ORANGE, ORANGE, GREEN]),
        (430, "kill -9 1234", "SIGKILL (9): stop now",
         ["signal received", "killed immediately", "killed immediately", "killed immediately"],
         [BLUE, RED, RED, RED]),
    ]
    frames, durations = [], []
    for step in range(6):
        img, d = new_frame()
        for cy, cmd, title, stages, colors in rows:
            d.text((60, cy - 105), title, font=font("bold", 32), fill=NAVY)
            node(d, 230, cy, 300, 80, cmd, NAVY, size=30)
            d.line((380, cy, 560, cy), fill=MUTED, width=5)
            d.polygon([(560, cy - 14), (590, cy), (560, cy + 14)], fill=MUTED)
            s = min(step, 3)
            node(d, 800, cy, 380, 90, "process 1234", colors[s] if s else GRAY,
                 WHITE if s else DARK, 30)
            d.text((1050, cy), stages[s], font=font("bold", 28), fill=colors[s], anchor="lm")
        d.text((700, 560), "SIGTERM lets the program clean up. SIGKILL cannot be caught, so use it last.",
               font=font("regular", 28), fill=DARK, anchor="mm")
        frames.append(img)
        durations.append(1100)
    durations[-1] = 2500
    return save(frames, path, durations)


# ------------------------------------------------------------------- loop
def loop_gif(path):
    """for s in web-1 web-2 db-1 cache-1; do check ...; done"""
    servers = ["web-1", "web-2", "db-1", "cache-1"]
    results = ["OK", "OK", "OK", "DOWN"]
    frames, durations = [], []
    for step in range(len(servers) + 2):
        img, d = new_frame()
        d.rounded_rectangle((60, 30, 1340, 130), radius=14, fill=NAVY)
        d.text((90, 80), "for s in web-1 web-2 db-1 cache-1; do check \"$s\"; done",
               font=font("mono", 34), fill=(226, 232, 240), anchor="lm")
        for i, name in enumerate(servers):
            cx = 230 + i * 313
            done = step > i
            active = step == i + 0 and step < len(servers)
            if done:
                fill = RED if results[i] == "DOWN" else GREEN
            elif active:
                fill = BLUE
            else:
                fill = GRAY
            node(d, cx, 270, 250, 110, name, fill, WHITE if (done or active) else DARK, 34)
            if active:
                d.text((cx, 190), "s = " + name, font=font("mono", 28), fill=BLUE, anchor="mm")
        d.rounded_rectangle((60, 380, 1340, 590), radius=14, fill=WHITE, outline=MUTED, width=3)
        d.text((90, 405), "output", font=font("bold", 24), fill=MUTED, anchor="lm")
        for i in range(min(step, len(servers))):
            color = RED if results[i] == "DOWN" else GREEN
            d.text((90, 450 + i * 34), f"{results[i]:<5}{servers[i]}", font=font("mono", 28),
                   fill=color, anchor="lm")
        if step > len(servers):
            d.text((1300, 560), "exit code 1 (one service DOWN)", font=font("bold", 28),
                   fill=RED, anchor="rm")
        frames.append(img)
        durations.append(1000)
    durations[-1] = 2500
    return save(frames, path, durations)
