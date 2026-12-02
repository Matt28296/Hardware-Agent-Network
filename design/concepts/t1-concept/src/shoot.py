"""Render Hardline concept views with headless Chrome.
Usage: python3 shoot.py '[["view", "out.png", w, h], ...]'
"""
import os, sys, threading, http.server, socketserver, functools, json, random
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))  # serve this folder
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k):
        pass


class Server(socketserver.TCPServer):
    allow_reuse_address = True


def shoot(jobs):
    port = random.randint(20000, 40000)
    srv = Server(('127.0.0.1', port), functools.partial(Q, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    logs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME,
                              args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for view, out, w, h in jobs:
            pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
            pg.on('console', lambda m: logs.append(m.text))
            pg.on('pageerror', lambda e: logs.append('ERR ' + str(e)))
            pg.goto(f'http://127.0.0.1:{port}/render.html?view={view}&w={w}&h={h}')
            pg.wait_for_function('window.__done !== undefined', timeout=300000)
            print(out, '->', pg.evaluate('window.__done'), flush=True)
            pg.screenshot(path=out, full_page=False)
            pg.close()
        b.close()
    srv.shutdown()
    for l in logs:
        if 'GPU stall' in l or '404' in l:
            continue
        print('console:', l)


if __name__ == '__main__':
    shoot([tuple(j) for j in json.loads(sys.argv[1])])
