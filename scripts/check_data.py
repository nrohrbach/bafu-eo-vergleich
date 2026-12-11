"""Prüft die CSV-Tabellen (Struktur, Verweise) und optional die STAC-Collections."""
import argparse
import csv
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
STAC = {
    "CLMS": "https://stac.dataspace.copernicus.eu/v1/collections/",
    "national": "https://data.geo.admin.ch/api/stac/v1/collections/",
}
COLUMNS = {
    "bedarf": "bedarf_id,thema,einstufung,geprueft,hindernis,naechster_schritt,fachstelle,prioritaet",
    "datensaetze": "ds_id,titel,herkunft,collection_id,zugang,jahre,aufloesung_m,crs,typ,lizenz,stand_geprueft,wmts_layer,byoc_id",
    "vergleiche": "vgl_id,bedarf_id,ds_clms,ds_national,jahr,harmonisierung,resampling,kennzahl,vorbehalt,status",
}


def load(name, errors):
    with open(DATA / f"{name}.csv", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if ",".join(reader.fieldnames or []) != COLUMNS[name]:
            errors.append(f"{name}.csv: Spalten weichen ab")
        rows = list(reader)
    key = reader.fieldnames[0]
    ids = [r[key] for r in rows]
    if len(ids) != len(set(ids)):
        errors.append(f"{name}.csv: doppelte {key}")
    if any(None in r or None in r.values() for r in rows):
        errors.append(f"{name}.csv: Zeile mit falscher Spaltenzahl")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="STAC-Collections abfragen")
    args = parser.parse_args()
    errors = []
    bedarf = load("bedarf", errors)
    datasets = {r["ds_id"]: r for r in load("datensaetze", errors)}
    comparisons = load("vergleiche", errors)

    needs = {r["bedarf_id"] for r in bedarf}
    if not needs:
        print("Hinweis: bedarf.csv ist leer, bedarf_id wird nicht geprüft.")
    for c in comparisons:
        if needs and c["bedarf_id"] not in needs:
            errors.append(f"{c['vgl_id']}: unbekannter Bedarf {c['bedarf_id']}")
        for column, origin in (("ds_clms", "CLMS"), ("ds_national", "national")):
            ds = datasets.get(c[column])
            if ds is None:
                errors.append(f"{c['vgl_id']}: unbekannter Datensatz {c[column]}")
            elif ds["herkunft"] != origin:
                errors.append(f"{c['vgl_id']}: {column} hat Herkunft {ds['herkunft']}")

    if args.online:
        for ds in datasets.values():
            if not ds["collection_id"]:
                continue
            url = STAC[ds["herkunft"]] + urllib.parse.quote(ds["collection_id"])
            try:
                with urllib.request.urlopen(url, timeout=30) as response:
                    interval = json.load(response)["extent"]["temporal"]["interval"][0]
                print(f"OK {ds['ds_id']}: {interval[0]} bis {interval[1]}")
            except Exception as exc:  # jede Störung soll gemeldet werden
                errors.append(f"{ds['ds_id']}: {url} nicht lesbar ({exc})")

    for error in errors:
        print("FEHLER", error)
    print(f"{len(bedarf)} Bedarfe, {len(datasets)} Datensätze, {len(comparisons)} Vergleiche")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
