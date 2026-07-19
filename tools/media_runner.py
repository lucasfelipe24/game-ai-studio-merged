#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, shlex, subprocess, sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description='Provider-neutral media generation command adapter')
    ap.add_argument('--type', required=True, choices=['image', 'audio', 'model3d'])
    ap.add_argument('--prompt', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--config', default='config/media-tools.json')
    ap.add_argument('--width', default='1024')
    ap.add_argument('--height', default='1024')
    ap.add_argument('--duration', default='10')
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding='utf-8'))
    command = cfg.get(args.type, {}).get('command')
    if not command:
        print(f'No external {args.type} generator configured. Use the procedural fallback from skills/media-generation/SKILL.md.', file=sys.stderr)
        return 2

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    prompt_file = out.with_suffix(out.suffix + '.prompt.txt')
    prompt_file.write_text(args.prompt, encoding='utf-8')

    values = {
        'prompt_file': str(prompt_file), 'output': str(out),
        'width': args.width, 'height': args.height, 'duration': args.duration
    }
    if isinstance(command, str):
        argv = [part.format(**values) for part in shlex.split(command)]
    else:
        argv = [str(part).format(**values) for part in command]

    result = subprocess.run(argv, check=False)
    if result.returncode != 0:
        return result.returncode
    if not out.exists():
        print(f'Generator exited successfully but did not create {out}', file=sys.stderr)
        return 3
    print(out)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
