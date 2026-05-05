#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_FILES = [p for p in ROOT.rglob('*.md') if '.git' not in p.parts]
LINK_RE = re.compile(r'!?(?<!\!)\[[^\]]*\]\(([^)]+)\)')
ALLOWED_SCHEMES = ('http://', 'https://', 'mailto:', '#')

errors: list[str] = []

for md in MARKDOWN_FILES:
    text = md.read_text(encoding='utf-8', errors='ignore')
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split()[0].strip('<>')
        if not target or target.startswith(ALLOWED_SCHEMES):
            continue
        if target.startswith('#'):
            continue
        rel = target.split('#', 1)[0]
        if not rel:
            continue
        candidate = (md.parent / rel).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            errors.append(f'{md.relative_to(ROOT)} -> unsafe local filesystem link: {target}')
            continue
        if not candidate.exists():
            errors.append(f'{md.relative_to(ROOT)} -> missing local link target: {target}')

if errors:
    print('Markdown link sanity check failed:')
    for err in errors:
        print(f' - {err}')
    sys.exit(1)

print(f'Markdown link sanity check passed for {len(MARKDOWN_FILES)} file(s).')
