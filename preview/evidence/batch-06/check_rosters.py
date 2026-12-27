"""Verify UI names and counts against the installed English names and the delivered roster."""
from collections import Counter
from csv import DictReader
from io import BytesIO
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from check_preview import OUTPUT, read, read_table, read_text, scripts, string


def validate(data):
    table = 'armed_citizenry_units_to_unit_groups_junctions'
    pattern = re.compile(f'db/(?:main_units|{table})_tables/.*|text/db/.*loc')
    packed = dict(scripts(OUTPUT, 3, pattern))
    original = dict(scripts(data/"db.pack", 1, re.compile('db/main_units_tables/data__')))
    _, english = next(scripts(data/"local_en.pack", 1, re.compile(r"text/db/land_units__\.loc")))
    text = BytesIO(english)
    text.seek(10)
    names = {}
    for _ in range(read(text, "I")):
        key, value = string(text, True), string(text, True)
        read(text, "?")
        names[key] = value
    names.update(read_text(packed['text/db/uncapped_unusual_locations.loc']))
    units = {}
    for db, filename in ((original, 'data__'), (packed, 'uncapped_unusual_locations')):
        rows = read_table(db['db/main_units_tables/'+filename], 'main_units')
        units.update({r[14]: r[5] for r in rows})
    rosters = read_table(packed['db/'+table+'_tables/uncapped_unusual_locations'], table)
    for scale in (140,160):
        with (HERE/f'rosters-{scale}.tsv').open() as stream:
            forms = list(DictReader(stream, delimiter='\t'))
        found = set()
        for row in forms:
            path = HERE/row['Capture']
            assert path.is_file()
            level = 'ulu_'+path.stem[3:]+'_1'
            expected = Counter(r[2] for r in rosters if r[3]==level)
            assert row['In garrison']=='True'
            if expected:
                found.add(level)
            labels = sorted(f"{n} {names['land_units_onscreen_name_'+units[k]]}" for k,n in expected.items())
            observed = sorted(row['UI names and counts'].split(', ')) if row['UI names and counts'] else []
            assert labels == observed, (level, labels, observed)
        assert len(found) == 79 and found == {r[3] for r in rosters}
        print(f"PASS  {scale}% scale, {len(forms)} tooltips, all {len(found)} garrison lists match the English names and packed quantities")


if __name__ == '__main__':
    default = Path.home() / ".local/share/Steam/steamapps/common/Total War WARHAMMER III/data"
    validate(Path(sys.argv[1]) if len(sys.argv)>1 else default)
