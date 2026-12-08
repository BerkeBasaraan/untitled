import json, sys, time, urllib.request
API = 'http://127.0.0.1:17493'
def call(method, path, body=None, raw=False):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'content-type': 'application/json'})
    with urllib.request.urlopen(req, timeout=600) as r:
        d = r.read()
        return d if raw else json.loads(d)
def generate(profile_id, text, lang, engine, out, **kw):
    g = call('POST', '/generate', dict(profile_id=profile_id, text=text, language=lang, engine=engine, **kw))
    t0 = time.time()
    while True:
        h = call('GET', f"/history/{g['id']}")
        if h['status'] in ('completed', 'failed', 'error'): break
        time.sleep(3)
    if h['status'] != 'completed': raise SystemExit(f"FAILED: {h.get('error')}"[:600])
    open(out, 'wb').write(call('GET', f"/audio/{g['id']}", raw=True))
    print(f"{out}: {h['duration']:.1f}s audio in {time.time()-t0:.0f}s")
    return h
if __name__ == '__main__':
    pid, text, lang, engine, out = sys.argv[1:6]
    generate(pid, text, lang, engine, out)
