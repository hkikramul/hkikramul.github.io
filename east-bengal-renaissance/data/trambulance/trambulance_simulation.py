#!/usr/bin/env python3
"""Trambulance: stability, alley-turning and energy simulation (standard library only).

Run:  python3 trambulance_simulation.py
Writes results.json next to this file and prints the same numbers.

WHAT IS PUBLISHED (trichokro.com and the makers' brochure): body 10 x 4 ft, turning radius 2 m
(van 6 m), range 150 km, energy use 0.15-0.25 kWh/km, 300 W solar giving 1.5-2 kWh/day.
WHAT IS ASSUMED: every mass, height, wheelbase, track and efficiency below. The makers do not
publish these. Replace them with measured values and run again.
The model is quasi-static (rigid body, no suspension roll, no tyre slip, no road roughness), so real
tipping limits will be lower. This is a design-stage estimate, not a road test or a certificate.
"""
import json
import math
import random
from pathlib import Path

G = 9.81
FT = 0.3048
N = 20000
SEED = 2026


def pct(values):
    s = sorted(values)
    return {"p5": s[int(.05 * len(s))], "median": s[len(s) // 2], "p95": s[int(.95 * len(s))]}


# ---------- 1. Tipping: Monte Carlo over the unknown masses and positions ----------
def tip_limit(wheels, track, wheelbase, deck, battery_height, rng):
    """Lateral acceleration (in g) at which the inner wheel lifts.

    Four wheels: a/g = T / 2h.  One front wheel ("delta"): the tipping line runs from the front
    wheel to a rear wheel, so a/g = (T / 2h) * (x / L), x = distance of the centre of gravity
    behind the front axle.  Two front wheels, one rear ("tadpole"): (T / 2h) * (1 - x / L).
    """
    u = rng.uniform
    L = wheelbase
    parts = [  # mass kg, height m, distance behind front axle m
        (u(240, 360), deck + u(.0, .2), u(.5, .6) * L),            # chassis and body
        (u(80, 120), battery_height, u(.5, .65) * L),              # battery
        (u(45, 75), .30, L),                                       # motor and rear axle
        (u(55, 85), deck + u(.35, .45), u(.25, .45)),              # driver
        (u(75, 135), deck + u(.3, .45), u(.62, .75) * L),          # patient and stretcher
        (u(55, 195), deck + u(.4, .5), u(.7, .9) * L),             # one to three attendants
        (u(20, 60), deck + u(.2, .4), u(.5, .7) * L),              # equipment
        (u(20, 45), u(1.6, 1.85), u(.55, .65) * L),                # hood and solar panels
    ]
    m = sum(p[0] for p in parts)
    h = sum(p[0] * p[1] for p in parts) / m
    k = sum(p[0] * p[2] for p in parts) / m / L
    share = {"delta": k, "tadpole": 1 - k, "four": 1.0}[wheels]
    return track / (2 * h) * share


LAYOUTS = {  # wheels, track m, wheelbase m, floor height m, battery height m, body width m, rear-axle turn radius m
    "current_type": ("delta", 1.10, 2.15, .60, .65, 4 * FT, 2.00),
    "low_wide_three_wheel": ("delta", 1.23, 2.15, .42, .30, 1.35, 2.00),
    "tadpole": ("tadpole", 1.10, 2.15, .42, .30, 4 * FT, 2.15 / math.tan(math.radians(40))),
    "narrow_four_wheel": ("four", 1.10, 2.15, .42, .30, 4 * FT, 2.15 / math.tan(math.radians(40))),
}


# ---------- 2. Alley: drive a rectangle round a 90-degree corner and find the narrowest alley ----------
def inside(point, pose, front, rear, half):
    x, y, a = pose
    dx, dy = point[0] - x, point[1] - y
    along, across = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a)
    return -rear < along < front and abs(across) < half


def narrowest_alley(R, wheelbase, width, length, front_overhang, step=.02):
    """Straight, then a circular arc of rear-axle radius R, then straight. No reversing, no clearance added."""
    front, half = wheelbase + front_overhang, width / 2
    rear = length - front
    poses = [(R, -3 + i * step, math.pi / 2) for i in range(int(3 / step))]
    n = int(R * math.pi / 2 / step)
    poses += [(R * math.cos(t), R * math.sin(t), t + math.pi / 2) for t in (i / n * math.pi / 2 for i in range(n + 1))]
    poses += [(-i * step, R, math.pi) for i in range(int(3 / step))]
    # Farthest reach of any body corner fixes the two outer walls: x for the entry alley, y for the exit alley.
    corners = [(x + f * math.cos(a) - s * math.sin(a), y + f * math.sin(a) + s * math.cos(a))
               for x, y, a in poses if a > math.pi / 2 or y > -front for f in (front, -rear) for s in (half, -half)]
    wall_x = max(c[0] for c in corners)
    wall_y = max(c[1] for c in corners)
    lo, hi = width, wall_y + 1
    while hi - lo > .005:
        w = (lo + hi) / 2
        corner = (wall_x - w, wall_y - w)
        if any(inside(corner, p, front, rear, half) for p in poses):
            lo = w
        else:
            hi = w
    return hi, wall_y


# ---------- 3. Energy ----------
def energy_per_km(rng):
    """kWh per km from rolling resistance, air drag and stop-start driving."""
    m, crr = rng.uniform(750, 1000), rng.uniform(.013, .022)
    cda, v = rng.uniform(1.2, 1.8), rng.uniform(20, 30) / 3.6
    stops, eff = rng.uniform(1, 3), rng.uniform(.70, .82)
    force = m * G * crr + .5 * 1.2 * cda * v * v
    return (force * 1000 + stops * .5 * m * v * v) / eff / 3.6e6


def main():
    rng = random.Random(SEED)
    out = {"runs": N, "seed": SEED, "layouts": {}}
    for name, (wheels, T, L, deck, hb, W, R) in LAYOUTS.items():
        a = pct([tip_limit(wheels, T, L, deck, hb, rng) for _ in range(N)])
        alley, outer = narrowest_alley(R, L, W, 10 * FT, .35)
        out["layouts"][name] = {
            "tip_g": {k: round(v, 3) for k, v in a.items()},
            "tilt_deg": {k: round(math.degrees(math.atan(v)), 1) for k, v in a.items()},
            "tip_speed_kmh_median": {f"{r} m": round(3.6 * math.sqrt(a["median"] * G * r), 1) for r in (2, 6, 15)},
            "alley_90deg_m": round(alley, 2), "far_wall_from_turn_centre_m": round(outer, 2)}
    # Standard HiAce body (assumed 4.695 x 1.695 m, wheelbase 2.57 m); the makers' 6 m read as the front-wheel radius
    van_R = math.sqrt(6 ** 2 - 2.57 ** 2) - 1.46 / 2
    out["hiace_alley_90deg_m"] = round(narrowest_alley(van_R, 2.57, 1.695, 4.695, 1.07)[0], 2)
    e = pct([energy_per_km(rng) for _ in range(N)])
    out["energy_kwh_per_km"] = {k: round(v, 3) for k, v in e.items()}
    out["battery_kwh_for_150_km"] = {"model": {k: round(150 * v, 1) for k, v in e.items()}, "at_brochure_use": [22.5, 37.5]}
    # Proposed 11 kWh pack, 85% usable, 1.2 kWh/day kept for medical equipment
    drive = 11 * .85 - 1.2
    out["range_km_on_11_kwh"] = {"model": {k: round(drive / v) for k, v in e.items()}, "at_brochure_use": [round(drive / .25), round(drive / .15)]}
    # Motor sizing for an 840 kg loaded vehicle, 80% drive efficiency, rolling coefficient 0.018
    m, v = 840, 35 / 3.6
    out["motor_kw"] = {"hill_8pct_at_15_kmh": round(m * G * (.08 + .018) * (15 / 3.6) / .8 / 1000, 1),
                       "cruise_35_kmh": round((m * G * .018 + .5 * 1.2 * 1.5 * v * v) * v / .8 / 1000, 1)}
    s = pct([.3 * rng.uniform(4, 5) * rng.uniform(.72, .82) for _ in range(N)])
    out["solar_kwh_per_day_300w"] = {k: round(v, 2) for k, v in s.items()}
    text = json.dumps(out, indent=2)
    Path(__file__).with_name("results.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
