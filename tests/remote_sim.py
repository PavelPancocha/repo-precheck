#!/usr/bin/env python3
"""Remote-mode simulator: serves a local folder as if it were a GitHub repository.

Usage: RP=path/to/repo-precheck.py remote_sim.py FOLDER/ --plain
The GitHub API is replaced by an in-memory fake built from FOLDER, so no network is used.
"""
import sys, os, hashlib, base64
import importlib.util as iu; _s=iu.spec_from_file_location('repo_precheck', os.environ['RP']); rp=iu.module_from_spec(_s); _s.loader.exec_module(rp)
ROOT = sys.argv[1]
blobs = {}; entries = []
NPMRC_SHA = "f" * 40  # metadata only, even when building the fake tree
for dp, dns, fns in os.walk(ROOT, followlinks=False):
    dns[:] = [d for d in dns if d != ".git"]
    for d in dns:
        full = os.path.join(dp, d); rel = os.path.relpath(full, ROOT)
        if os.path.islink(full):
            data = os.readlink(full).encode(); sha = rp.git_blob_sha(data); blobs[sha]=data
            entries.append({"path": rel, "type":"blob", "mode":"120000", "size": len(data), "sha": sha})
        else:
            entries.append({"path": rel, "type":"tree", "mode":"040000", "sha":"t"+hashlib.sha1(rel.encode()).hexdigest()})
    for fn in fns:
        full = os.path.join(dp, fn); rel = os.path.relpath(full, ROOT)
        if fn.lower() == ".npmrc":
            entries.append({"path": rel, "type":"blob", "mode":"120000" if os.path.islink(full) else "100644",
                            "size": os.lstat(full).st_size, "sha": NPMRC_SHA})
            continue
        if os.path.islink(full):
            data = os.readlink(full).encode(); mode="120000"
        else:
            data = open(full,"rb").read() if os.path.isfile(full) else b""; mode="100644"
        sha = rp.git_blob_sha(data); blobs[sha]=data
        entries.append({"path": rel, "type":"blob", "mode":mode, "size": len(data), "sha": sha})
def fake_api(self, path):
    self.calls += 1
    if path.startswith("repos/") and "/commits/" in path: return {"sha":"c0ffee"*6, "commit":{"tree":{"sha":"treeroot"}}}
    if "/git/trees/" in path: return {"truncated": False, "tree": entries}
    if "/git/blobs/" in path:
        sha = path.rsplit("/",1)[1]
        if sha == NPMRC_SHA:
            raise AssertionError("unexpected .npmrc fetch")
        d = blobs[sha]
        return {"encoding":"base64", "content": base64.b64encode(d).decode(), "size": len(d)}
    return {"default_branch":"main"}
rp.RemoteRepo.api = fake_api
sys.exit(rp.main(["remote","own/repo","--plain"]))
