#!/usr/bin/env python3
from __future__ import annotations
import argparse, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--engine', choices=['phaser', 'threejs'], default='phaser')
    ap.add_argument('--output', default='workspace')
    args = ap.parse_args()

    target = ROOT / args.output / args.name
    if target.exists() and any(target.iterdir()):
        raise SystemExit(f'Target already exists and is not empty: {target}')
    template = ROOT / 'templates' / ('phaser-2d' if args.engine == 'phaser' else 'threejs-3d')
    shutil.copytree(template, target, dirs_exist_ok=True)
    for filename in ['MASTER_PROMPT.md', 'AGENTS.md', 'GAME_SPEC.md']:
        shutil.copy2(ROOT / filename, target / filename)
    shutil.copytree(ROOT / 'workflow', target / 'workflow', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'skills', target / 'skills', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'agents', target / 'agents', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'rules', target / 'rules', dirs_exist_ok=True)
    docs = ROOT / 'templates' / 'docs'
    shutil.copy2(docs / 'PROJECT_STATE.md', target / 'PROJECT_STATE.md')
    shutil.copy2(docs / 'QA_REPORT.md', target / 'QA_REPORT.md')
    shutil.copy2(docs / 'FINAL_REPORT.md', target / 'FINAL_REPORT.md')
    (target / 'assets').mkdir(exist_ok=True)
    shutil.copy2(docs / 'ASSET_MANIFEST.json', target / 'assets' / 'manifest.json')
    print(target)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
