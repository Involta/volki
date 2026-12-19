"""Check names, character maps, spacing, shaping tables and every outline.
Use Python 3 and fonttools[woff]. Run from any directory.
An optional directory containing an earlier set of Involta-*.ttf files
also checks each new face against the previous family.
"""
from pathlib import Path
import sys
from fontTools.ttLib import TTFont
ROOT=Path(__file__).resolve().parents[1]
def compare(a,b):
    assert a.getBestCmap()==b.getBestCmap()
    assert a.getGlyphOrder()==b.getGlyphOrder()
    assert a['hmtx'].metrics==b['hmtx'].metrics
    for tag in ['GDEF','GPOS','GSUB','OS/2','hhea']:
        assert a.getTableData(tag)==b.getTableData(tag),tag
    for g in a.getGlyphOrder():
        assert a['glyf'][g].getCoordinates(a['glyf'])==b['glyf'][g].getCoordinates(b['glyf']),g

for i,style in enumerate('Light Regular Medium SemiBold Bold ExtraBold'.split(),3):
    stem='InvoltaVolki-'+style
    fonts=[]
    for ext in ['ttf','woff2']:
        f=TTFont(ROOT/'fonts'/ext/(stem+'.'+ext),recalcTimestamp=False)
        assert len(f.getBestCmap())==199 and len(f.getGlyphOrder())==214
        assert f['OS/2'].usWeightClass==i*100
        assert f['name'].getDebugName(16)=='Involta Volki'
        assert f['name'].getDebugName(21) in (None, 'Involta Volki')
        assert f['name'].getDebugName(17)==style
        assert f['name'].getDebugName(6)==stem
        assert f['name'].getDebugName(5)=='Version 1.000'
        assert f['head'].fontRevision==1 and f['OS/2'].fsType==0
        assert all(f['glyf'][g].numberOfContours!=0 for u,g in f.getBestCmap().items() if not chr(u).isspace())
        fonts.append(f)
    compare(*fonts)
    if len(sys.argv)>1:
        compare(TTFont(Path(sys.argv[1])/('Involta-'+style+'.ttf')),fonts[0])
    print(stem,'OK')
