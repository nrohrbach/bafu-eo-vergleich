"""Vergleich v01: CLMS Dominant Leaf Type gegen Waldmischungsgrad LFI.

Das CLMS-Raster wird auf das Raster des nationalen Datensatzes (LV95) gebracht.
Verglichen werden nur Pixel, die in beiden Datensätzen als bestockt gelten.
Die Klassencodes vor dem ersten Lauf gegen die Produktdokumentation prüfen.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import rasterio
from rasterio.features import rasterize
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling

BROADLEAF, CONIFER = 1, 2


def stats(clms, national):
    """clms, national: 1D-Arrays mit den Klassen 1 (Laub) und 2 (Nadel)."""
    n = int(clms.size)
    if n == 0:
        return {"pixel": 0, "uebereinstimmung_pct": None}
    return {
        "pixel": n,
        "uebereinstimmung_pct": round(100 * float(np.mean(clms == national)), 2),
        "laubanteil_clms_pct": round(100 * float(np.mean(clms == BROADLEAF)), 2),
        "laubanteil_national_pct": round(100 * float(np.mean(national == BROADLEAF)), 2),
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--clms", required=True, help="DLT GeoTIFF")
    p.add_argument("--national", required=True, help="Waldmischungsgrad GeoTIFF (Laubanteil)")
    p.add_argument("--out", default="data/results/v01.json")
    p.add_argument("--diff", default="work/v01_diff.tif")
    p.add_argument("--zones", help="Polygone, z.B. Kantonsgrenzen")
    p.add_argument("--zone-field", default="name")
    p.add_argument("--threshold", type=float, default=50, help="Laubanteil ab dem 'Laub' gilt")
    p.add_argument("--national-max", type=float, default=100, help="höchster gültiger Wert")
    p.add_argument("--clms-broadleaf", type=int, default=1)
    p.add_argument("--clms-conifer", type=int, default=2)
    a = p.parse_args(argv)

    # Das ganze Raster wird in den Speicher gelesen (CH in 10 m: einige GB).
    with rasterio.open(a.national) as nat:
        values = nat.read(1, masked=True)
        profile = nat.profile
        with rasterio.open(a.clms) as src, WarpedVRT(
            src, crs=nat.crs, transform=nat.transform, width=nat.width,
            height=nat.height, resampling=Resampling.nearest,
        ) as vrt:
            clms_raw = vrt.read(1)

    clms = np.zeros(clms_raw.shape, dtype="uint8")
    clms[clms_raw == a.clms_broadleaf] = BROADLEAF
    clms[clms_raw == a.clms_conifer] = CONIFER
    national = np.where(values.data >= a.threshold, BROADLEAF, CONIFER).astype("uint8")
    valid = (
        (clms > 0)
        & ~np.ma.getmaskarray(values)
        & (values.data >= 0)
        & (values.data <= a.national_max)
    )

    result = {"vgl_id": "v01", "schwelle": a.threshold, "gesamt": stats(clms[valid], national[valid])}

    if a.zones:
        import geopandas as gpd

        zones = gpd.read_file(a.zones).to_crs(profile["crs"])
        result["zonen"] = {}
        # Nach Name zusammenfassen, damit mehrteilige Kantone nur einmal zählen.
        for name, group in zones.groupby(a.zone_field):
            mask = rasterize(
                [(g, 1) for g in group.geometry], out_shape=valid.shape,
                transform=profile["transform"], dtype="uint8",
            ).astype(bool) & valid
            result["zonen"][str(name)] = stats(clms[mask], national[mask])

    # 0 = gleich, 1 = nur CLMS Laub, 2 = nur national Laub, 255 = kein Vergleich
    diff = np.full(valid.shape, 255, dtype="uint8")
    diff[valid] = 0
    diff[valid & (clms == BROADLEAF) & (national == CONIFER)] = 1
    diff[valid & (clms == CONIFER) & (national == BROADLEAF)] = 2
    Path(a.diff).parent.mkdir(parents=True, exist_ok=True)
    with rasterio.open(
        a.diff, "w", driver="COG", dtype="uint8", count=1, nodata=255,
        width=diff.shape[1], height=diff.shape[0], crs=profile["crs"],
        transform=profile["transform"], compress="deflate",
    ) as dst:
        dst.write(diff, 1)

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result["gesamt"], ensure_ascii=False))


if __name__ == "__main__":
    main()
