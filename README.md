# bafu-eo-vergleich

Erdbeobachtungsdaten (Copernicus) und nationale Geodaten im Vergleich.

**Status: Entwurf / Prototyp**, keine offizielle Aussage des BAFU.

Reine Web-App ohne Backend, ohne Datendownload und ohne Anmeldung:
links Copernicus (HRL Tree Cover and Forests, WMS auf `geoserver.vlcc.geoville.com`),
rechts die nationalen Daten (WMTS der BGDI).

Die COGs aus dem CDSE-STAC werden nicht verwendet: Der Zugriff (S3 oder HTTPS) verlangt eine Anmeldung,
die in einer öffentlichen Web-App nicht hinterlegt werden kann.

## App starten

```bash
python -m http.server   # http://localhost:8000/app/
```

## Grenzen

Der Vergleich ist visuell. Die Kartendienste liefern eingefärbte Bilder, daraus werden keine Kennzahlen berechnet.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `app/` | Web-App (MapLibre) mit Swipe |
| `data/` | Bedarfe, Datensätze, Vergleichspaare (CSV) |
| `scripts/check_data.py` | Prüft Tabellen und STAC-Collections |
| `docs/methode.md` | Methode und offene Punkte |

## Quellen

- Bedarfstabelle: zusammengefasst aus der CLMS-Synthese der WSL (Entwurf, Stand 30.11.2026). Die Einstufungen sind Vorschläge der WSL, nicht abgestimmt; die Spalte `geprueft` ist aus deren Markierungen abgeleitet.
- Copernicus Land Monitoring Service, Nutzung gemäss [Data Policy](https://land.copernicus.eu/en/data-policy) (Quellenangabe erforderlich)
- Nationale Daten: [geo.admin.ch](https://www.geo.admin.ch), Nutzungsbedingungen je Datensatz prüfen
