"""Restrict a saved CUPS PPD to one loaded label size."""
import re
import sys
from pathlib import Path

sizes = {'50x30mm': (50,30), '40x20mm': (40,20), '3x1in': (76.2,25.4),
         '2x1in': (50.8,25.4), '4x6in': (101.6,152.4)}
source, size = sys.argv[1:]
width, height = [round(mm * 72 / 25.4, 3) for mm in sizes[size]]
key = f'w{round(width)}h{round(height)}'
dims = f'{width:g} {height:g}'
code = f'<</PageSize[{dims}]/ImagingBBox null>>setpagedevice'
fields = dict(PageSize=code, PageRegion=code, ImageableArea='0 0 '+dims, PaperDimension=dims)
seen = set()
for line in Path(source).read_bytes().decode('latin1').split('\n'):
    line = line.rstrip('\r')
    if re.match(r'^\*(cupsLanguages:|[a-z]{2}(_[A-Z]{2})?[.]|CustomPageSize |ParamCustomPageSize |MaxMedia|HWMargins|VariablePaperSize|Default(PageSize|PageRegion|ImageableArea|PaperDimension):)', line):
        continue
    field = line[1:].split(' ')[0]
    if line.startswith('*') and field in fields:
        if field not in seen:
            print(f'*Default{field}: {key}')
            print(f'*{field} {key}/{size}: "{fields[field]}"')
            seen.add(field)
        continue
    sys.stdout.flush()
    sys.stdout.buffer.write((line+'\n').encode('latin1'))
    sys.stdout.flush()
assert seen == set(fields)
