# Changelog – Fork wuschel1337

Versionen nach dem Schema `JJJJ.MM.N` (Jahr.Monat.laufende Nummer).
Basis: MarcHard-tech/spider-farmer-ggs-ble 2.0.0.

## 2026.12.1
- Befeuchter: echte Laufstufe statt Hand-Einstellung. Neue Sensoren „Humidifier Running“ und „Humidifier Running Level“ (nur aus Laufzeitdaten, nie aus dem Konfigurationsblock). Behebt die falsche Anzeige „Stufe 1“, obwohl der Befeuchter nicht lief.
- Entfeuchter nach derselben Regel ausgelesen.
- Versionierung auf `JJJJ.MM.N` umgestellt.

## 2026.12.0
- Entfeuchter auslesen (nur lesend): „Dehumidifier“, „Dehumidifier Level“, „Dehumidifier Mode“.
- Alarm: „Last Alarm ID“ und „Last Alarm Device Type“.
- `hacs.json` für die Installation über den Marketplace.
- `coordinator.py` und `sensor.py` bleiben identisch mit dem Original; Erweiterungen in `coordinator_ext.py` und `sensor_ext.py`.
