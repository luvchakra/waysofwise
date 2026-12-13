#!/usr/bin/env python3
"""The Ways of the Wise: Instagram helper.

Posts episode Reels straight to Instagram with the official Instagram API
(resumable upload of the video file, so no public link is needed).

Runs on your own computer in two ways:
  * as a local MCP server for the Claude desktop app, so the Post to Instagram
    buttons on the artifact can use it (start with no arguments);
  * as a command line tool:
        python3 wotw_instagram.py setup            add or replace an account token
        python3 wotw_instagram.py status           show accounts and local videos
        python3 wotw_instagram.py post vedas v03 caption.txt

Tokens are kept only in ~/.wotw-instagram/config.json (readable by you only).
Standard library only; Python 3.8+.
"""
import base64, hashlib, json, os, re, sys, threading, time, traceback, uuid
import urllib.parse, urllib.request, urllib.error
from pathlib import Path

VERSION = "1.0.0"
API_VER = "v23.0"
HOME = Path(os.environ.get("WOTW_IG_HOME", Path.home() / ".wotw-instagram"))
CONFIG = HOME / "config.json"
LOG = HOME / "posted.json"
VIDEOS = Path(os.environ.get("WOTW_VIDEOS", Path.home() / "WaysOfTheWise" / "videos"))
PARTS = HOME / "parts"
SERIES = {"whisker": "The Ways of Whisker", "vedas": "The Way of Vedas"}

# ---------------------------------------------------------------- storage
def _read(p, default):
    try:
        return json.loads(p.read_text("utf-8"))
    except Exception:
        return default

def _write(p, data, private=False):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), "utf-8")
    if private:
        try: os.chmod(tmp, 0o600)
        except Exception: pass
    os.replace(tmp, p)

def config():
    c = _read(CONFIG, {})
    c.setdefault("accounts", {})
    return c

def ep_id(ep):
    e = str(ep).strip()
    if e.isdigit():
        e = "ep%02d" % int(e)
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", e):
        raise ApiError("Bad episode id '%s'." % ep)
    return e

def video_path(series, ep):
    return VIDEOS / series / (ep_id(ep) + ".mp4")

# ---------------------------------------------------------------- http
class ApiError(Exception):
    pass

def _http(method, url, params=None, headers=None, body=None, timeout=120):
    data = None
    if params is not None and method == "GET":
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    elif params is not None:
        data = urllib.parse.urlencode(params).encode()
    if body is not None:
        data = body
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            err = json.loads(raw).get("error", {})
            msg = err.get("error_user_msg") or err.get("message") or raw.decode(errors="replace")
        except Exception:
            msg = raw.decode(errors="replace")[:400]
        raise ApiError("Instagram said (HTTP %s): %s" % (e.code, msg))
    except urllib.error.URLError as e:
        raise ApiError("Could not reach Instagram: %s" % e.reason)
    try:
        return json.loads(raw)
    except Exception:
        return {"raw": raw.decode(errors="replace")}

def _host(token):
    # Instagram Login tokens start with IG; Facebook Login tokens with EAA.
    return "https://graph.facebook.com" if token.startswith("EAA") else "https://graph.instagram.com"

def _api(acct, method, path, params=None):
    tok = acct["token"]
    url = "%s/%s/%s" % (_host(tok), API_VER, path.lstrip("/"))
    return _http(method, url, params=params, headers={"Authorization": "Bearer " + tok})

# ---------------------------------------------------------------- accounts
def verify_token(token, ig_user_id=None):
    acct = {"token": token}
    if token.startswith("EAA"):
        if not ig_user_id:
            raise ApiError("A Facebook Login token also needs the Instagram user ID.")
        me = _api(acct, "GET", ig_user_id, {"fields": "id,username"})
    else:
        me = _api(acct, "GET", "me", {"fields": "user_id,username"})
    uid = str(me.get("user_id") or me.get("id") or ig_user_id or "")
    if not uid:
        raise ApiError("The token worked but Instagram did not return a user ID.")
    return {"token": token, "user_id": uid, "username": me.get("username", ""), "added": int(time.time()), "refreshed": int(time.time())}

