"""Animated GIFs for the Docker classes (Week 4)."""
import textwrap

from gifs import (new_frame, node, save, font, W, H, NAVY, BLUE, GREEN, RED, ORANGE, GRAY, DARK,
                  MUTED, WHITE, BG)


def cache_gif(path):
    """Docker build cache: only the layers after the change are rebuilt."""
    layers = ["FROM python:3.12-slim", "COPY requirements.txt .", "RUN pip install -r requirements.txt",
              "COPY app.py .", "CMD [\"gunicorn\", ...]"]
    # state per frame: (title, list of per-layer states, right note, note color)
    frames_def = [
        ("docker build  (first time)", ["built", "todo", "todo", "todo", "todo"], "", MUTED),
        ("docker build  (first time)", ["built", "built", "built", "todo", "todo"], "pip install is slow: about 45 s", ORANGE),
        ("docker build  (first time)", ["built"] * 5, "done in about 48 s", DARK),
        ("you edit app.py", ["built", "built", "built", "changed", "built"], "only app.py changed", RED),
        ("docker build  (second time)", ["cached", "cached", "cached", "rebuilt", "rebuilt"], "done in about 2 s", GREEN),
        ("docker build  (second time)", ["cached", "cached", "cached", "rebuilt", "rebuilt"],
         "Put rarely changing steps first, often changing steps last", NAVY),
    ]
    colors = {"todo": (GRAY, DARK), "built": (BLUE, WHITE), "cached": (GREEN, WHITE),
              "rebuilt": (ORANGE, WHITE), "changed": (RED, WHITE)}
    labels = {"todo": "", "built": "built", "cached": "CACHED", "rebuilt": "rebuilt", "changed": "changed"}
    frames, durations = [], []
    for title, states, note, ncolor in frames_def:
        img, d = new_frame()
        d.text((60, 45), title, font=font("bold", 36), fill=NAVY, anchor="lm")
        for i, (name, st) in enumerate(zip(layers, states)):
            y = 150 + i * 88
            fill, fg = colors[st]
            d.rounded_rectangle((60, y - 34, 900, y + 34), radius=14, fill=fill)
            d.text((90, y), f"{i + 1}  {name}", font=font("mono", 28), fill=fg, anchor="lm")
            if labels[st]:
                d.text((870, y), labels[st], font=font("bold", 26), fill=fg, anchor="rm")
        if note:
            wrapped = "\n".join(textwrap.wrap(note, 20))
            d.multiline_text((1150, 300), wrapped, font=font("bold", 30), fill=ncolor,
                             anchor="mm", align="center", spacing=10)
        frames.append(img)
        durations.append(1500)
    durations[-1] = 3000
    return save(frames, path, durations)


def volume_gif(path):
    """Data inside a container is lost. Data in a volume survives."""
    captions = [
        "1. The container writes color=blue",
        "2. Same data, now we remove the container (docker rm)",
        "3. The container is gone. Only the volume is left",
        "4. A new container starts: no volume = no data. With the volume = data is back",
    ]
    frames, durations = [], []
    for step in range(4):
        img, d = new_frame()
        # row 1: no volume
        d.text((60, 55), "Without a volume", font=font("bold", 32), fill=RED, anchor="lm")
        if step <= 1:
            node(d, 330, 170, 420, 100, "container r1", BLUE, size=28)
            d.rounded_rectangle((240, 195, 420, 225), radius=8, fill=WHITE)
            d.text((330, 210), "color=blue", font=font("mono", 22), fill=DARK, anchor="mm")
        elif step == 2:
            node(d, 330, 170, 420, 100, "container removed", GRAY, MUTED, 28)
        else:
            node(d, 330, 170, 420, 100, "container r1 (new)", BLUE, size=28)
            d.rounded_rectangle((240, 195, 420, 225), radius=8, fill=WHITE)
            d.text((330, 210), "(nil)  data lost", font=font("mono", 22), fill=RED, anchor="mm")
        # row 2: volume
        d.text((60, 335), "With a volume", font=font("bold", 32), fill=GREEN, anchor="lm")
        if step <= 1:
            node(d, 330, 450, 420, 100, "container r2", BLUE, size=28)
            d.line((540, 450, 860, 450), fill=MUTED, width=5)
        elif step == 3:
            node(d, 330, 450, 420, 100, "container r2 (new)", BLUE, size=28)
            d.line((540, 450, 860, 450), fill=GREEN, width=5)
        else:
            node(d, 330, 450, 420, 100, "container removed", GRAY, MUTED, 28)
        node(d, 1100, 450, 420, 110, "volume redis-data", NAVY, size=28)
        d.rounded_rectangle((1000, 478, 1200, 508), radius=8, fill=WHITE)
        d.text((1100, 493), "color=blue", font=font("mono", 22), fill=GREEN if step == 3 else DARK, anchor="mm")
        d.text((700, 585), captions[step], font=font("bold", 27), fill=DARK, anchor="mm")
        frames.append(img)
        durations.append(2200)
    durations[-1] = 3200
    return save(frames, path, durations)
