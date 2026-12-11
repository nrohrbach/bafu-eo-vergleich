# bafu-eo-vergleich

Erdbeobachtungsdaten (Copernicus) und nationale Geodaten im Vergleich: Bedarf, Datensätze, Vergleichspaare und App.

**Status: Entwurf / Prototyp.** Noch keine Ergebnisse, keine offizielle Aussage des BAFU.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `data/bedarf.csv` | 22 Bedarfe (Grundlage: Entwurf WSL, siehe Quellen) |
| `data/datensaetze.csv` | CLMS- und nationale Datensätze |
| `data/vergleiche.csv` | Vergleichspaare mit Harmonisierungsregel |
| `data/results/` | Kennzahlen als JSON für die App |
| `scripts/` | Prüfung und Vergleichsrechnung |
| `app/` | Statische Übersicht mit Karte (MapLibre) |
| `docs/methode.md` | Methode und offene Punkte |

## Nutzung

```bash
pip install -r requirements.txt
pytest -q
python scripts/check_data.py --online
python scripts/compare_leaftype.py --clms dlt_2023.tif --national wmg_2023.tif \
  --zones kantone.gpkg --zone-field name
python -m http.server   # App: http://localhost:8000/app/
```

## Erster Test mit kleinem Ausschnitt (v01)

```bash
read -rs CDSE_S3_ACCESS_KEY && export CDSE_S3_ACCESS_KEY   # Schlüssel einfügen, Enter
read -rs CDSE_S3_SECRET_KEY && export CDSE_S3_SECRET_KEY
python scripts/fetch_sample.py
python scripts/compare_leaftype.py --clms work/dlt_sample.tif --national work/wmg_sample.tif \
  --out work/v01_sample.json --diff work/v01_sample_diff.tif
```

Vor dem Interpretieren die ausgegebenen Werte mit den Annahmen vergleichen:
DLT 1 = Laub, 2 = Nadel; Waldmischungsgrad 0 bis 100 = Laubanteil.

## Quellen

- Bedarfstabelle: zusammengefasst aus der CLMS-Synthese der WSL (Entwurf, Stand 30.11.2026). Die Einstufungen sind Vorschläge der WSL, nicht abgestimmt; die Spalte `geprueft` ist aus deren Markierungen abgeleitet.

- Copernicus Land Monitoring Service, Nutzung gemäss [Data Policy](https://land.copernicus.eu/en/data-policy) (Quellenangabe erforderlich)
- Nationale Daten: [data.geo.admin.ch](https://data.geo.admin.ch), Nutzungsbedingungen je Datensatz prüfen
