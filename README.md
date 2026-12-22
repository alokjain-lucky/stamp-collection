# Stamp collection (backup)

**Site:** https://alokjain-lucky.github.io/stamp-collection/

A view-only copy of Alok's stamp collection, kept outside Claude so the
information is safe. The sets, stamps, research, album codes and photos all
come from the stamp sorting tool in Claude, where new stamps are added and
researched. After each batch, the collection is copied here again.

- `index.html` is built from the tool's own page (`_dev/artifact-source.html`)
  by `_dev/build-index.py`, which swaps Claude's data connection for
  `data/collection.json` and hides adding, editing and printing.
- `data/collection.json` holds every set (with its research, sources and album
  code), every stamp and every photo record.
- `data/images/<id>.jpg` are the original photos; each stamp is shown as a
  crop of its photo.

## Updating after a new batch

The repo is kept matching the tool after every change: each run copies the
whole collection again (sets, stamps, research, album codes and photos), so
additions, edits and deletions all carry over.

1. Export the tool's `sets`, `stamps` and `photos` collections (one JSON
   document per line) and save any new photos as `<assetId>.jpg` in a folder.
2. Run `python3 -I _dev/sync.py sets.jsonl stamps.jsonl photos.jsonl photos-folder/`.
   It rewrites `data/collection.json`, copies new photos into `data/images/`,
   removes photos the tool no longer has, lists any photo still missing, and
   rebuilds `index.html`.
3. If the tool's page itself changed, save it as `_dev/artifact-source.html`
   first; the build stops with a message if a part it adjusts has moved.
4. Commit and push. GitHub Pages publishes the new copy within a minute or two.

Search engines are asked to stay away (`robots.txt` and `noindex`), but anyone
with the address can open the site.
