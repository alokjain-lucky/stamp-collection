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

1. Export the tool's `sets`, `stamps` and `photos` collections (one JSON
   document per line) and run
   `python3 -I _dev/import-from-tool.py sets.jsonl stamps.jsonl photos.jsonl`.
2. Put any new photos in `data/images/` as `<assetId>.jpg`.
3. If the tool's page changed, save it as `_dev/artifact-source.html` and run
   `python3 _dev/build-index.py`.
4. Commit and push. GitHub Pages publishes the new copy within a minute or two.

Search engines are asked to stay away (`robots.txt` and `noindex`), but anyone
with the address can open the site.
