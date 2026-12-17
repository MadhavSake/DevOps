"""Animated GIFs for Week 8 (Python and cloud migration)."""
from gifs import (new_frame, node, save, font, NAVY, BLUE, GREEN, RED, ORANGE, GRAY, DARK,
                  MUTED, WHITE)


def counter_gif(path):
    """Log lines flow into a dictionary of counts (the Counter pattern)."""
    lines = ["INFO auth", "ERROR payment", "INFO orders", "WARN orders", "ERROR payment", "INFO auth"]
    colors = {"INFO": BLUE, "ERROR": RED, "WARN": ORANGE}
    frames, durations = [], []
    counts = {}
    for step in range(len(lines) + 1):
        img, d = new_frame()
        d.text((60, 40), "for line in lines:   levels[line.split()[0]] += 1", font=font("mono", 32),
               fill=NAVY, anchor="lm")
        # the log on the left
        d.rounded_rectangle((60, 100, 560, 560), radius=18, fill=WHITE, outline=MUTED, width=3)
        d.text((90, 130), "log", font=font("bold", 28), fill=MUTED, anchor="lm")
        for i, text in enumerate(lines):
            level = text.split()[0]
            y = 190 + i * 62
            current = i == step - 1
            fill = colors[level] if current else GRAY
            d.rounded_rectangle((90, y - 24, 530, y + 24), radius=10, fill=fill)
            d.text((110, y), text, font=font("mono", 26), fill=WHITE if current else DARK, anchor="lm")
        # the dictionary on the right
        if step > 0:
            level = lines[step - 1].split()[0]
            counts[level] = counts.get(level, 0) + 1
        d.rounded_rectangle((700, 100, 1340, 560), radius=18, fill=WHITE, outline=NAVY, width=3)
        d.text((730, 130), "levels = Counter()", font=font("bold", 28), fill=NAVY, anchor="lm")
        for i, level in enumerate(["INFO", "WARN", "ERROR"]):
            y = 230 + i * 90
            n = counts.get(level, 0)
            d.text((740, y), f"{level}", font=font("mono", 32), fill=colors[level], anchor="lm")
            d.rounded_rectangle((920, y - 26, 920 + n * 90, y + 26), radius=10, fill=colors[level])
            d.text((1310, y), str(n), font=font("bold", 36), fill=NAVY, anchor="rm")
        if step > 0:
            d.line((540, 190 + (step - 1) * 62, 700, 300), fill=MUTED, width=4)
        frames.append(img)
        durations.append(1200)
    durations[-1] = 3000
    return save(frames, path, durations)


def traffic_gif(path):
    """A gradual cutover: 100/0, 90/10, 50/50, 0/100, and a rollback."""
    steps = [
        (100, 0, "Start: all users reach the on-prem system", NAVY),
        (90, 10, "Canary: 10 percent to the cloud. Watch errors and latency", ORANGE),
        (50, 50, "Healthy? Move to 50 percent", ORANGE),
        (0, 100, "Cutover complete: the cloud serves everyone", GREEN),
        (100, 0, "Rollback is one action: shift traffic back", RED),
    ]
    frames, durations = [], []
    for onprem, cloud, caption, color in steps:
        img, d = new_frame()
        node(d, 150, 300, 220, 110, "Users", NAVY, size=32)
        node(d, 560, 300, 240, 110, "Router\n(weights)", BLUE, size=28)
        node(d, 1150, 130, 360, 120, f"On-prem  {onprem}%", MUTED, size=34)
        node(d, 1150, 470, 360, 120, f"Cloud  {cloud}%", GREEN, size=34)
        d.line((260, 300, 440, 300), fill=MUTED, width=6)
        for target_y, share in ((130, onprem), (470, cloud)):
            width = 3 + int(share / 100 * 16)
            lcolor = MUTED if share else (210, 214, 220)
            d.line((680, 300, 970, target_y), fill=lcolor, width=width if share else 3)
        d.text((700, 560), caption, font=font("bold", 30), fill=color, anchor="mm")
        frames.append(img)
        durations.append(2100)
    durations[-1] = 3200
    return save(frames, path, durations)
