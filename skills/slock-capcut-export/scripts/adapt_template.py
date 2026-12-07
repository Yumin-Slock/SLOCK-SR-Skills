#!/usr/bin/env python3
"""Replace existing text/media slots in a copied Jianying draft.

This preserves the first reel's track and timing structure. It is a practical
adapter for matching layouts, not a general scene-to-timeline converter.
"""
import argparse
import json
import shutil
import uuid
from pathlib import Path


def adapt(source: Path, target: Path, manifest: dict):
    name = manifest.get('project_name')
    if not isinstance(name, str) or not name.strip():
        raise ValueError('manifest.project_name is required')
    if target.exists():
        raise FileExistsError(target)
    shutil.copytree(source, target)
    draft_file = target / 'draft_content.json'
    data = json.loads(draft_file.read_text())
    new_id = str(uuid.uuid4()).upper()
    data['id'] = new_id
    data['name'] = name.strip()
    text_replacements = manifest.get('text_replacements', {})
    media_replacements = manifest.get('media_replacements', {})
    found_text = set()
    found_media = set()

    for material in data.get('materials', {}).get('texts', []):
        if not material.get('content'):
            continue
        content = json.loads(material['content'])
        old = content.get('text')
        if old in text_replacements:
            new = text_replacements[old]
            if not isinstance(new, str) or not new:
                raise ValueError(f'Invalid replacement for {old!r}')
            # The original styling spans may no longer fit. Keep the first
            # style across the complete replacement string.
            styles = content.get('styles', [])
            if styles:
                styles[:] = [styles[0]]
                styles[0]['range'] = [0, len(new)]
            content['text'] = new
            material['content'] = json.dumps(content, ensure_ascii=False, separators=(',', ':'))
            found_text.add(old)

    for kind in ('videos', 'audios', 'images'):
        for material in data.get('materials', {}).get(kind, []):
            raw = material.get('path')
            if not raw:
                continue
            old = Path(raw).name
            if old not in media_replacements:
                continue
            new_source = Path(media_replacements[old]).expanduser().resolve()
            if not new_source.is_file():
                raise FileNotFoundError(new_source)
            dest = target / 'Resources' / 'Replacements' / (material['id'] + new_source.suffix)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(new_source, dest)
            material['path'] = '__SLOCK_DRAFT__/Resources/Replacements/' + dest.name
            material['material_name'] = new_source.stem
            found_media.add(old)

    missing_text = set(text_replacements) - found_text
    missing_media = set(media_replacements) - found_media
    if missing_text or missing_media:
        shutil.rmtree(target)
        raise ValueError(f'Unmatched slots: text={sorted(missing_text)}, media={sorted(missing_media)}')
    draft_file.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    (target / 'draft_info.json').write_text(draft_file.read_text())
    meta_file = target / 'draft_meta_info.json'
    meta = json.loads(meta_file.read_text())
    meta['draft_id'] = new_id
    meta['draft_name'] = name.strip()
    meta_file.write_text(json.dumps(meta, ensure_ascii=False, separators=(',', ':')))
    if manifest.get('cover'):
        cover = Path(manifest['cover']).expanduser().resolve()
        if not cover.is_file():
            raise FileNotFoundError(cover)
        shutil.copy2(cover, target / 'draft_cover.jpg')
    return {'replaced_text': len(found_text), 'replaced_media': len(found_media)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('source_draft', type=Path)
    parser.add_argument('target_draft', type=Path)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    print(json.dumps(adapt(args.source_draft, args.target_draft,
                           json.loads(args.manifest.read_text())), ensure_ascii=False))