def maybe_refresh(series, acct):
    """Instagram Login tokens last 60 days; refresh them when older than 20 days."""
    tok = acct["token"]
    if tok.startswith("EAA") or time.time() - acct.get("refreshed", 0) < 20 * 86400:
        return acct
    try:
        r = _http("GET", "https://graph.instagram.com/refresh_access_token",
                  {"grant_type": "ig_refresh_token", "access_token": tok})
        if r.get("access_token"):
            acct["token"] = r["access_token"]
            acct["refreshed"] = int(time.time())
            c = config(); c["accounts"][series] = acct; _write(CONFIG, c, private=True)
    except ApiError:
        pass
    return acct

def account(series):
    if series not in SERIES:
        raise ApiError("Unknown series '%s'. Use whisker or vedas." % series)
    acct = config()["accounts"].get(series)
    if not acct:
        raise ApiError("No Instagram account is set up for %s. Run: python3 wotw_instagram.py setup" % SERIES[series])
    return maybe_refresh(series, acct)

# ---------------------------------------------------------------- posting
def publish(series, ep, caption, share_to_feed=True, thumb_offset_ms=None, progress=lambda s: None):
    acct = account(series)
    path = video_path(series, ep)
    if not path.exists():
        raise ApiError("Video not found on this computer: %s" % path)
    size = path.stat().st_size
    progress("Creating the Reel on Instagram")
    params = {"media_type": "REELS", "upload_type": "resumable", "caption": caption,
              "share_to_feed": "true" if share_to_feed else "false"}
    if thumb_offset_ms:
        params["thumb_offset"] = str(int(thumb_offset_ms))
    c = _api(acct, "POST", "%s/media" % acct["user_id"], params)
    cid = c.get("id")
    if not cid:
        raise ApiError("Instagram did not create the Reel container: %s" % json.dumps(c)[:300])
    uri = c.get("uri") or "https://rupload.facebook.com/ig-api-upload/%s/%s" % (API_VER, cid)
    progress("Uploading %.1f MB" % (size / 1048576))
    with open(path, "rb") as f:
        body = f.read()
    r = _http("POST", uri, body=body, timeout=900, headers={
        "Authorization": "OAuth " + acct["token"], "offset": "0", "file_size": str(size),
        "Content-Type": "application/octet-stream"})
    if not r.get("success", True) and not r.get("id"):
        raise ApiError("Upload failed: %s" % json.dumps(r)[:300])
    progress("Instagram is processing the video")
    deadline = time.time() + 15 * 60
    while True:
        s = _api(acct, "GET", cid, {"fields": "status_code,status"})
        code = s.get("status_code")
        if code in ("FINISHED", "PUBLISHED"):
            break
        if code in ("ERROR", "EXPIRED"):
            raise ApiError("Instagram could not process the video: %s" % (s.get("status") or code))
        if time.time() > deadline:
            raise ApiError("Instagram is still processing after 15 minutes. Container %s; try publishing later." % cid)
        time.sleep(6)
    progress("Publishing")
    p = _api(acct, "POST", "%s/media_publish" % acct["user_id"], {"creation_id": cid})
    mid = p.get("id")
    if not mid:
        raise ApiError("Publish failed: %s" % json.dumps(p)[:300])
    link = ""
    try:
        link = _api(acct, "GET", mid, {"fields": "permalink"}).get("permalink", "")
    except ApiError:
        pass
    log = _read(LOG, {})
    log.setdefault(series, {})[ep_id(ep)] = {"media_id": mid, "permalink": link, "at": int(time.time()), "account": acct.get("username", "")}
    _write(LOG, log)
    return {"media_id": mid, "permalink": link, "account": acct.get("username", "")}

