# Grafana demo dashboard

Start the telemetry flow using [the demo guide](simulacao.md), including the telemetry_raw table, then start Grafana:

```bash
docker compose -f docker/docker-compose.yml up -d grafana
```

At http://localhost:3000 create a PostgreSQL data source for host `postgres:5432`, database `digital_twin`, using your local credentials (Compose defaults: twin / twinpass). Disable TLS only for this local demo network. Set its UID to `digital-twin-postgres`, or replace that UID in the dashboard JSON with your own data-source UID.

Import `grafana/dashboards/serra-01.json` through the dashboard import UI. This is the v2 dashboard resource format exported from Grafana 13.3.2; use a compatible version. Older Grafana import compatibility has not been tested. This is a manual import, not automatic provisioning. The original export was sanitized to remove instance metadata and user identifiers; query format was set to time_series. No database password is stored in the dashboard.

Panels show temperature (Celsius), vibration (no calibrated physical unit), and motor current (amperes). Thresholds match the default backend rules: 80/90, 4/5 and 18/24 respectively. Update both configurations if you override backend thresholds. Grafana colors do not send notifications.

## Reproduce the temperature alert

1. Run the simulator with its normal temperature target of 72 degrees.
2. Temporarily change `target_temperature = 72.0 if running else 25.0` to use `85.0` and restart the publisher.
3. Wait for the source reading to exceed 80 degrees; inspect `/alerts?machine_id=serra_01` for WARNING and TEMPERATURE.
4. Restore 72.0 and restart the simulator. Confirm OK with an empty alerts list, provided other signals remain within limits.

**The restart resets temperature to 65 degrees and the production counter to zero. The abrupt drop is a state reset, not physical cooling or automatic corrective action.** The equilibrium model is illustrative and uncalibrated. Source timestamps should advance; duplicate snapshots remain a known persistence limitation.

The user demonstrated WARNING at approximately 85.39 degrees and OK after restarting locally. This repository update has not independently rerun Docker, Grafana import, or the network pipeline.
