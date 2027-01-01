"""Build a CUPS PPD with all configured sizes. First size is the default."""
import re
import sys
from pathlib import Path

source, stock = sys.argv[1:]
options = {}
for size in stock.split(','):
    match = re.fullmatch(r'(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)(mm|in)', size)
    if not match:
        sys.exit(f'Invalid label size: {size}')
    scale = 72 / 25.4 if match[3] == 'mm' else 72
    width, height = (round(float(match[i]) * scale, 3) for i in (1, 2))
    key = f'w{round(width)}h{round(height)}'
    if key in options or min(width, height) < 1:
        sys.exit(f'Duplicate or invalid label size: {size}')
    dims = f'{width:g} {height:g}'
    code = f'<</PageSize[{dims}]/ImagingBBox null>>setpagedevice'
    fields = dict(PageSize=code, PageRegion=code, ImageableArea='0 0 '+dims, PaperDimension=dims)
    options[key] = (size, fields)

default = next(iter(options))
seen = set()
for line in Path(source).read_bytes().decode('latin1').split('\n'):
    line = line.rstrip('\r')
    if re.match(r'^\*(cupsLanguages:|[a-z]{2}(_[A-Z]{2})?[.]|CustomPageSize |ParamCustomPageSize |MaxMedia|HWMargins|VariablePaperSize|Default(PageSize|PageRegion|ImageableArea|PaperDimension):)', line):
        continue
    field = line[1:].split(' ')[0]
    if line.startswith('*') and field in fields:
        if field not in seen:
            print(f'*Default{field}: {default}')
            for key, (size, values) in options.items():
                print(f'*{field} {key}/{size}: "{values[field]}"')
            seen.add(field)
        continue
    sys.stdout.flush()
    sys.stdout.buffer.write((line+'\n').encode('latin1'))
    sys.stdout.flush()
assert seen == set(fields)
