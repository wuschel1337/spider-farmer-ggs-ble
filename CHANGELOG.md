# Changelog – Fork wuschel1337

Dieses Projekt ist ein Fork von [MarcHard-tech/spider-farmer-ggs-ble](https://github.com/MarcHard-tech/spider-farmer-ggs-ble).
Der Fork zählt ab **2.0.0** (letzte Version des Originals) mit eigenen Versionen nach dem Schema `JJJJ.MM.N` (Jahr.Monat.laufende Nummer) weiter, wie Home Assistant selbst.
Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

| Fork-Version | Basis (Original) | intern vorher |
|---|---|---|
| 2026.12.5 | 2.0.0 | – |
| 2026.12.4 | 2.0.0 | – |
| 2026.12.3 | 2.0.0 | – |
| 2026.12.2 | 2.0.0 | – |
| 2026.12.1 | 2.0.0 | 2.1.1 |
| 2026.12.0 | 2.0.0 | 2.1.0 |

## 2026.12.5
### Behoben
- Entfeuchter zeigte dauerhaft „On“: Der Controller lässt `"on"` weg, wenn das Gerät aus ist, und die Stufe ist kein Laufzustand. Im getDevSta gilt jetzt: `"on"` fehlt = aus (Befeuchter und Entfeuchter). Andere Antworten ändern den Laufzustand nicht.

## 2026.12.4
- `deploy_stage`: Das Lesen der Preset-Datei läuft jetzt im Executor statt im Event-Loop. Behebt die Home-Assistant-Warnung „Detected blocking call to open … plan_storage.py“.
- Basis: Original 2.0.0.

## 2026.12.3
- Log entlastet: Die Meldung „Spider Farmer GGS: writing N packet(s) …“ (bei jedem BLE-Schreibvorgang, mehrere tausend Mal am Tag) erscheint nicht mehr als Warnung, sondern nur noch bei aktivem Debug-Logging. Umgesetzt per Log-Filter in `coordinator_ext.py`; `coordinator.py` bleibt identisch mit dem Original. Verbindungs- und Fehlerwarnungen bleiben unverändert.
- Basis: Original 2.0.0.

## 2026.12.2
- Brand-Icons (`brand/icon.png`, `brand/icon@2x.png`).
- Release-Workflow: Tag und Release werden bei neuer Version in `manifest.json` automatisch angelegt, Release-Text aus diesem CHANGELOG.
- README: Abschnitt zum Fork vorangestellt.
- Basis: Original 2.0.0.

## 2026.12.1
- Befeuchter: echte Laufstufe statt Hand-Einstellung. Neue Sensoren „Humidifier Running“ und „Humidifier Running Level“ (nur aus Laufzeitdaten, nie aus dem Konfigurationsblock). Behebt die falsche Anzeige „Stufe 1“, obwohl der Befeuchter nicht lief.
- Entfeuchter nach derselben Regel ausgelesen.
- Versionierung auf `JJJJ.MM.N` umgestellt.
- Basis: Original 2.0.0.

## 2026.12.0
- Entfeuchter auslesen (nur lesend): „Dehumidifier“, „Dehumidifier Level“, „Dehumidifier Mode“.
- Alarm: „Last Alarm ID“ und „Last Alarm Device Type“.
- `hacs.json` für die Installation über den Marketplace.
- `coordinator.py` und `sensor.py` bleiben identisch mit dem Original; Erweiterungen in `coordinator_ext.py` und `sensor_ext.py`.
- Basis: Original 2.0.0.

## 2.0.0 – Original (MarcHard-tech)
- Ausgangsstand des Forks, unverändert übernommen. Siehe Original-Repository.
