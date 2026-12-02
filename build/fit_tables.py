#!/usr/bin/env python3
"""Make every table and display in the book fit the 4.6 inch measure."""
import pathlib

BS = chr(92)
TW = BS + 'textwidth'


def set_face_before(path, anchor, face='footnotesize'):
    """Set the font of the table that follows a given anchor."""
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    i = t.index(anchor)
    head = t[:i]
    j = head.rfind(BS + 'small')
    if j < 0:
        return 0
    t = t[:j] + BS + face + t[j + len(BS + 'small'):]
    p.write_text(t, encoding='utf-8')
    return 1


def replace(path, old, new):
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    n = t.count(old)
    t = t.replace(old, new)
    p.write_text(t, encoding='utf-8')
    return n


CH = 'source/chapters/'

print('ch18 spec:', replace(CH + 'ch18.tex',
      '@{}L{0.15' + TW + '}L{0.12' + TW + '}X L{0.17' + TW + '}r@{}',
      '@{}L{0.145' + TW + '}L{0.145' + TW + '}X L{0.165' + TW + '}r@{}'))

TOKENS = [
    ('ANR26650M1B', 'ANR26650' + BS + '-M1B'),
    ('BFS-U3-16S2C-CS', 'BFS-U3-16S2C' + BS + '-CS'),
    ('945-13766-0000-000', '945-13766' + BS + '-0000' + BS + '-000'),
    ('SpeedyBee', 'Speedy' + BS + '-Bee'),
    ('UNPROTECTED;', 'UNPROT' + BS + '-ECTED;'),
    ('Raspberry', 'Rasp' + BS + '-berry'),
    ('Waveshare', 'Wave' + BS + '-share'),
    ('SpaceClimber', 'Space' + BS + '-Climber'),
    ('Perseverance', 'Persev' + BS + '-erance'),
    ('Manufacturer', 'Manuf' + BS + '-acturer'),
]
for path in sorted(pathlib.Path(CH).glob('*.tex')):
    t = path.read_text(encoding='utf-8')
    orig = t
    for a, b in TOKENS:
        t = t.replace(a, b)
    if t != orig:
        path.write_text(t, encoding='utf-8')
        print('break points added in', path.name)

TABLES = [(CH + 'ch04.tex', 'tab:cot'),
           (CH + 'ch04.tex', 'tab:missions'),
           (CH + 'ch17.tex', 'tab:power'),
           (CH + 'ch20.tex', 'tab:rails'),
           (CH + 'ch14.tex', 'tab:chassis'),
           (CH + 'ch15.tex', 'tab:torque'),
           (CH + 'ch16.tex', 'tab:battery'),
           (CH + 'ch18.tex', 'tab:tiers')]
for path, anchor in TABLES:
    n = set_face_before(path, anchor)
    if n:
        print('footnotesize set for', path, anchor)