# ---------------------------------------------------------------- jobs (posting takes minutes)
JOBS = {}
def start_job(series, ep, caption, share_to_feed, thumb):
    jid = uuid.uuid4().hex[:12]
    JOBS[jid] = {"state": "running", "step": "Starting", "series": series, "episode": ep}
    def run():
        try:
            res = publish(series, ep, caption, share_to_feed, thumb, progress=lambda s: JOBS[jid].update(step=s))
            JOBS[jid].update(state="done", step="Posted", result=res)
        except Exception as e:
            JOBS[jid].update(state="failed", step="Failed", error=str(e))
    threading.Thread(target=run, daemon=True).start()
    return jid

def status_info():
    c = config()
    accts = {}
    for s in SERIES:
        a = c["accounts"].get(s)
        accts[s] = None if not a else {"username": a.get("username", ""), "user_id": a.get("user_id", ""),
                                        "token_age_days": int((time.time() - a.get("refreshed", 0)) / 86400)}
    vids = {s: sorted(p.stem for p in (VIDEOS / s).glob("*.mp4")) for s in SERIES}
    return {"version": VERSION, "accounts": accts, "videos_folder": str(VIDEOS), "videos": vids, "posted": _read(LOG, {})}

def receive_part(series, ep, part, parts, data_b64, sha256=None, size=None):
    if series not in SERIES: raise ApiError("Unknown series.")
    part, parts, ep = int(part), int(parts), ep_id(ep)
    d = PARTS / ("%s-%s" % (series, ep))
    if part == 0 and d.exists():
        for old in d.iterdir(): old.unlink()
    d.mkdir(parents=True, exist_ok=True)
    (d / ("%03d" % part)).write_bytes(base64.b64decode(data_b64))
    have = sorted(d.glob("[0-9][0-9][0-9]"))
    if len(have) < parts:
        return {"received": part, "complete": False}
    out = video_path(series, ep); out.parent.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256()
    tmp = out.with_suffix(".part")
    with open(tmp, "wb") as f:
        for i in range(parts):
            b = (d / ("%03d" % i)).read_bytes(); h.update(b); f.write(b)
    for p in have: p.unlink()
    d.rmdir()
    if sha256 and h.hexdigest() != sha256:
        tmp.unlink(); raise ApiError("The video arrived damaged (checksum mismatch). Try again.")
    os.replace(tmp, out)
    return {"received": part, "complete": True, "path": str(out)}

# ---------------------------------------------------------------- MCP server (stdio)
TOOLS = [
    {"name": "status", "description": "Show which Instagram account each series posts to, which episode videos are on this computer, and what has been posted.",
     "inputSchema": {"type": "object", "properties": {}}, "annotations": {"readOnlyHint": True}},
    {"name": "save_video_part", "description": "Save one part of an episode video to this computer (the page sends videos in parts). When the last part arrives the video is assembled.",
     "inputSchema": {"type": "object", "required": ["series", "episode", "part", "parts", "data_base64"], "properties": {
         "series": {"type": "string", "enum": list(SERIES)}, "episode": {"type": "string", "description": "episode id, e.g. v03 or ep12"},
         "part": {"type": "integer", "description": "0-based part number"}, "parts": {"type": "integer"},
         "data_base64": {"type": "string"}, "sha256": {"type": "string", "description": "sha256 of the whole video, checked on the last part"}}},
     "annotations": {"readOnlyHint": False, "destructiveHint": False}},
    {"name": "post_reel", "description": "Publish an episode video as an Instagram Reel on that series' account, with the given caption. Returns a job id; check it with job_status.",
     "inputSchema": {"type": "object", "required": ["series", "episode", "caption"], "properties": {
         "series": {"type": "string", "enum": list(SERIES)}, "episode": {"type": "string", "description": "episode id, e.g. v03 or ep12"},
         "caption": {"type": "string", "maxLength": 2200}, "share_to_feed": {"type": "boolean", "default": True},
         "thumb_offset_ms": {"type": "integer"}}},
     "annotations": {"readOnlyHint": False, "destructiveHint": False}},
    {"name": "job_status", "description": "Progress of a post started with post_reel.",
     "inputSchema": {"type": "object", "required": ["job_id"], "properties": {"job_id": {"type": "string"}}},
     "annotations": {"readOnlyHint": True}},
]

