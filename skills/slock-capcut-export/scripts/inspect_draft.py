#!/usr/bin/env python3
"""Inspect a Jianying draft's local media references and edit structure."""
import argparse
import json
from collections import Counter
from pathlib import Path

def inspect(draft: Path):
    data = json.loads((draft / 'draft_content.json').read_text())
    materials = data.get('materials', {})
    tracks = data.get('tracks', [])
    segments = [s for t in tracks for s in t.get('segments', [])]
    text_count = len(materials.get('texts', []))
    media = [m for kind in ('videos', 'audios', 'images') for m in materials.get(kind, [])]
    missing = []
    external = []
    for m in media:
        raw = m.get('path')
        if not raw:
            continue
        if raw.startswith('__SLOCK_DRAFT__/'):
            path = draft / raw.removeprefix('__SLOCK_DRAFT__/')
        elif Path(raw).is_absolute():
            path = Path(raw)
            external.append(raw)
        else:
            path = draft / raw
        if not path.exists():
            missing.append(raw)
    return {
        'tracks': len(tracks), 'segments': len(segments),
        'track_types': dict(Counter(t.get('type', 'unknown') for t in tracks)),
        'editable_text_materials': text_count,
        'audio_materials': len(materials.get('audios', [])),
        'missing_media': missing, 'external_media': external,
    }

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('draft', type=Path)
    args = p.parse_args()
    result = inspect(args.draft)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(1 if result['missing_media'] else 0)
