#!/usr/bin/env python3
"""Edit the site by hand: serve it locally and rebuild whenever a page's source is saved.

    python3 tools/edit.py          # http://localhost:8000, rebuilds on save
    python3 tools/edit.py 9001     # a different port

Which file to edit for each page is listed in SOURCES.md (written by every build). The
watcher checks, once a second, every page source (works/*.md, each repo's work.md, the vault
cards that decide what is on the site), the build scripts and the stylesheet. When one
changes it runs tools/build.py, which also checks the house rules, and prints one line.
Refresh the browser to see it. Publishing stays a separate `git commit && git push`.
Ctrl-C to stop. Standard library only.
"""
import functools
import http.server
import pathlib
import subprocess
import sys
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))


def watched():
    """The files whose change should trigger a rebuild."""
    import build  # imported once; sources() and _cards() read the disk on every call
    files = {p for _, _, p in build.sources()}
    files |= set(build.CARDS.glob("*/index.md"))  # a card's site: field adds or drops a page
    files |= set((ROOT / "works").glob("*.md")) | set((ROOT / "works").glob("*/*.md"))
    files |= set(HERE.glob("*.py")) | {HERE / "wheel.js", ROOT / "assets" / "site.css"}
    return files


def snapshot(files):
    out = {}
    for f in files:
        try:
            out[f] = f.stat().st_mtime_ns
        except FileNotFoundError:
            pass
    return out


def changed(before, after):
    return sorted(str(f.relative_to(ROOT)) if f.is_relative_to(ROOT) else f.name
                  for f in set(before) | set(after) if before.get(f) != after.get(f))


def rebuild():
    r = subprocess.run([sys.executable, str(HERE / "build.py")], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode == 0:
        return True, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "built"
    return False, (r.stderr or r.stdout).strip()


def serve(port):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):  # the console is for rebuilds
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    ok, msg = rebuild()
    print(("built: " if ok else "BUILD FAILED:\n") + msg, flush=True)
    serve(port)
    print(f"http://localhost:{port}/  (page sources: SOURCES.md; Ctrl-C to stop)", flush=True)
    before = snapshot(watched())
    try:
        while True:
            time.sleep(1)
            after = snapshot(watched())
            diff = changed(before, after)
            if diff:
                ok, msg = rebuild()
                stamp = time.strftime("%H:%M:%S")
                print(f"{stamp} {', '.join(diff)}: " + ("rebuilt" if ok else "BUILD FAILED\n" + msg),
                      flush=True)
                after = snapshot(watched())  # the build may copy files; start from its result
            before = after
    except KeyboardInterrupt:
        print("stopped")


if __name__ == "__main__":
    main()
