"""Animated GIFs for Kubernetes Week 6 (readiness routing and HPA scaling)."""
import math

from gifs import (new_frame, node, save, font, NAVY, BLUE, GREEN, RED, ORANGE, GRAY, DARK,
                  MUTED, WHITE)


def readiness_gif(path):
    """A Pod that fails readiness is removed from the Service, and is not restarted."""
    cx_client, cx_svc, cx_pod = 160, 560, 1130
    ys = [130, 300, 470]
    # (states of the three Pods, caption, caption color)
    frames_def = [
        (["ready", "ready", "ready"], "3 Pods are Ready. The Service sends traffic to all of them", NAVY),
        (["ready", "ready", "notready"], "Pod 3 fails its readiness probe: READY 0/1", RED),
        (["ready", "ready", "notready"], "It leaves the endpoints. Traffic goes to Ready Pods only. No restart", ORANGE),
        (["ready", "ready", "ready"], "The probe passes again. The Pod is added back", GREEN),
    ]
    frames, durations = [], []
    for pods, caption, color in frames_def:
        img, d = new_frame()
        node(d, cx_client, 300, 200, 90, "Client", NAVY, size=30)
        node(d, cx_svc, 300, 240, 120, "Service web", BLUE, size=30)
        d.line((cx_client + 100, 300, cx_svc - 120, 300), fill=MUTED, width=5)
        for y, st in zip(ys, pods):
            ok = st == "ready"
            d.line((cx_svc + 120, 300, cx_pod - 110, y), fill=GREEN if ok else (210, 214, 220),
                   width=6 if ok else 3)
            node(d, cx_pod, y, 220, 90, "Pod  1/1" if ok else "Pod  0/1", GREEN if ok else ORANGE,
                 WHITE, 28)
        d.text((700, 570), caption, font=font("bold", 29), fill=color, anchor="mm")
        frames.append(img)
        durations.append(2000)
    durations[-1] = 3000
    return save(frames, path, durations)


def hpa_gif(path):
    """HPA: more load, more Pods; less load, fewer Pods."""
    # (cpu percent, pods, caption, color)
    frames_def = [
        (30, 2, "Normal load: 2 Pods, CPU 30 percent, target 50 percent", NAVY),
        (90, 2, "Load rises: CPU 90 percent on 2 Pods", RED),
        (90, 4, "HPA: ceil(2 x 90 / 50) = 4. Scales up to 4 Pods", ORANGE),
        (45, 4, "4 Pods share the load: CPU 45 percent. Stable", GREEN),
        (15, 4, "Load drops: CPU 15 percent. The HPA waits (stabilization window)", MUTED),
        (30, 2, "After the window it scales down to 2 Pods", NAVY),
    ]
    frames, durations = [], []
    for cpu, pods, caption, color in frames_def:
        img, d = new_frame()
        d.text((60, 45), "Average CPU (of the request)", font=font("bold", 30), fill=NAVY, anchor="lm")
        d.rounded_rectangle((60, 90, 1340, 170), radius=14, fill=GRAY)
        w = int(1280 * min(cpu, 100) / 100)
        d.rounded_rectangle((60, 90, 60 + w, 170), radius=14, fill=RED if cpu > 50 else GREEN)
        tx = 60 + int(1280 * 0.5)
        d.line((tx, 80, tx, 180), fill=NAVY, width=5)
        d.text((tx, 200), "target 50%", font=font("bold", 24), fill=NAVY, anchor="mm")
        d.text((70 + w, 130), f"{cpu}%", font=font("bold", 36), fill=WHITE if w > 160 else DARK,
               anchor="rm" if w > 160 else "lm")
        d.text((60, 260), f"Pods: {pods}", font=font("bold", 30), fill=NAVY, anchor="lm")
        for i in range(8):
            x = 100 + i * 160
            on = i < pods
            d.rounded_rectangle((x, 310, x + 130, 400), radius=14, fill=BLUE if on else GRAY)
            d.text((x + 65, 355), "Pod" if on else "", font=font("bold", 26), fill=WHITE, anchor="mm")
        d.text((60, 440), "min 2    max 8", font=font("regular", 24), fill=MUTED, anchor="lm")
        d.text((700, 540), caption, font=font("bold", 30), fill=color, anchor="mm")
        frames.append(img)
        durations.append(2000)
    durations[-1] = 3000
    return save(frames, path, durations)
