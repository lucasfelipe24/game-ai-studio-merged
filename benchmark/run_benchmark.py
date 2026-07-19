#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, os, shutil, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render_command(parts, values):
    return [str(x).format(**values) for x in parts]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--spec', required=True)
    ap.add_argument('--runs-dir', default='benchmark/runs')
    args = ap.parse_args()

    config = json.loads(Path(args.config).read_text(encoding='utf-8'))
    spec = Path(args.spec).resolve()
    runs = (ROOT / args.runs_dir).resolve() if not Path(args.runs_dir).is_absolute() else Path(args.runs_dir)
    runs.mkdir(parents=True, exist_ok=True)

    for model in config['models']:
        name = model['name']
        work = runs / name
        if work.exists(): shutil.rmtree(work)
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns('.git','workspace','benchmark/runs','__pycache__'))
        shutil.copy2(spec, work/'GAME_SPEC.md')
        prompt = work/'MASTER_PROMPT.md'
        values = {'prompt': str(prompt), 'workdir': str(work), 'spec': str(work/'GAME_SPEC.md')}
        cmd = render_command(model['command'], values)
        env = os.environ.copy(); env.update(model.get('env', {}))
        started = time.time()
        with (work/'benchmark-agent.log').open('w', encoding='utf-8') as log:
            proc = subprocess.run(cmd, cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT, check=False)
        elapsed = round(time.time()-started, 2)
        eval_out = work/'benchmark-evaluation.json'
        subprocess.run(['python', str(work/'tools/evaluate_project.py'), str(work), '--json-out', str(eval_out)], cwd=work, check=False)
        summary = {'model': name, 'exit_code': proc.returncode, 'seconds': elapsed, 'command': cmd}
        (work/'benchmark-run.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
        print(json.dumps(summary))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
