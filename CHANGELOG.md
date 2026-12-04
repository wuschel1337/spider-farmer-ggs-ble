# Changelog – Fork wuschel1337

Dieses Projekt ist ein Fork von [MarcHard-tech/spider-farmer-ggs-ble](https://github.com/MarcHard-tech/spider-farmer-ggs-ble).
Der Fork zählt ab **2.0.0** (letzte Version des Originals) mit eigenen Versionen nach dem Schema `JJJJ.MM.N` (Jahr.Monat.laufende Nummer) weiter, wie Home Assistant selbst.
Format angelehnt an [Keep a Changelog](https://keepachangelog.com/de/1.1.0/).

| Fork-Version | Basis (Original) |
|---|---|
| 2026.12.1 | 2.0.0 |
| 2026.12.0 | 2.0.0 |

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
- Basis: Original 2.0.0. (Intern zuerst als 2.1.0/2.1.1 geführt.)

## 2.0.0 – Original (MarcHard-tech)
- Ausgangsstand des Forks, unverändert übernommen. Siehe Original-Repository.
