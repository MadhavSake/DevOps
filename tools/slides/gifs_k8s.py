"""Animated GIFs for the Kubernetes classes (Week 5)."""
from gifs import (new_frame, node, save, font, NAVY, BLUE, GREEN, RED, ORANGE, GRAY, DARK,
                  MUTED, WHITE)


def _pod(d, x, y, state, label="Pod"):
    colors = {"run": (BLUE, WHITE, label), "run2": (GREEN, WHITE, label), "start": (ORANGE, WHITE, "starting"),
              "term": (GRAY, MUTED, "stopping"), "dead": (RED, WHITE, "deleted"), "new": (ORANGE, WHITE, "new Pod")}
    fill, fg, text = colors[state]
    node(d, x, y, 220, 90, text, fill, fg, 26)


def heal_gif(path):
    """The ReplicaSet replaces a deleted Pod."""
    frames_def = [
        (["run", "run", "run"], "Deployment web: desired 3, actual 3", NAVY),
        (["run", "dead", "run"], "kubectl delete pod: one Pod is gone", RED),
        (["run", "dead", "run"], "The ReplicaSet sees desired 3, actual 2", ORANGE),
        (["run", "start", "run"], "It creates a new Pod. The scheduler picks a node", ORANGE),
        (["run", "run", "run"], "Desired 3, actual 3 again. Nobody had to do anything", GREEN),
    ]
    frames, durations = [], []
    for pods, caption, color in frames_def:
        img, d = new_frame()
        d.rounded_rectangle((60, 60, 1340, 400), radius=22, fill=(238, 242, 248), outline=BLUE, width=4)
        d.text((90, 95), "Deployment web   replicas: 3", font=font("bold", 32), fill=NAVY, anchor="lm")
        for i, st in enumerate(pods):
            _pod(d, 300 + i * 400, 250, st)
        d.text((700, 480), caption, font=font("bold", 32), fill=color, anchor="mm")
        d.text((700, 550), "Self-healing is the reconciliation loop: desired state vs actual state",
               font=font("regular", 24), fill=MUTED, anchor="mm")
        frames.append(img)
        durations.append(1800)
    durations[-1] = 3000
    return save(frames, path, durations)


def rollout_gif(path):
    """A rolling update moves Pods from the old ReplicaSet to the new one."""
    f = [
        (["run", "run", "run"], [], "v1 is running"),
        (["run", "run", "run"], ["start"], "Update to v2: one new Pod starts (maxSurge 1)"),
        (["run", "run", "term"], ["run2"], "v2 is ready, so one v1 Pod stops"),
        (["run", "run"], ["run2", "start"], "Next v2 Pod starts"),
        (["run", "term"], ["run2", "run2"], "Ready, so another v1 Pod stops"),
        (["run"], ["run2", "run2", "start"], "Last v2 Pod starts"),
        (["term"], ["run2", "run2", "run2"], "All v2 Pods are ready"),
        ([], ["run2", "run2", "run2"], "Old ReplicaSet scaled to 0. No downtime"),
    ]
    frames, durations = [], []
    for v1, v2, caption in f:
        img, d = new_frame()
        d.text((60, 60), "ReplicaSet web-v1", font=font("bold", 30), fill=BLUE, anchor="lm")
        d.text((60, 300), "ReplicaSet web-v2", font=font("bold", 30), fill=GREEN, anchor="lm")
        for i, st in enumerate(v1):
            _pod(d, 230 + i * 300, 150, st, "v1")
        for i, st in enumerate(v2):
            _pod(d, 230 + i * 300, 390, st, "v2")
        d.text((700, 530), caption, font=font("bold", 32), fill=DARK, anchor="mm")
        d.text((700, 585), "Pods are replaced a few at a time, only when the new ones are ready",
               font=font("regular", 24), fill=MUTED, anchor="mm")
        frames.append(img)
        durations.append(1600)
    durations[-1] = 3000
    return save(frames, path, durations)
