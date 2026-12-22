#!/usr/bin/env python3
"""One step to bring the site up to date after a batch in the stamp tool.

  python3 -I _dev/sync.py SETS.jsonl STAMPS.jsonl PHOTOS.jsonl [IMAGES_DIR]

1. Rewrites data/collection.json from the tool's three collections in full
   (export each with the artifact database list, one document per line), so
   additions, edits and deletions in the tool all carry over.
2. Copies any new photos from IMAGES_DIR (files named <assetId>.jpg) into
   data/images/, and lists photos that still have no image file.
3. Rebuilds index.html from _dev/artifact-source.html.
Then review `git status`, commit and push; GitHub Pages publishes in a minute.
"""
import pathlib, shutil, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) < 4:
    sys.exit(__doc__)
if len(sys.argv) > 4:
    src = pathlib.Path(sys.argv[4])
    n = 0
    for f in sorted(src.glob('*.jpg')):
        dest = root / 'data/images' / f.name
        if not dest.exists():
            shutil.copyfile(f, dest); n += 1
    print('new images copied:', n)
py = sys.executable
subprocess.run([py, '-I', str(root / '_dev/import-from-tool.py'), *sys.argv[1:4]], check=True)
# Match the tool exactly: drop photos the tool no longer has (git history keeps them).
import json
used = {p.get('assetId') for p in json.loads((root / 'data/collection.json').read_text())['photos']}
gone = [f for f in (root / 'data/images').glob('*.jpg') if f.stem not in used]
for f in gone:
    f.unlink()
print('photos removed because the tool no longer has them:', len(gone))
subprocess.run([py, '-I', str(root / '_dev/build-index.py')], check=True)
