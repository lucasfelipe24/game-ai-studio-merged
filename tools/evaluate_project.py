#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, re
from pathlib import Path

CHECKS = []
CODE_EXTS = {'.js','.ts','.tsx','.jsx','.html','.css','.gd','.cs','.cpp','.cc','.c','.h','.hpp','.py'}
EXCLUDED_TOP = {'skills','agents','workflow','rules','benchmark','.claude','templates','tools','hooks'}


def add(name, passed, detail, weight=1):
    CHECKS.append({'name': name, 'passed': bool(passed), 'detail': detail, 'weight': weight})


def nontrivial(path: Path, minimum=120):
    if not path.exists(): return False
    text = path.read_text(encoding='utf-8', errors='ignore').strip()
    return len(text) >= minimum and '<name>' not in text and 'Replace this file' not in text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('project')
    ap.add_argument('--json-out')
    args = ap.parse_args()
    root = Path(args.project)
    if not root.exists():
        raise SystemExit(f'Project not found: {root}')

    all_files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and 'node_modules' not in p.parts]
    source_files = []
    for p in all_files:
        rel = p.relative_to(root)
        if rel.parts and rel.parts[0] in EXCLUDED_TOP:
            continue
        if p.suffix.lower() in CODE_EXTS:
            try: source_files.append((p, p.read_text(encoding='utf-8', errors='ignore')))
            except Exception: pass
    source_blob = '\n'.join(t for _, t in source_files).lower()

    add('project has implementation source', len(source_files) >= 4, f'{len(source_files)} implementation source files', 2)
    add('run instructions exist', nontrivial(root/'README.md', 100), 'non-trivial README.md', 2)

    state_text = (root/'PROJECT_STATE.md').read_text(encoding='utf-8', errors='ignore').lower() if (root/'PROJECT_STATE.md').exists() else ''
    add('project state marked complete', 'status: complete' in state_text, 'PROJECT_STATE.md must contain Status: complete', 2)
    add('qa report contains evidence', nontrivial(root/'QA_REPORT.md', 300) and any(x in (root/'QA_REPORT.md').read_text(encoding='utf-8', errors='ignore').lower() for x in ['passed','failed','command','result','evidence']), 'QA_REPORT.md should contain actual results/evidence', 2)
    add('final report is completed', nontrivial(root/'FINAL_REPORT.md', 300), 'non-trivial FINAL_REPORT.md', 1)

    manifest_path = root/'assets'/'manifest.json'
    asset_count = 0
    if manifest_path.exists():
        try:
            data = json.loads(manifest_path.read_text(encoding='utf-8'))
            asset_count = len(data.get('assets', [])) if isinstance(data, dict) else 0
        except Exception:
            asset_count = 0
    procedural_art = any(x in source_blob for x in ['drawimage(', 'getcontext("2d")', "getcontext('2d')", 'this.add.graphics(', 'new three.sprite(', 'new three.mesh(', 'meshstandardmaterial(', 'svg xmlns='])
    add('final asset pass present', asset_count > 0 or procedural_art, f'{asset_count} manifest assets; procedural-art signal={procedural_art}', 2)

    terminal = any(x in source_blob for x in ['gameover','game_over','victory','winstate','lose_state','restartgame','restart_game'])
    add('terminal/restart states implemented', terminal, 'terminal/restart implementation signal in source', 3)
    audio = any(x in source_blob for x in ['audiocontext','new audio(','audiomanager','soundmanager','sfx','backgroundmusic','musicvolume'])
    add('audio implemented', audio, 'audio implementation signal in source', 2)
    settings = any(x in source_blob for x in ['mute','musicvolume','sfxvolume','settingsscene','settingsmenu'])
    add('settings or mute control implemented', settings, 'settings/mute/volume implementation signal in source', 1)

    placeholder_patterns = [r'\bTODO\b', r'placeholder asset', r'replace me', r'replace this baseline', r'implement later', r'coming soon']
    placeholder_files = []
    for p,t in source_files:
        if any(re.search(pattern, t, re.I) for pattern in placeholder_patterns):
            placeholder_files.append(str(p.relative_to(root)))
    add('no obvious unfinished placeholder markers', not placeholder_files, f'{len(placeholder_files)} source files: {placeholder_files[:5]}', 2)

    test_signals = []
    for p in all_files:
        rel = p.relative_to(root)
        n = p.name.lower()
        if 'tests' in rel.parts or n.startswith('test_') or '.test.' in n or '.spec.' in n or n in {'playwright.config.js','playwright.config.ts'}:
            test_signals.append(p)
    add('persistent tests/check scripts exist', len(test_signals) > 0, f'{len(test_signals)} actual test/config files', 2)

    total = sum(c['weight'] for c in CHECKS)
    earned = sum(c['weight'] for c in CHECKS if c['passed'])
    score = round(100 * earned / total, 1) if total else 0
    result = {'score': score, 'checks': CHECKS}
    print(json.dumps(result, indent=2))
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(result, indent=2), encoding='utf-8')
    return 0 if score >= 70 else 1

if __name__ == '__main__':
    raise SystemExit(main())
