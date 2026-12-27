from pathlib import Path

from zipfile import ZipFile
from struct import unpack
import re,hashlib
shots=Path(__file__).resolve().parent
out=Path('workshop/r2.6')
archive=Path('dist-preview/Unusual Locations Uncapped Workshop preview.zip')
thumbs=re.findall(r'<a href="([^"]+)" aria-current="(?:true|false)" aria-label="View image (\d+) of 75">',(out/'preview.html').read_text())
expected=['uncapped_unusual_locations.png']
for n in range(1,71):
    expected.append(f'gallery/ulu-tooltip-{n:02}.png')
    if n in [33,34,63,68]:expected.append(f'gallery/ulu-ror-{n}.png')
assert [(p,int(i)) for p,i in thumbs]==list(zip(expected,range(1,76)))
with ZipFile(archive) as z:
    assert z.testzip() is None
    for path,n in thumbs:
        blob=z.read(path)
        w,h=unpack('>II',blob[16:24])
        assert blob==(out/path).read_bytes()
        if 'ror' in path:
            assert (w,h)==(2560,1440)
            assert blob==(shots/'battles'/Path(path).name).read_bytes()
        print(n,path,w,h,hashlib.sha256(blob).hexdigest())
for base in ('cover.png',expected[0]):assert (out/base).read_bytes()==(Path('workshop/r2.5')/base).read_bytes()
for size in ('140','160'):
    files=list((shots/size).glob('*.webp'))
    assert len(files)==26
    print('PASS',size,'% UI',len(files),'screens')
assert len(list((shots/'choices').glob('*.webp')))==12
print('PASS 75 slides, four source pairings, 12 choices, unchanged cover and launcher. Offline ZIP',hashlib.sha256(archive.read_bytes()).hexdigest())

# A separate folder of originals lets the author review all four stat cards together.
from zipfile import ZipInfo
battle_zip = archive.with_name('Unusual Locations Uncapped - RoR screenshots.zip')
originals = [shots / 'battles' / f'ulu-ror-{site}.png' for site in (33, 34, 63, 68)]
with ZipFile(battle_zip, 'w') as bundle:
    for original in originals:
        bundle.writestr(ZipInfo(original.name), original.read_bytes())
with ZipFile(battle_zip) as bundle:
    assert bundle.namelist() == [path.name for path in originals]
    assert all(bundle.read(path.name) == path.read_bytes() for path in originals)
print('PASS four original battle captures', hashlib.sha256(battle_zip.read_bytes()).hexdigest())
