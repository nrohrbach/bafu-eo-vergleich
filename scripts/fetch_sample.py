"""Lädt für einen kleinen Ausschnitt die Daten zu v01 (DLT und Waldmischungsgrad).

CDSE-S3-Schlüssel als Umgebungsvariablen setzen (nie ins Repo schreiben):
  CDSE_S3_ACCESS_KEY, CDSE_S3_SECRET_KEY
Zeigt am Ende die vorkommenden Werte, um Klassencodes und Wertebereich zu prüfen.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import rasterio
from rasterio.merge import merge
from rasterio.session import AWSSession
from rasterio.warp import transform_bounds

CDSE = "https://stac.dataspace.copernicus.eu/v1/collections/clms_vlcc_dominant-leaf-type_europe_10m_yearly_v1/items"
BGDI = "https://data.geo.admin.ch/api/stac/v1/collections/ch.bafu.landesforstinventar-waldmischungsgrad/items"


def get_items(url, params):
    with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=60) as r:
        return json.load(r)["features"]


def tif_assets(items, contains=""):
    """Liste (item_id, asset_key, href) aller GeoTIFF-Assets, deren Schlüssel passt."""
    found = []
    for item in items:
        for key, asset in item["assets"].items():
            href = asset["href"]
            if href.lower().endswith((".tif", ".tiff")) and contains.lower() in key.lower():
                found.append((item["id"], key, href))
    return found


def clip(hrefs, bbox, out):
    """Schneidet gleichartige Raster auf bbox (WGS84) zu und setzt sie zusammen."""
    sources = [rasterio.open(h) for h in hrefs]
    try:
        bounds = transform_bounds("EPSG:4326", sources[0].crs, *bbox)
        array, transform = merge(sources, bounds=bounds, indexes=[1])
        profile = sources[0].profile
        profile.update(driver="GTiff", count=1, height=array.shape[1], width=array.shape[2],
                       transform=transform, compress="deflate")
        for key in ("blockxsize", "blockysize", "tiled"):
            profile.pop(key, None)
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        with rasterio.open(out, "w", **profile) as dst:
            dst.write(array)
    finally:
        for source in sources:
            source.close()
    values, counts = np.unique(array, return_counts=True)
    print(f"{out}: {array.shape[2]}x{array.shape[1]} Pixel, nodata={profile.get('nodata')}")
    print("  häufigste Werte:", {v.item(): c.item() for c, v in sorted(zip(counts, values), reverse=True)[:12]})


def choose(label, assets, wanted):
    print(f"{label}: gefundene GeoTIFF-Assets")
    for item_id, key, _ in assets:
        print(f"  {item_id} | {key}")
    if not assets:
        sys.exit(f"{label}: nichts gefunden")
    if len({key for _, key, _ in assets}) > 1:
        sys.exit(f"{label}: mehrere Asset-Typen, mit {wanted} einen wählen")
    return [href for _, _, href in assets]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--bbox", nargs=4, type=float, default=[7.38, 46.96, 7.43, 46.99],
                   help="WGS84: West Süd Ost Nord (Standard: Wald westlich von Bern)")
    p.add_argument("--year", default="2023")
    p.add_argument("--clms-asset", default="", help="Teil des Asset-Namens beim CLMS-Produkt")
    p.add_argument("--national-asset", default="", help="Teil des Asset-Namens beim LFI-Produkt")
    a = p.parse_args()
    bbox = ",".join(str(v) for v in a.bbox)

    national = choose("Waldmischungsgrad", tif_assets(get_items(BGDI, {"bbox": bbox}), a.national_asset),
                      "--national-asset")
    clip(national, a.bbox, "work/wmg_sample.tif")

    key, secret = os.getenv("CDSE_S3_ACCESS_KEY"), os.getenv("CDSE_S3_SECRET_KEY")
    if not key or not secret:
        sys.exit("CDSE_S3_ACCESS_KEY und CDSE_S3_SECRET_KEY fehlen")
    items = get_items(CDSE, {"bbox": bbox, "datetime": f"{a.year}-01-01T00:00:00Z/{a.year}-12-31T23:59:59Z"})
    clms = choose("DLT", tif_assets(items, a.clms_asset), "--clms-asset")
    session = AWSSession(aws_access_key_id=key, aws_secret_access_key=secret,
                         region_name="default", endpoint_url="eodata.dataspace.copernicus.eu")
    with rasterio.Env(session=session, AWS_VIRTUAL_HOSTING=False):
        clip(clms, a.bbox, "work/dlt_sample.tif")


if __name__ == "__main__":
    main()
