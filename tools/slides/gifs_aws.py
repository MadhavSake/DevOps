"""Animated GIFs for the AWS classes (Week 7)."""
from gifs import (new_frame, node, save, font, NAVY, BLUE, GREEN, RED, ORANGE, GRAY, DARK,
                  MUTED, WHITE)


def _arrow(d, a, b, color, width=6):
    d.line((a[0], a[1], b[0], b[1]), fill=color, width=width)
    d.ellipse((b[0] - 10, b[1] - 10, b[0] + 10, b[1] + 10), fill=color)


def assume_role_gif(path):
    """An app assumes a role and gets temporary credentials, then S3 checks the permissions."""
    app, sts, s3 = (180, 340), (700, 130), (1220, 340)
    steps = [
        ("1. The app asks STS: AssumeRole(course-s3-reader)", app, sts, "AssumeRole", BLUE, None),
        ("2. STS checks the TRUST policy: is the caller allowed to assume this role?", sts, sts, "trust: yes", ORANGE, None),
        ("3. STS returns temporary credentials: key, secret, token, expires in 15 minutes", sts, app, "temp credentials", GREEN, None),
        ("4. The app calls S3 GetObject with the temporary credentials", app, s3, "GetObject", BLUE, None),
        ("5. S3 and IAM check the PERMISSIONS policy: GetObject is allowed", s3, app, "200 OK", GREEN, None),
        ("6. PutObject is not in the policy, so it is denied (default deny)", s3, app, "403 AccessDenied", RED, None),
    ]
    frames, durations = [], []
    for text, a, b, label, color, _ in steps:
        img, d = new_frame()
        node(d, app[0], app[1], 260, 110, "App", NAVY, size=34)
        node(d, sts[0], sts[1], 260, 100, "AWS STS", BLUE, size=32)
        node(d, s3[0], s3[1], 260, 110, "S3 bucket", NAVY, size=32)
        if a == b:
            d.rounded_rectangle((a[0] - 150, a[1] + 70, a[0] + 150, a[1] + 140), radius=12,
                                fill=WHITE, outline=color, width=4)
            d.text((a[0], a[1] + 105), label, font=font("bold", 30), fill=color, anchor="mm")
        else:
            _arrow(d, a, b, color)
            mx, my = (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
            d.rounded_rectangle((mx - 150, my - 30, mx + 150, my + 30), radius=12, fill=WHITE,
                                outline=color, width=4)
            d.text((mx, my), label, font=font("bold", 26), fill=color, anchor="mm")
        d.text((700, 560), text, font=font("bold", 27), fill=DARK, anchor="mm")
        frames.append(img)
        durations.append(2200)
    durations[-1] = 3200
    return save(frames, path, durations)


def asg_heal_gif(path):
    """An instance fails, the ALB stops sending traffic to it, and the ASG replaces it."""
    alb = (700, 90)
    az = [(380, "AZ a"), (1020, "AZ b")]
    frames_def = [
        (["ok", "ok"], "Two healthy instances. The ALB sends traffic to both", NAVY),
        (["dead", "ok"], "An instance fails (hardware or app crash)", RED),
        (["dead", "ok"], "The ALB health check fails: no more traffic goes to it", ORANGE),
        (["start", "ok"], "The ASG notices (ELB health check) and launches a replacement", ORANGE),
        (["ok", "ok"], "The new instance passes the health check and joins. Desired = 2 again", GREEN),
    ]
    frames, durations = [], []
    for states, caption, color in frames_def:
        img, d = new_frame()
        node(d, alb[0], alb[1], 360, 90, "Application Load Balancer", BLUE, size=28)
        d.rounded_rectangle((120, 190, 1280, 470), radius=22, fill=(238, 242, 248), outline=NAVY, width=3)
        d.text((150, 215), "Auto Scaling group  min 2  desired 2  max 4", font=font("bold", 26),
               fill=NAVY, anchor="lm")
        for (x, zone), st in zip(az, states):
            ok = st == "ok"
            line_color = GREEN if ok else (210, 214, 220)
            d.line((alb[0], alb[1] + 45, x, 320 - 55), fill=line_color, width=6 if ok else 3)
            fill = {"ok": GREEN, "dead": RED, "start": ORANGE}[st]
            text = {"ok": "healthy", "dead": "failed", "start": "launching"}[st]
            node(d, x, 345, 280, 120, f"{zone}\n{text}", fill, WHITE, 28)
        d.text((700, 540), caption, font=font("bold", 29), fill=color, anchor="mm")
        frames.append(img)
        durations.append(2000)
    durations[-1] = 3000
    return save(frames, path, durations)
