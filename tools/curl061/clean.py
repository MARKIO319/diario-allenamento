import numpy as np
from PIL import Image
import oidn as od
from pathlib import Path
import sys

d = od.NewDevice()
od.CommitDevice(d)
for file in sys.argv[1:]:
    a = np.asarray(Image.open(file).convert("RGB"), dtype="f") / 255
    out = np.empty_like(a)
    f = od.NewFilter(d, "RT")
    for key, array in [("color", a), ("output", out)]:
        od.SetSharedFilterImage(f, key, array, od.FORMAT_FLOAT3, a.shape[1], a.shape[0])
    od.CommitFilter(f)
    od.ExecuteFilter(f)
    od.ReleaseFilter(f)
    img = Image.fromarray(np.uint8(np.clip(0.975 * out + 0.025 * a, 0, 1) * 255))
    img.save(Path("clean") / Path(file).name)
od.ReleaseDevice(d)
