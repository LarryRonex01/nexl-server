# NEXL Server 🚀

**Cloud Brain for NEXL Robots | Powered by VAYU OS**

NEXL Server is the backend server for NEXL Inc. robots.
It connects robots, VAYU OS, and the cloud together - securely and in real-time.

Built by NEXL Inc. - Delaware, USA

---

## What it does

- **Robot Control:** Send commands to robots in real-time
- **VAYU OS Sync:** Sync robot safety, judge & sensor data to cloud
- **F5 Judge:** F5 v1.6 safety judge runs here to approve / block risky actions
- **Telemetry:** Live sensor data, battery, GPS, camera feed
- **OTA Updates:** Push new VAYU OS updates to all robots at once

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI / Flask
- **Database:** PostgreSQL / Redis
- **Realtime:** WebSockets
- **Auth:** JWT + API Key
- **Deploy:** Docker / AWS

## Quick Start

```bash
git clone https://github.com/LarryRonex01/nexl-server.git
cd nexl-server
pip install -r requirements.txt
python main.py
