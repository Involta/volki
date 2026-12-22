"""Build Volki 1.000 using only the six UFO projects and their companion TTX files."""
from pathlib import Path
from types import SimpleNamespace
import argparse
import hashlib
from fontTools.ttLib import TTFont, newTable
from fontTools.ufoLib import UFOReader
from fontTools.pens.ttGlyphPen import TTGlyphPointPen
from fontTools.ttLib.tables import otBase

ROOT = Path(__file__).resolve().parents[1]

def build(ufo, dest):
    f = TTFont(recalcTimestamp=False)
    f.importXML(str(ufo.with_suffix('.ttx')))
    order = f.getGlyphOrder()
    glyf = f['glyf'] = newTable('glyf')
    glyf.glyphs = {}
    glyf.glyphOrder = order
    f['loca'] = newTable('loca')
    f['hmtx'] = newTable('hmtx')
    f['hmtx'].metrics = {}
    cmap = {}
    with UFOReader(ufo) as reader:
        info = SimpleNamespace()
        reader.readInfo(info)
        if info.unitsPerEm != f['head'].unitsPerEm:
            raise ValueError('UFO and TTX unitsPerEm disagree')
        gs = reader.getGlyphSet()
        if set(gs.keys()) != set(order):
            raise ValueError('Glyph set changed. Update the TTX GlyphOrder and layout tables.')
        if reader.readKerning() or reader.readFeatures().strip():
            raise ValueError('This build expects layout in the companion TTX only.')
        for name in order:
            pen = TTGlyphPointPen(None)
            obj = SimpleNamespace(width=0, unicodes=[], lib={})
            gs.readGlyph(name, obj, pen)
            g = glyf.glyphs[name] = pen.glyph()
            if g.isComposite():
                raise ValueError('Decompose components before export: '+name)
            g.recalcBounds(glyf)
            lsb = g.xMin if g.numberOfContours else obj.lib.get('ru.involta.emptyLSB', 0)
            f['hmtx'].metrics[name] = (round(obj.width), lsb)
            for cp in obj.unicodes:
                if cp in cmap:
                    raise ValueError('Duplicate Unicode mapping: '+name)
                cmap[cp] = name
    for table in f['cmap'].tables:
        table.cmap = dict(cmap)
    for fmt in ['ttf', 'woff2']:
        (dest/fmt).mkdir(parents=True, exist_ok=True)
    ttf = dest/'ttf'/(ufo.stem+'.ttf')
    f.save(ttf)
    with TTFont(ttf, recalcTimestamp=False) as web:
        web.flavor = 'woff2'
        web.save(dest/'woff2'/(ufo.stem+'.woff2'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT/'build')
    parser.add_argument('--verify', action='store_true', help='compare against original 1.000 release hashes')
    args = parser.parse_args()
    if not getattr(otBase, 'have_uharfbuzz', False):
        raise RuntimeError('Install uharfbuzz from requirements.txt before building')
    projects = sorted((ROOT/'sources').glob('*.ufo'))
    if len(projects)!=6:
        raise ValueError('Expected all six sources')
    for project in projects:
        build(project, args.out)
    if args.verify:
        errors = []
        lines = (ROOT/'SHA256SUMS').read_text().splitlines()
        if len(lines)!=12:
            raise ValueError('Expected 12 release checksums')
        for line in lines:
            expected, path = line.split('  ')
            ok = hashlib.sha256((args.out/path).read_bytes()).hexdigest() == expected
            print('OK  ' if ok else 'FAIL', path)
            if not ok:
                errors.append(path)
        if errors:
            raise SystemExit('Release mismatch: '+', '.join(errors))
