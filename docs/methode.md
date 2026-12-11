# Methode

## Datenmodell

`bedarf` 1:n `vergleiche` n:1 `datensaetze`. Verglichen wird nur, wo auf beiden Seiten Daten existieren und die Harmonisierungsregel dokumentiert ist.

## Regeln

- Zielraster ist das nationale Raster in LV95 (EPSG:2056).
- Klassen werden mit nearest umprojiziert, kontinuierliche Werte beim Vergröbern gemittelt.
- Übereinstimmung zweier Datensätze ist keine Genauigkeit. Dafür braucht es eine unabhängige Referenz.
- Definitionen, Stichjahre und Auflösung werden zu jedem Ergebnis offengelegt.

## Offen

- [x] Collections DLT und TCD im CDSE-STAC bestätigt (2026-12-11)
- [ ] Verfügbare Jahre und Abdeckung Schweiz auf Item-Ebene prüfen
- [ ] Klassencodes DLT und Wertebereich Waldmischungsgrad prüfen
- [ ] Automatischer Download und Zuschnitt auf die Schweiz
- [ ] Nutzungsbedingungen der nationalen Datensätze klären
- [ ] Differenzkarte als Kartenlayer in der App
- [ ] Nationalen Versiegelungslayer definieren (v03)
