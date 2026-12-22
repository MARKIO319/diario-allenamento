import json
from pathlib import Path
from math import cos, pi
import numpy as np
from rig import Human, garment

catalog = json.loads(Path("core/packs/makehuman_system_assets.json").read_text())
for item in [
    "male_casualsuit06", "shoes06", "short01", "ponytail01", "low-poly",
    "brown", "eyebrow001", "young_caucasian_female", "young_caucasian_male",
]:
    assert catalog[item]["license"] == "CC0", item

for sex in ["male", "female"]:
    m = Human(sex)
    f, *_ = garment("clothes/male_casualsuit06", m.v)
    count = 0
    for frame in range(21):
        v, hs = m.pose((1 - cos(pi * frame / 20)) / 2)
        for c, d in hs:
            p = (np.vstack([v[:13380], f(v)]) - c) * 17.8 / np.ptp(v[:13380, 1])
            ax = p @ d
            count += np.sum(
                (abs(abs(ax) - 1.01) < 0.28)
                & (np.linalg.norm(p - ax[:, None] * d, axis=1) < 0.68)
            )
    print(sex, count)
    assert count == 0, sex
