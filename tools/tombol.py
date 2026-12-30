import json, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from common import client
from config import BASE

PAGE = """<meta charset="utf-8"><h2>Kontrol Greenhouse Sawi</h2>
<form method="post">
<p><button name="a" value="auto">Mode Otomatis</button>
<button name="a" value="on">Manual: Pompa ON</button>
<button name="a" value="off">Manual: Pompa OFF</button></p>
<p>ON di bawah <input name="lo" type="number" value="75" min="1" max="99">
OFF mulai <input name="hi" type="number" value="90" min="2" max="100">
<button name="a" value="ambang">Ubah ambang</button></p></form><p>{}</p>"""

class H(BaseHTTPRequestHandler):
    def show(self, text):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE.replace("{}", text).encode())

    def do_GET(self):
        self.show("")

    def do_POST(self):
        if self.headers.get("Origin") != "http://localhost:5000":
            return self.send_error(403)
        f = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
        a = f["a"][0]
        msg = {"ctr": int(time.time() * 1000)}
        if a == "auto":
            msg["mode"] = "auto"
        elif a in ("on", "off"):
            msg.update(mode="manual", pump=1 if a == "on" else 0)
        else:
            msg.update(on=int(f["lo"][0]), off=int(f["hi"][0]))
        c = client("operator")
        c.publish(BASE + "cmd", json.dumps(msg), qos=1).wait_for_publish(10)
        c.disconnect()
        c.loop_stop()
        self.show("Terkirim: " + json.dumps(msg))

HTTPServer(("127.0.0.1", 5000), H).serve_forever()
