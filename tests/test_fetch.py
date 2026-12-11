import sys
from pathlib import Path

import numpy as np
import rasterio
from rasterio.transform import from_origin

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_sample  # noqa: E402


def test_tif_assets():
    items = [{"id": "a", "assets": {"DLT": {"href": "s3://x/a.tif"}, "meta": {"href": "s3://x/a.xml"}}}]
    assert fetch_sample.tif_assets(items) == [("a", "DLT", "s3://x/a.tif")]
    assert fetch_sample.tif_assets(items, "conf") == []


def test_clip(tmp_path):
    with rasterio.open(
        tmp_path / "in.tif", "w", driver="GTiff", dtype="uint8", count=1, nodata=255,
        width=100, height=100, crs="EPSG:4326", transform=from_origin(7.0, 47.0, 0.01, 0.01),
    ) as dst:
        dst.write(np.ones((1, 100, 100), dtype="uint8"))
    fetch_sample.clip([str(tmp_path / "in.tif")], [7.2, 46.5, 7.4, 46.7], str(tmp_path / "out.tif"))
    with rasterio.open(tmp_path / "out.tif") as out:
        assert (out.width, out.height) == (20, 20)
        assert out.read(1).min() == 1
