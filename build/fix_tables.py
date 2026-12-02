#!/usr/bin/env python3
"""Repair the tables: restore the lost cell separators and make every
table fit the 4.6 inch measure of the 6 x 9 trim.

The row-colour relocation that happened earlier also removed a cell
separator in nine rows of the Chapter 18 tier table, so the Low and Mid
columns had merged. Those rows are rebuilt first, and then every table
that overran the measure is converted to a wrapping tabularx or set in a
smaller face.
"""
import pathlib
import re

BS = chr(92)


def fix_tier_table(path):
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    # (text before the Mid cell, the Mid cell's first token)
    splits = [
        ('Compute & Pi 5 8' + BS + ',GB ' + BS + '$175 ', 'Orin Nano Super'),
        ('Cameras & 2' + BS + '$' + BS + 'times$OV9281-160 ' + BS + '$60 ', 'OAK-D Pro'),
        ('IMU & BNO055 ' + BS + '$29.95 ', 'BNO085'),
        ('Motors & 4' + BS + '$' + BS + 'times$JGA25-370 ' + BS + '$31 ', '4' + BS + '$' + BS + 'times$Pololu'),
        ('Wheels & 4 ' + BS + '$32--160 ', '4 ' + BS + '$32--160'),
        ('Cells & 6' + BS + '$' + BS + 'times$30Q ' + BS + '$30 ', '6' + BS + '$' + BS + 'times$30Q + 2S3P'),
        ('Solar & 10' + BS + ',W ' + BS + '$50 ', 'CN3791'),
        ('Charging & bq24074 ' + BS + '$27 ', '---'),
        ('Chassis & PETG + fasteners ' + BS + '$50 ', '20' + BS + '$' + BS + 'times$20 profile'),
        ('Misc & ' + BS + '$80 ', 'regs, connectors, RC'),
    ]
    fixed = 0
    for head, marker in splits:
        pat = re.compile(re.escape(head) + r'\s*' + re.escape(marker))
        new, k = pat.subn(head + ' & ' + marker, t)
        if k:
            t = new
            fixed += k
    p.write_text(t, encoding='utf-8')
    return fixed


def wrap_table(path, spec_old, spec_new, label=None, font=None):
    """Convert one tabular to a wrapping tabularx of the given width."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    old = BS + 'begin{tabular}{' + spec_old + '}'
    new = BS + 'begin{tabularx}{' + BS + 'textwidth}{' + spec_new + '}'
    if old not in t:
        return False
    t = t.replace(old, new, 1)
    # the matching end tag, within the same table
    i = t.index(new)
    j = t.index(BS + 'end{tabular}', i)
    t = t[:j] + BS + 'end{tabularx}' + t[j + len(BS + 'end{tabular}'):]
    if font:
        k = t.rindex(BS + 'small', 0, i)
        t = t[:k] + BS + font + t[k + len(BS + 'small'):]
    p.write_text(t, encoding='utf-8')
    return True


def set_font(path, size='footnotesize', count=1, near=None):
    """Set the font of a table to a smaller face."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    n = 0
    for m in list(re.finditer(re.escape(BS + 'small'), t)):
        if near is None or near in t[m.start():m.start() + 400]:
            t = t[:m.start()] + BS + size + t[m.end():]
            n += 1
            if n >= count:
                break
    p.write_text(t, encoding='utf-8')
    return n


CH = 'source/chapters/'

print('tier table rows repaired:', fix_tier_table(CH + 'ch18.tex'))

# --- tables that need wrapping rather than a smaller face -----------------
JOBS = [
    (CH + 'ch18.tex', 'lrrr',
     '@{}L{0.21' + BS + 'textwidth}L{0.22' + BS + 'textwidth}L{0.23' + BS + 'textwidth}L{0.22' + BS + 'textwidth}@{}',
     'tab:tiers'),
    (CH + 'ch18.tex', 'llllr',
     '@{}L{0.17' + BS + 'textwidth}L{0.14' + BS + 'textwidth}L{0.24' + BS + 'textwidth}L{0.20' + BS + 'textwidth}r@{}',
     'tab:bomcompute'),
    (CH + 'ch18.tex', 'llllr',
     '@{}L{0.17' + BS + 'textwidth}L{0.14' + BS + 'textwidth}L{0.24' + BS + 'textwidth}L{0.20' + BS + 'textwidth}r@{}',
     'tab:bommotion'),
    (CH + 'ch18.tex', 'llllr',
     '@{}L{0.17' + BS + 'textwidth}L{0.14' + BS + 'textwidth}L{0.24' + BS + 'textwidth}L{0.20' + BS + 'textwidth}r@{}',
     'tab:bompower'),
    (CH + 'ch18.tex', 'llllr',
     '@{}L{0.17' + BS + 'textwidth}L{0.14' + BS + 'textwidth}L{0.24' + BS + 'textwidth}L{0.20' + BS + 'textwidth}r@{}',
     'tab:bomstruct'),
    (CH + 'ch04.tex', 'lrrll',
     '@{}L{0.19' + BS + 'textwidth}rL{0.19' + BS + 'textwidth}L{0.21' + BS + 'textwidth}L{0.18' + BS + 'textwidth}@{}',
     'tab:missions'),
    (CH + 'ch14.tex', 'llp{62mm}',
     '@{}L{0.25' + BS + 'textwidth}L{0.23' + BS + 'textwidth}L{0.40' + BS + 'textwidth}@{}',
     'tab:chassis'),
    (CH + 'ch17.tex', 'lrrl',
     '@{}L{0.27' + BS + 'textwidth}rrL{0.36' + BS + 'textwidth}@{}',
     'tab:power'),
    (CH + 'ch20.tex', 'llll',
     '@{}L{0.11' + BS + 'textwidth}L{0.27' + BS + 'textwidth}L{0.21' + BS + 'textwidth}L{0.29' + BS + 'textwidth}@{}',
     'tab:rails'),
]

for path, old, new, label in JOBS:
    ok = wrap_table(path, old, new, label)
    print(('wrapped ' if ok else 'MISS    ') + path + '  ' + label)

# --- tables that only need a smaller face ---------------------------------
SMALL = [
    (CH + 'ch04.tex', 'llrrrrr', 'tab:cot'),
    (CH + 'ch15.tex', 'lrrrrr', 'tab:torque'),
    (CH + 'ch16.tex', 'rrrrr', 'tab:battery'),
]
for path, spec, label in SMALL:
    n = set_font(path, 'footnotesize', 1, near=label)
    print('small face', path, label, n)

# --- the directory listing in Chapter 21 ----------------------------------
p = pathlib.Path(CH + 'ch21.tex')
t = p.read_text(encoding='utf-8')
t = t.replace('watchdog' + BS + 'idx{watchdog}, emergency state', 'watchdog, emergency state')
t = t.replace('structured logging' + BS + 'idx{logging}', 'structured logging')
p.write_text(t, encoding='utf-8')
print('chapter 21 listing cleaned')
