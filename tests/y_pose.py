"""Controllo offline. Passare directory poses precedente e rigenerata con scenes.py."""
import sys,json,math
from pathlib import Path

old,new=map(Path,sys.argv[1:3])
for i in range(33):
    a,b=[json.loads((path/f'y{i:02}.json').read_text()) for path in (old,new)]
    assert a['body']==b['body'] and a['legs']==b['legs']
    assert b['props'][:len(a['props'])]==a['props']
    assert abs(b['body'][1][2]-math.sin(math.radians(60)))<1e-6
    assert len(b['arms'])==len(b['weights'])==2
    for original,arm,(center,axis) in zip(a['arms'],b['arms'],b['weights']):
        assert original[:4]==arm[:4] and arm[4] is True
        wrist,fore=arm[2:4]
        assert math.dist(center,[w+.05*v for w,v in zip(wrist,fore)])<1e-6
        assert abs(sum(x*y for x,y in zip(axis,fore)))<1e-6
print('33 pose · 66 prese chiuse, assi perpendicolari, panca e traiettorie invariate')
