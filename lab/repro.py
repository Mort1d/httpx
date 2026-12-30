"""Own site on port 80 of loopback, nothing listens on 443."""
import http.server, subprocess, sys, threading, socket
PAGES = {"/": (200, "Welcome"), "/admin": (401, "Admin login"), "/admin?tab=users": (401, "Admin users")}
seen = []
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        seen.append(repr(self.requestline) + (" +Authorization" if self.headers.get("Authorization") else ""))
        code, title = PAGES.get(self.path, (404, "Not found"))
        body = f"<title>{title}</title>".encode()
        self.send_response(code); self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass
class S6(http.server.ThreadingHTTPServer): address_family = socket.AF_INET6
for s in (http.server.ThreadingHTTPServer(("127.0.0.1", 80), H), S6(("::1", 80), H)):
    threading.Thread(target=s.serve_forever, daemon=True).start()
U = "-unsafe -probe "
CASES = ["-u 127.0.0.1/admin", "-u 127.0.0.1/admin -p 80,443", "-u 127.0.0.1/admin -p 80,443 -mc 200", "-u 127.0.0.1:443/admin?tab=users",
  "-u user:pass@127.0.0.1:443/admin", "-u user:pass@127.0.0.1/admin", "-u http://127.0.0.1/admin -p 443", "-u [::1]:443/admin", "-u 127.0.0.1:443",
  "-u 127.0.0.1 -p 80,443", "-u 127.0.0.1:443 -path /admin", "-u 127.0.0.1:443/api -path /x", "-u 127.0.0.1/api -path /x", "-u 127.0.0.1:443/a%20b%2Fc", "-u 127.0.0.1/a%20b%2Fc",
  U + "-u 127.0.0.1:443/admin", U + "-u 127.0.0.1:443/a%00b", U + "-u 127.0.0.1/a%00b", U + "-u 127.0.0.1:443/a%09b", U + "-u 127.0.0.1/a%09b", U + "-u 127.0.0.1:443/100%", U + "-u 127.0.0.1/100%",
  "-u a.example,127.0.0.1:443/admin -vhost-input"]
for c in CASES:
    seen.clear(); a = c.split() + ["-sc", "-title"]
    r = subprocess.run([sys.argv[1], *a, "-silent", "-nc", "-duc", "-timeout", "3", "-retries", "0"], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    print("$ httpx", *a); print("  " + (repr(r.stdout) if "\x00" in r.stdout else r.stdout.rstrip().replace("\n", "\n  ") or "(no output)"), (r.stderr.strip()[:300]))
    print("  server saw:", sorted(seen), flush=True)
