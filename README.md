# bafu-eo-vergleich

Erdbeobachtungsdaten (Copernicus) und nationale Geodaten im Vergleich.

**Status: Entwurf / Prototyp**, keine offizielle Aussage des BAFU.

Reine Web-App ohne Backend und ohne Datendownload: Beide Seiten kommen live als WMTS-Kacheln,
links Copernicus (CDSE Sentinel Hub), rechts die nationalen Daten (BGDI).

## Einrichtung CDSE (einmalig)

1. Konto auf [dataspace.copernicus.eu](https://dataspace.copernicus.eu) und Sentinel-Hub-Dashboard öffnen.
2. In der *Configuration Utility* eine neue Konfiguration anlegen (OGC-Anfragen aktiviert lassen).
3. Zwei Layer mit Quelle *Bring Your Own COG* erstellen:

| Layername | Collection-ID | Custom Script |
|---|---|---|
| `DLT` | `42b2ef44-5983-4bd1-9e2f-52c093c08b3d` | [`evalscripts/DLT.js`](evalscripts/DLT.js) |
| `TCD` | `3751d55a-7370-4071-9543-493ec3341d16` | [`evalscripts/TCD.js`](evalscripts/TCD.js) |

4. Die **Instance-ID** der Konfiguration in der App eingeben. Sie bleibt im Browser gespeichert.
   Nicht verwechseln mit den Collection-IDs aus der Tabelle: Diese gehören in die Layer-Konfiguration, nicht in die App.

Die Instance-ID nicht ins Repo schreiben: Wer sie kennt, verbraucht dein Kontingent.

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
| `evalscripts/` | Darstellung der CDSE-Layer |
| `scripts/check_data.py` | Prüft Tabellen und STAC-Collections |
| `docs/methode.md` | Methode und offene Punkte |

## Quellen

- Bedarfstabelle: zusammengefasst aus der CLMS-Synthese der WSL (Entwurf, Stand 30.11.2026). Die Einstufungen sind Vorschläge der WSL, nicht abgestimmt; die Spalte `geprueft` ist aus deren Markierungen abgeleitet.
- Copernicus Land Monitoring Service, Nutzung gemäss [Data Policy](https://land.copernicus.eu/en/data-policy) (Quellenangabe erforderlich)
- Nationale Daten: [geo.admin.ch](https://www.geo.admin.ch), Nutzungsbedingungen je Datensatz prüfen
