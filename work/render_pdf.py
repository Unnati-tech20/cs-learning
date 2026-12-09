import sys, os, json, time, base64, subprocess, tempfile, urllib.request, socket
import websocket

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

def wait_http(url, timeout=30):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            with urllib.request.urlopen(url) as r:
                return json.loads(r.read().decode())
        except Exception:
            time.sleep(0.3)
    raise RuntimeError("DevTools not reachable")

class CDP:
    def __init__(self, ws_url):
        self.ws = websocket.create_connection(ws_url, timeout=90)
        self.id = 0
    def send(self, method, params=None):
        self.id += 1; mid = self.id
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})
    def close(self):
        try: self.ws.close()
        except Exception: pass

def render(html_path, pdf_path, header_left="", footer_left="", cover=False, timeout=180):
    port = free_port(); profile = tempfile.mkdtemp(prefix="edgeprof")
    proc = subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", "--no-first-run",
        "--no-default-browser-check", f"--remote-debugging-port={port}",
        f"--user-data-dir={profile}", "--allow-file-access-from-files", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        wait_http(f"http://127.0.0.1:{port}/json/version")
        req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT")
        with urllib.request.urlopen(req) as r:
            tab = json.loads(r.read().decode())
        cdp = CDP(tab["webSocketDebuggerUrl"])
        cdp.send("Page.enable"); cdp.send("Runtime.enable")
        url = "file:///" + html_path.replace("\\", "/")
        cdp.send("Page.navigate", {"url": url})
        t0 = time.time(); ok = False
        while time.time() - t0 < timeout:
            time.sleep(0.7)
            try:
                expr = "document.readyState" if cover else "document.readyState + '|' + (window.__katexDone?1:0)"
                res = cdp.send("Runtime.evaluate", {"expression": expr, "returnByValue": True})
                val = res.get("result", {}).get("value", "")
                if val.startswith("complete" if cover else "complete|1"):
                    ok = True; break
            except Exception:
                pass
        if not ok:
            raise RuntimeError("Page/KaTeX did not finish in time")
        time.sleep(1.2)
        if cover:
            out = cdp.send("Page.printToPDF", {
                "printBackground": True, "displayHeaderFooter": False,
                "paperWidth": 8.27, "paperHeight": 11.69,
                "marginTop": 0, "marginBottom": 0, "marginLeft": 0, "marginRight": 0,
                "preferCSSPageSize": False})
        else:
            header = f'''<div style="width:100%;font-size:8px;color:#7a869a;font-family:Segoe UI,Arial,sans-serif;display:flex;justify-content:space-between;border-bottom:0.4px solid #d8dee9;padding-bottom:3px;">
<span>{header_left}</span><span>Engineering Mathematics-I (100102)</span></div>'''
            footer = f'''<div style="width:100%;font-size:8.5px;color:#5b6b82;font-family:Segoe UI,Arial,sans-serif;display:flex;justify-content:space-between;">
<span>{footer_left}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'''
            out = cdp.send("Page.printToPDF", {
                "printBackground": True, "displayHeaderFooter": True,
                "headerTemplate": header, "footerTemplate": footer,
                "paperWidth": 8.27, "paperHeight": 11.69,
                "marginTop": 0.62, "marginBottom": 0.62,
                "marginLeft": 0.62, "marginRight": 0.62,
                "preferCSSPageSize": False})
        data = base64.b64decode(out["data"])
        with open(pdf_path, "wb") as f:
            f.write(data)
        cdp.close()
        return len(data)
    finally:
        proc.terminate()
        try: proc.wait(timeout=5)
        except Exception: proc.kill()

if __name__ == "__main__":
    html, pdf, hl, fl = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    cover = len(sys.argv) > 5 and sys.argv[5] == "cover"
    n = render(html, pdf, hl, fl, cover=cover)
    print("wrote", pdf, n, "bytes")
