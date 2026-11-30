"""Build the Perfect Drops tables for classic Diablo II LoD 1.14d (PlugY).

Reads the vanilla tables in v1.14d/data and writes the modified ones to
v1.14d/data-perfect. It applies the same rule as the D2R versions (every rolled
min is set to its max) but uses the 1.14d column names, and adds only the
custom cube recipes listed in CUSTOM_RECIPES.

Files are edited line by line, so CRLF line endings, quoting and every cell
the mod doesn't touch stay byte-for-byte the same as the originals.

Usage:  python tools/perfect_114d.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'v1.14d', 'data')
DST = os.path.join(ROOT, 'v1.14d', 'data-perfect')

# Properties whose min/max mean something other than a rolled range
# (damage range, proc chance and skill level, charges, skill pick range,
# time of day). Same list as the D2R versions.
SKIP = {
    'dmg-fire', 'dmg-cold', 'dmg-ltng', 'dmg-mag', 'dmg-pois', 'dmg-norm', 'dmg-elem',
    'hit-skill', 'gethit-skill', 'att-skill', 'kill-skill', 'death-skill', 'levelup-skill',
    'charged', 'skill-rand', 'randclassskill', 'ac/time',
}


def triples(prop, lo, hi, count):
    return [(prop.format(i), lo.format(i), hi.format(i)) for i in range(1, count + 1)]


# file -> list of (property column, min column, max column)
TABLES = {
    'UniqueItems.txt': triples('prop{}', 'min{}', 'max{}', 12),
    'SetItems.txt': triples('prop{}', 'min{}', 'max{}', 9),
    'Runes.txt': triples('T1Code{}', 'T1Min{}', 'T1Max{}', 7),
    'MagicPrefix.txt': triples('mod{}code', 'mod{}min', 'mod{}max', 3),
    'MagicSuffix.txt': triples('mod{}code', 'mod{}min', 'mod{}max', 3),
    'automagic.txt': triples('mod{}code', 'mod{}min', 'mod{}max', 3),
    'qualityitems.txt': triples('mod{}code', 'mod{}min', 'mod{}max', 2),
    'cubemain.txt': (triples('mod {}', 'mod {} min', 'mod {} max', 5)
                     + triples('b mod {}', 'b mod {} min', 'b mod {} max', 5)
                     + triples('c mod {}', 'c mod {} min', 'c mod {} max', 5)),
}

# Columns with no property name that are pinned min = max unconditionally.
PLAIN_PAIRS = {
    'armor.txt': [('minac', 'maxac')],
    # 1.14d keeps a second copy of the superior bonus ranges in these columns.
    'qualityitems.txt': [('ToHitMin', 'ToHitMax'), ('Dam%Min', 'Dam%Max'),
                         ('AC%Min', 'AC%Max'), ('Dur%Min', 'Dur%Max')],
}


def recipe(desc, inputs, output, mod=None):
    return {'description': 'Perfect Mod: ' + desc, 'inputs': inputs, 'output': output, 'mod': mod}


def _sockets():
    rows = []
    for name, itype, top in (('Body Armor', 'tors', 6), ('Helm', 'helm', 3),
                             ('Shield', 'shld', 4), ('Weapon', 'weap', 6)):
        for n in range(1, top + 1):
            scrolls = n - 1
            extra = []
            label = f'{name} (no sockets) + 1 Key'
            if scrolls == 1:
                extra, label = ['tsc'], label + ' + 1 TP Scroll'
            elif scrolls > 1:
                extra, label = [f'"tsc,qty={scrolls}"'], label + f' + {scrolls} TP Scrolls'
            word = 'Socket' if n == 1 else 'Sockets'
            rows.append(recipe(f'{label} -> {n} {word}', [f'"{itype},nos"', 'key'] + extra,
                               'useitem', ('sock', n)))
    return rows


CUSTOM_RECIPES = [
    recipe('Armor + 1 ID Scroll -> Ethereal', ['armo', 'isc'], 'useitem', ('ethereal', 1)),
    recipe('Weapon + 1 ID Scroll -> Ethereal', ['weap', 'isc'], 'useitem', ('ethereal', 1)),
    recipe('Normal Tier Armor + 2 TP Scrolls -> Exceptional', ['"armo,bas"', '"tsc,qty=2"'], '"useitem,mod,exc"'),
    recipe('Normal Tier Weapon + 2 TP Scrolls -> Exceptional', ['"weap,bas"', '"tsc,qty=2"'], '"useitem,mod,exc"'),
    recipe('Exceptional Armor + 3 TP Scrolls -> Elite', ['"armo,exc"', '"tsc,qty=3"'], '"useitem,mod,eli"'),
    recipe('Exceptional Weapon + 3 TP Scrolls -> Elite', ['"weap,exc"', '"tsc,qty=3"'], '"useitem,mod,eli"'),
    recipe('Normal Armor + 2 ID Scrolls -> Superior', ['"armo,nor"', '"isc,qty=2"'], '"usetype,hiq"'),
    recipe('Normal Weapon + 2 ID Scrolls -> Superior', ['"weap,nor"', '"isc,qty=2"'], '"usetype,hiq"'),
    recipe('Low Quality Armor + 2 ID Scrolls -> Superior', ['"armo,low"', '"isc,qty=2"'], '"usetype,hiq"'),
    recipe('Low Quality Weapon + 2 ID Scrolls -> Superior', ['"weap,low"', '"isc,qty=2"'], '"usetype,hiq"'),
] + _sockets()


def prop_name(cell):
    return cell.strip().strip('"').lstrip('*').lower()


def qty(cell):
    """Number of items an input cell asks for (qty=N, default 1)."""
    for part in cell.strip('"').split(',')[1:]:
        if part.startswith('qty='):
            return int(part[4:])
    return 1


def read_lines(name):
    text = open(os.path.join(SRC, name), 'rb').read().decode('latin-1')
    assert text.count('\n') == text.count('\r\n'), f'{name}: mixed line endings'
    return text.split('\r\n')


def write_lines(name, lines):
    open(os.path.join(DST, name), 'wb').write('\r\n'.join(lines).encode('latin-1'))


def perfect(name):
    lines = read_lines(name)
    header = lines[0].split('\t')
    col = {c: i for i, c in enumerate(header)}
    trip = [(col[p], col[a], col[b]) for p, a, b in TABLES.get(name, []) if a in col]
    pairs = [(col[a], col[b]) for a, b in PLAIN_PAIRS.get(name, [])]
    changed = 0
    for n in range(1, len(lines)):
        if not lines[n]:
            continue
        cells = lines[n].split('\t')
        before = list(cells)
        for p, a, b in trip:
            if b < len(cells) and cells[p].strip() and prop_name(cells[p]) not in SKIP and cells[b] != '':
                cells[a] = cells[b]
        for a, b in pairs:
            if b < len(cells) and cells[b] != '':
                cells[a] = cells[b]
        if cells != before:
            changed += 1
            lines[n] = '\t'.join(cells)
    return lines, header, changed


def add_recipes(lines, header):
    col = {c: i for i, c in enumerate(header)}
    end = len(lines) - 1 if lines[-1] == '' else len(lines)
    existing = {l.split('\t')[0] for l in lines[1:end]}
    new = []
    for r in CUSTOM_RECIPES:
        assert r['description'] not in existing, r['description']
        cells = [''] * len(header)
        cells[col['description']] = r['description']
        cells[col['enabled']] = '1'
        cells[col['version']] = '100'
        cells[col['numinputs']] = str(sum(qty(i) for i in r['inputs']))
        for k, value in enumerate(r['inputs'], 1):
            cells[col[f'input {k}']] = value
        cells[col['output']] = r['output']
        if r['mod']:
            prop, value = r['mod']
            cells[col['mod 1']] = prop
            cells[col['mod 1 min']] = cells[col['mod 1 max']] = str(value)
        cells[col['*eol']] = '0'
        new.append('\t'.join(cells))
    return lines[:end] + new + lines[end:], len(new)


def check_conflicts(lines, header):
    """Fail if two enabled recipes ask for exactly the same set of inputs."""
    col = {c: i for i, c in enumerate(header)}
    seen = {}
    for line in lines[1:]:
        if not line:
            continue
        cells = line.split('\t')
        if cells[col['enabled']] != '1':
            continue
        key = tuple(sorted(cells[col[f'input {k}']].strip('"') for k in range(1, 8) if cells[col[f'input {k}']]))
        seen.setdefault(key, []).append(cells[0])
    dupes = [v for v in seen.values() if len(v) > 1]
    assert not dupes, dupes


def main():
    os.makedirs(DST, exist_ok=True)
    names = ['armor.txt', 'automagic.txt', 'cubemain.txt', 'MagicPrefix.txt', 'MagicSuffix.txt',
             'qualityitems.txt', 'Runes.txt', 'SetItems.txt', 'UniqueItems.txt']
    for name in names:
        lines, header, changed = perfect(name)
        added = 0
        if name == 'cubemain.txt':
            lines, added = add_recipes(lines, header)
            check_conflicts(lines, header)
        widths = {len(l.split('\t')) for l in lines if l}
        assert widths == {len(header)}, (name, widths)
        write_lines(name, lines)
        extra = f', {added} custom recipes added' if added else ''
        print(f'{name}: {changed} rows changed{extra}')


if __name__ == '__main__':
    main()
