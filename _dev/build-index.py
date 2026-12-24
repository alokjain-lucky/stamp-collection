#!/usr/bin/env python3
"""Builds index.html from the Claude stamp tool's page (_dev/artifact-source.html).

The tool's page is kept as it is. This script only:
  - adds a small layer (window.claude) that reads the collection from
    data/collection.json and the photos from data/images/, view only;
  - hides the buttons that add or change things;
  - keeps search engines out.
Run from the repository root:  python3 _dev/build-index.py
"""
import pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / '_dev/artifact-source.html').read_text(encoding='utf-8')
layer_css = (root / '_dev/site-layer.css').read_text(encoding='utf-8')
layer_js = (root / '_dev/site-layer.js').read_text(encoding='utf-8')

def first(s, old, new, expect=1):
    n = s.count(old)
    if n != expect:
        sys.exit(f'build-index: expected {expect} of {old[:70]!r}, found {n}. The tool page changed; update this script.')
    return s.replace(old, new, 1)

s = src
s = first(s, '<title>Stamp sorting tool</title>',
          '<title>Stamp collection</title>\n<meta name="robots" content="noindex, nofollow, noarchive, noimageindex">\n'
          '<meta name="referrer" content="no-referrer">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">')
i = s.index('</style>')  # the tool's own first style block; the second is inside a print template
s = s[:i] + '\n/* ---- backup site layer ---- */\n' + layer_css + '\n' + s[i:]
s = first(s, '<claude-share></claude-share>', '')
s = first(s, '<div class="toast" id="toast" role="status"></div>\n\n<script>',
          '<div class="toast" id="toast" role="status"></div>\n<script>\n' + layer_js + '\n</script>\n\n<script>')
s = first(s, "return ph.assetId?'/_blob/'+ph.assetId:''", "return ph.assetId?'data/images/'+ph.assetId+'.jpg':''")
s = first(s, "if(S.canWrite===false){p.classList.add('bad');t.textContent='View only';return}",
          "if(S.canWrite===false){p.classList.add('ok');t.textContent=window.__stampsPill||'Backup copy';return}")
s = first(s, "function viewOnly(){toast('You can view this collection but not change it. Ask the owner to invite you as an editor.')}",
          "function viewOnly(){toast('This is a view-only backup. Changes are made in the stamp tool, then copied here.')}")
s = first(s, "toast('Couldn\\'t load your saved stamps. Reload the page to try again.')",
          "toast('Couldn\\'t load the collection. Reload the page to try again.')")
# No printing on this site: drop the print filter and the printed count.
s = first(s, "['notprinted','Not printed'],", '')
s = first(s, "${comp} complete · ${sng} single${sng===1?'':'s'} · ${pr} printed${dd?", "${comp} complete · ${sng} single${sng===1?'':'s'}${dd?")
# Show the research in full and drop editing hints.
s = first(s, '<p class="small muted" style="margin:0 0 6px">Tap a line to correct it.</p>', '')
s = first(s, '<details class="more"><summary>Checklist: tick the stamps you have</summary>', '<details class="more" open><summary>Checklist</summary>')
s = first(s, '<label class="f" for="setNotes">Printed on the page. Saved as you type.</label><textarea id="setNotes"',
          '<label class="f" for="setNotes">Notes</label><textarea id="setNotes" readonly')
s = first(s, 'Write their set codes in your album, then mark them as noted.',
          'Stamps not yet marked as noted in the stamp tool.')
s = first(s, "`<b>Learn more about this stamp</b><p class=\"small muted\" style=\"margin:4px 0 12px\">Claude looks this stamp up${S.limits?.webSearch?' online':''}: catalogue numbers, designer, printing, varieties and the story behind the design. The research is saved, so it isn't repeated.</p>`",
          '`<span class="nores"></span>`')
s = first(s, '<div class="toast" id="toast" role="status"></div>\n<script>',
          '<footer class="sitefoot">A view-only copy of the stamp sorting tool. Stamps are added and researched there, then copied here.</footer>\n<div class="toast" id="toast" role="status"></div>\n<script>')
s = first(s, ". Write the code in your album, then tap Noted.`", ", not yet marked as noted in the stamp tool.`")
s = first(s, '<p class="muted">New stamps show up here until you mark them as noted.</p>', '<p class="muted">New stamps show up here until they are marked as noted in the stamp tool.</p>')

# stats row: no album-labels tile on the site (labels are a tool-only feature)
s = first(s, "  ${tile('Album labels',`${lbDone} of ${lb.length}`,lb.length-lbDone?`${lb.length-lbDone} still to print`:'all printed')}\n", '')

(root / 'index.html').write_text(s, encoding='utf-8')
print('index.html written,', len(s), 'characters')
