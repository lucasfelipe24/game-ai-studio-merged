#!/usr/bin/env python3
from pathlib import Path
import shutil, json
ROOT = Path(__file__).resolve().parents[1]
claude = ROOT/'.claude'
for src_name, dst_name in [('skills','skills'),('agents','agents')]:
    dst = claude/dst_name
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(ROOT/src_name, dst)
settings = {
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {"allow": ["Bash(git status:*)", "Bash(npm test:*)", "Bash(npm run build:*)"]}
}
(claude/'settings.json').write_text(json.dumps(settings, indent=2), encoding='utf-8')
print(f'Synced {claude}')
