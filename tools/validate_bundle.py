#!/usr/bin/env python3
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = list((ROOT/'skills').glob('*/SKILL.md'))
agents = list((ROOT/'agents').glob('*.md'))
for p in skills:
    text = p.read_text(encoding='utf-8')
    if not text.startswith('---\n') or '\nname:' not in text[:400] or '\ndescription:' not in text[:1000]:
        errors.append(f'Invalid skill frontmatter: {p.relative_to(ROOT)}')
for p in agents:
    text = p.read_text(encoding='utf-8')
    if '## Mission' not in text:
        errors.append(f'Agent missing mission: {p.relative_to(ROOT)}')
print(f'{len(skills)} skills, {len(agents)} agents')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print('Bundle validation passed.')
