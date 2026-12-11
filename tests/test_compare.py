import json
import sys
from pathlib import Path

import numpy as np
import rasterio
from rasterio.transform import from_origin

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import compare_leaftype  # noqa: E402


def write(path, array, nodata):
    with rasterio.open(
        path, "w", driver="GTiff", dtype="uint8", count=1, nodata=nodata,
        width=array.shape[1], height=array.shape[0], crs="EPSG:2056",
        transform=from_origin(2600000, 1200000, 10, 10),
    ) as dst:
        dst.write(array, 1)


def test_agreement(tmp_path):
    # Spalten: Laub/Laub, Nadel/Nadel, Laub/Nadel, kein Baum
    write(tmp_path / "clms.tif", np.array([[1, 2, 1, 0]], dtype="uint8"), 255)
    write(tmp_path / "nat.tif", np.array([[80, 10, 20, 90]], dtype="uint8"), 255)
    compare_leaftype.main([
        "--clms", str(tmp_path / "clms.tif"), "--national", str(tmp_path / "nat.tif"),
        "--out", str(tmp_path / "r.json"), "--diff", str(tmp_path / "d.tif"),
    ])
    total = json.loads((tmp_path / "r.json").read_text())["gesamt"]
    assert total["pixel"] == 3
    assert total["uebereinstimmung_pct"] == 66.67
    with rasterio.open(tmp_path / "d.tif") as d:
        assert d.read(1).tolist() == [[0, 0, 1, 255]]
