#!/usr/bin/env python3
"""Writes data/collection.json from the stamp tool's database export.

Usage (from the repository root):
  python3 -I _dev/import-from-tool.py SETS.jsonl STAMPS.jsonl PHOTOS.jsonl
Each file is one document per line as the tool's database lists them
(an object with id and data). Photos are copied separately into
data/images/<assetId>.jpg. The error log collection is not copied.
"""
import json, sys, time, pathlib

root = pathlib.Path(__file__).resolve().parent.parent

def rows(path):
    out = []
    for line in open(path, encoding='utf-8'):
        i = line.find('{')
        if i < 0:
            continue
        doc = json.loads(line[i:])
        data = dict(doc.get('data') or {})
        data['id'] = doc['id']
        out.append(data)
    return sorted(out, key=lambda d: (d.get('at') or 0, d['id']))

sets, stamps, photos = (rows(p) for p in sys.argv[1:4])
coll = {
    'exportedAt': int(time.time() * 1000),
    'source': 'Stamp sorting tool (Claude artifact)',
    'counts': {'sets': len(sets), 'stamps': len(stamps), 'photos': len(photos)},
    'sets': sets, 'stamps': stamps, 'photos': photos,
}
(root / 'data/collection.json').write_text(json.dumps(coll, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
missing = [p['assetId'] for p in photos if p.get('assetId') and not (root / f"data/images/{p['assetId']}.jpg").exists()]
print('collection.json:', coll['counts'], '| photos missing an image file:', missing or 'none')
