import pathlib, re

BS = chr(92)
CHECK = [
    ('source/chapters/' + f.name, f.read_text(encoding='utf-8'))
    for f in sorted((pathlib.Path('source/chapters')).glob('*.tex'))
]

bad = []
for name, t in CHECK:
    lines = t.split(chr(10))
    in_tab = False
    buf = []
    start = 0
    for i, ln in enumerate(lines):
        s = ln.strip()
        if 'begin{tabular}' in ln:
            in_tab = True
            buf = []
            start = i + 1
            continue
        if 'end{tabular}' in ln:
            in_tab = False
            buf = []
            continue
        if not in_tab:
            continue
        if (not s or s.startswith(BS + 'toprule') or s.startswith(BS + 'midrule')
                or s.startswith(BS + 'bottomrule') or s.startswith(BS + 'hline')
                or s.startswith(BS + 'rowcolor') or s.startswith('%')):
            continue
        if not buf:
            start = i + 1
        buf.append(s)
        if s.endswith(BS + BS):
            buf = []
            continue
        # the row continues: look ahead for the continuation
        nxt = None
        for j in range(i + 1, len(lines)):
            t2 = lines[j].strip()
            if (not t2 or t2.startswith(BS + 'toprule') or t2.startswith(BS + 'midrule')
                    or t2.startswith(BS + 'bottomrule') or t2.startswith(BS + 'hline')
                    or t2.startswith(BS + 'rowcolor') or t2.startswith('%')):
                continue
            nxt = t2
            break
        if nxt is None or '&' not in nxt:
            bad.append(f'{name}:{start}  ' + ' '.join(buf)[:70])
            buf = []

print('table rows missing a row break:', len(bad))
for b in bad:
    print('  ', b)
