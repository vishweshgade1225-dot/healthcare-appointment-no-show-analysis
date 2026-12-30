import csv,json,re
from pathlib import Path
p=Path('07_Power_BI')
table=json.loads(next(p.rglob('model.bim')).read_text())['model']['tables'][0]
data=list(csv.reader(open('results/model.csv')))
m=table['partitions'][0]['source']['expression'][0]
assert all('{'+','.join([json.dumps(x) for x in r[:3]]+r[3:])+'}' in m for r in data[1:])
names={r['name'] for r in table['columns']+table['measures']}
vis=list(p.rglob('visual.json'))
assert len(vis)==9
for v in vis:
    for ref in re.findall(r'"Property": "([^"]+)"',v.read_text()):
        assert ref in names
print('60 embedded groups and 9 visual bindings checked')

