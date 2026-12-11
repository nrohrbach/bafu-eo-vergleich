# Methode

## Datenmodell

`bedarf` 1:n `vergleiche` n:1 `datensaetze`. Die App zeigt Paare, bei denen beide Datensätze ein `wmts_layer` haben.

## Regeln

- Daten werden live als Kartenkacheln bezogen (Web Mercator), nichts wird heruntergeladen oder gespeichert.
- Visueller Vergleich ist keine Genauigkeitsbeurteilung. Dafür braucht es eine unabhängige Referenz.
- Definitionen, Stichjahre und Auflösung werden zu jedem Paar offengelegt.

## Offen

- [ ] Copernicus-WMS im Browser testen (Erreichbarkeit, CORS)
- [ ] Betreiber, Nutzungsbedingungen und Beständigkeit des Copernicus-WMS klären
- [ ] Abdeckung Schweiz und verfügbare Jahre von DLT/TCD prüfen
- [ ] Farben Copernicus an die nationale Legende angleichen
- [ ] Nutzungsbedingungen der nationalen Datensätze klären
- [ ] v03 Versiegelung: nationaler Layer fehlt