def call_tool(name, a):
    if name == "status":
        return status_info()
    if name == "save_video_part":
        return receive_part(a["series"], a["episode"], a["part"], a["parts"], a["data_base64"], a.get("sha256"))
    if name == "post_reel":
        cap = str(a["caption"])
        if len(cap) > 2200: raise ApiError("Caption is longer than 2,200 characters.")
        if cap.count("#") > 30: raise ApiError("Instagram allows at most 30 hashtags.")
        account(a["series"])
        if not video_path(a["series"], a["episode"]).exists():
            raise ApiError("Video for episode %s is not on this computer yet." % a["episode"])
        return {"job_id": start_job(a["series"], ep_id(a["episode"]), cap, a.get("share_to_feed", True), a.get("thumb_offset_ms"))}
    if name == "job_status":
        j = JOBS.get(a.get("job_id", ""))
        if not j: raise ApiError("Unknown job (the helper may have restarted). Check Instagram before posting again.")
        return j
    raise ApiError("Unknown tool %s" % name)

def serve():
    # Windows consoles default to a legacy code page; captions carry emoji.
    for st in (sys.stdin, sys.stdout):
        try: st.reconfigure(encoding="utf-8", newline="\n" if st is sys.stdout else None)
        except Exception: pass
    out = sys.stdout
    lock = threading.Lock()
    def send(msg):
        with lock:
            out.write(json.dumps(msg) + "\n"); out.flush()
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        try:
            m = json.loads(line)
        except Exception:
            continue
        mid, meth, p = m.get("id"), m.get("method"), m.get("params") or {}
        if mid is None:
            continue  # notifications
        try:
            if meth == "initialize":
                res = {"protocolVersion": p.get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}},
                       "serverInfo": {"name": "wotw-instagram", "version": VERSION}}
            elif meth == "tools/list":
                res = {"tools": TOOLS}
            elif meth == "tools/call":
                try:
                    data = call_tool(p.get("name"), p.get("arguments") or {})
                    res = {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}], "structuredContent": data}
                except Exception as e:
                    res = {"content": [{"type": "text", "text": str(e)}], "isError": True}
            elif meth == "ping":
                res = {}
            else:
                send({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "Method not found"}}); continue
            send({"jsonrpc": "2.0", "id": mid, "result": res})
        except Exception as e:
            send({"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(e)}})

# ---------------------------------------------------------------- CLI
def cli_setup():
    import getpass
    print("Set up an Instagram account for a series.\n")
    for k, v in SERIES.items(): print("  %-8s %s" % (k, v))
    s = input("\nSeries (whisker/vedas): ").strip().lower()
    if s not in SERIES: sys.exit("Unknown series.")
    tok = getpass.getpass("Paste the access token from the Meta app (hidden): ").strip()
    uid = input("Instagram user ID (only for EAA... tokens, else press Enter): ").strip() or None
    a = verify_token(tok, uid)
    c = config(); c["accounts"][s] = a; _write(CONFIG, c, private=True)
    print("\nSaved. %s will post to @%s." % (SERIES[s], a["username"] or a["user_id"]))

def main(argv):
    if not argv:
        return serve()
    cmd = argv[0]
    try:
        if cmd == "setup":
            cli_setup()
        elif cmd == "status":
            print(json.dumps(status_info(), indent=2))
        elif cmd == "post" and len(argv) >= 4:
            cap = Path(argv[3]).read_text("utf-8").strip()
            print(json.dumps(publish(argv[1], argv[2], cap, progress=lambda s: print("...", s)), indent=2))
        else:
            print(__doc__)
    except ApiError as e:
        sys.exit("Error: %s" % e)

if __name__ == "__main__":
    main(sys.argv[1:])
