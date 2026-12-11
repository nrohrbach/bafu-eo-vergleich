# Methode

## Datenmodell

`bedarf` 1:n `vergleiche` n:1 `datensaetze`. Die App zeigt Paare, bei denen beide Datensätze ein `wmts_layer` haben.

## Regeln

- Daten werden live als WMTS bezogen (Web Mercator), nichts wird heruntergeladen oder gespeichert.
- Visueller Vergleich ist keine Genauigkeitsbeurteilung. Dafür braucht es eine unabhängige Referenz.
- Definitionen, Stichjahre und Auflösung werden zu jedem Paar offengelegt.

## Offen

- [ ] App mit echter CDSE Instance-ID testen
- [ ] Abdeckung Schweiz und verfügbare Jahre von DLT/TCD prüfen
- [ ] Farben CDSE an die nationale Legende angleichen
- [ ] Nutzungsbedingungen der nationalen Datensätze klären
- [ ] Hosting und Umgang mit der Instance-ID für weitere Nutzende
- [ ] v03 Versiegelung: nationaler Layer fehlt
