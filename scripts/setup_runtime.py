#!/usr/bin/env python3
"""Restore locked packages and a checksum-pinned official Node runtime."""
import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import tarfile
import urllib.request
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    pin=json.loads((ROOT/'config/node-runtime.json').read_text())
    tools=ROOT/'work/tools';node=tools/'node';binary=node/'bin/node'
    if args.check:
        checks={'node':binary.is_file(),'python':(ROOT/'.venv/bin/python').is_file(),'engine':(ROOT/'node_modules/mcp-video-analyzer/dist/index.js').is_file(),'skill':(Path.home()/'.codex/skills/video-context/SKILL.md').is_file()}
        print(json.dumps(checks));return 0 if all(checks.values()) else 1
    if (platform.system(),platform.machine())!=('Darwin','arm64'):raise SystemExit('This pinned runtime is for Apple Silicon macOS.')
    uv=shutil.which('uv')
    if not uv:raise SystemExit('uv is required; install from its official documentation before running setup.')
    tools.mkdir(parents=True,exist_ok=True)
    if not binary.is_file():
        archive=tools/pin['archive']
        urllib.request.urlretrieve(pin['source']+pin['archive'],archive)
        with archive.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
        if digest!=pin['sha256']:raise SystemExit('Official Node archive checksum mismatch; installation stopped.')
        with tarfile.open(archive) as tar:tar.extractall(tools,filter='data')
        target=tools/pin['archive'].removesuffix('.tar.gz')
        node.symlink_to(target.name,target_is_directory=True)
    version=subprocess.check_output([str(binary),'--version'],text=True).strip()
    if version!=pin['version']:raise SystemExit('Unexpected Node version; installation stopped.')
    subprocess.run([uv,'sync','--locked','--no-build'],cwd=ROOT,check=True)
    env={**os.environ,'PATH':str(node/'bin')+os.pathsep+os.environ.get('PATH',''),'npm_config_update_notifier':'false'}
    npm=node/'lib/node_modules/npm/bin/npm-cli.js'
    subprocess.run([str(binary),str(npm),'ci','--ignore-scripts','--omit=dev','--no-audit','--no-fund'],cwd=ROOT,env=env,check=True)
    subprocess.run([str(ROOT/'scripts/video-context'),'doctor'],cwd=ROOT,check=True)
    return 0

if __name__=='__main__':raise SystemExit(main())
