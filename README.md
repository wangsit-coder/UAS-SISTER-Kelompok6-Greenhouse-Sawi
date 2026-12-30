# Smart Greenhouse Sawi (MQTT)
1. Buat deployment EMQX Serverless, user dan ACL (config/acl.md). Simpan CA ke config/ca.crt.
2. Isi tools/config.py dan firmware/secrets.h.
3. Wokwi (ESP32): salin sketch.ino, diagram.json, secrets.h, libraries.txt, lalu Start.
4. docker compose up -d
5. .\.venv\Scripts\python tools\bridge.py   (biarkan berjalan)
6. Jendela lain: analysis\e1.py, tools\e2.py normal, tools\e2.py gangguan, tools\security.py
7. Grafana http://localhost:3000 (admin/admin): data source InfluxDB (Flux), URL http://influxdb:8086, org gh.
   Query: from(bucket:"sawi") |> range(start:-1h) |> filter(fn:(r)=>r._measurement=="greenhouse")