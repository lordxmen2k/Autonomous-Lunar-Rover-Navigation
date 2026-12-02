#!/usr/bin/env python3
"""Verification gates for the finished PDF.

Every gate here is a hard requirement for the book to ship. The script
exits non-zero if any gate fails, so it can be used as a CI step.

Usage:  python3 build/verify.py
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'source'
PDF = SRC / 'main.pdf'

failures = []
notes = []


def gate(name, ok, detail=''):
    if ok:
        print(f'  PASS  {name}' + (f'  ({detail})' if detail else ''))
    else:
        print(f'  FAIL  {name}  {detail}')
        failures.append(name)


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


print('Autonomous Lunar Rover Navigation — verification gates')
print()

# --- 1. the PDF exists ------------------------------------------------
gate('PDF exists', PDF.exists(), str(PDF))
if not PDF.exists():
    print('\nFATAL: no PDF to verify')
    sys.exit(1)

info = sh(f"pdfinfo '{PDF}'")


def field(name):
    m = re.search(rf'^{name}:\s*(.*)$', info, re.M)
    return m.group(1).strip() if m else ''


pages = int(field('Pages') or 0)
size = field('Page size')

# --- 2. trim size 6 x 9 inches ---------------------------------------
m = re.match(r'([\d.]+) x ([\d.]+) pts', size)
w, h = (float(m.group(1)), float(m.group(2))) if m else (0, 0)
gate('trim size is 6 x 9 in', abs(w - 432) < 1 and abs(h - 648) < 1, size)

# --- 3. page count -----------------------------------------------------
gate('page count at least 150', pages >= 150, f'{pages} pages')
notes.append(f'page count: {pages}')

# --- 4. no Type 3 fonts ------------------------------------------------
fonts = sh(f"pdffonts '{PDF}'")
type3 = [ln for ln in fonts.splitlines() if 'Type 3' in ln]
gate('no Type 3 fonts', not type3, f'{len(type3)} found')

# --- 5. all fonts embedded --------------------------------------------
rows = [ln.split() for ln in fonts.splitlines()[2:] if ln.strip()]
not_embedded = [r[0] for r in rows if len(r) > 3 and r[3] == 'no']
gate('all fonts embedded', not not_embedded, ', '.join(not_embedded[:5]))

# --- 6. PDF bookmarks --------------------------------------------------
try:
    import pypdf
    reader = pypdf.PdfReader(str(PDF))
    def flatten(o):
        n = 0
        for it in o:
            n += flatten(it) if isinstance(it, list) else 1
        return n
    marks = flatten(reader.outline)
    gate('PDF bookmarks present', marks >= 40, f'{marks} entries')
    meta = reader.metadata
    gate('PDF title metadata set',
         bool(meta and meta.title), (meta.title if meta else ''))
    gate('PDF author metadata set',
         bool(meta and meta.author), (meta.author if meta else ''))
except ImportError:
    notes.append('pypdf unavailable: bookmark and metadata gates skipped')
except Exception as exc:
    gate('PDF structure readable', False, str(exc))

# --- 7. no unresolved references ---------------------------------------
log = (SRC / 'main.log').read_text(errors='ignore')
undef = re.findall(r'Reference .([^ ]+). on page .*?undefined', log)
gate('no undefined references', not undef, ', '.join(sorted(set(undef))[:8]))
gate('no LaTeX errors in the log', '! LaTeX Error' not in log and
     not re.search(r'^! ', log, re.M), '')

# --- 8. no missing glyphs ---------------------------------------------
missing_glyph = re.findall(r'Missing character: There is no (.) \(U\+([0-9A-F]+)\)',
                            log)
gate('no missing glyphs', not missing_glyph,
     ', '.join(sorted(set(g[1] for g in missing_glyph))[:8]))

# --- 9. environment balance in every chapter ---------------------------
unclosed = []
for f in sorted((SRC / 'chapters').glob('*.tex')):
    t = f.read_text(encoding='utf-8')
    stack = []
    for mt in re.finditer(r'\\(begin|end)\{([^}]*)\}', t):
        kind, env = mt.group(1), mt.group(2)
        line = t[:mt.start()].count('\n') + 1
        if kind == 'begin':
            stack.append((env, line))
        elif stack and stack[-1][0] == env:
            stack.pop()
        else:
            unclosed.append(f'{f.name}: stray end{{{env}}} at line {line}')
    if stack:
        unclosed.append(f'{f.name}: unclosed {stack}')
gate('chapter environments balanced', not unclosed, '; '.join(unclosed[:4]))

# --- 10. no stray LaTeX markers in the extracted text -----------------
text = sh(f"pdftotext '{PDF}' -")
stray = []
for pat in (r'\\begin\{', r'\\end\{', r'\\item', r'\\textbf', r'\\end\{deeper\}'):
    if re.search(pat, text):
        stray.append(pat)
gate('no raw LaTeX markers in the text', not stray, ', '.join(stray))

# --- 11. every chapter and part present in the PDF text ----------------
for n in range(1, 25):
    if not re.search(rf'Chapter {n}([^0-9]|$)', text, re.I):
        failures.append(f'chapter {n} missing from the text')
gate('all 24 chapters present', not any(f.startswith('chapter') for f in failures),
     '')

# --- 11b. nothing runs past the measure ---------------------------------
overfull = []
for m in re.finditer(r'Overfull \\hbox \(([0-9.]+)pt too wide\)', log):
    overfull.append(float(m.group(1)))
worst = max(overfull) if overfull else 0.0
gate('no overfull boxes', worst <= 1.0,
     f'{len(overfull)} overfull, worst {worst:.2f}pt')

# --- 12. the index is populated ----------------------------------------
idx = (SRC / 'main.ind').read_text(errors='ignore') if (SRC / 'main.ind').exists() else ''
entries = len([ln for ln in idx.splitlines() if ln.lstrip().startswith(chr(92)+'item')])
gate('index populated', entries >= 100, f'{entries} entries')

# --- 13. figures -------------------------------------------------------
figs = sorted((ROOT / 'figures').glob('fig_*.pdf'))
gate('figure files present', len(figs) >= 6, f'{len(figs)} figures')
img_count = text.count('Figure ')
gate('figures referenced in the text', img_count >= 6, f'{img_count} references')

print()
if notes:
    for n in notes:
        print('  note:', n)
print()
if failures:
    print(f'FAILED: {len(failures)} gate(s) failed')
    for f in failures:
        print('   -', f)
    sys.exit(1)
print('ALL GATES PASSED')
