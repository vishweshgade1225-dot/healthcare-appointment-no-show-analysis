import csv, io, hashlib, sys, zipfile, json, datetime as dt
from collections import Counter
from pathlib import Path
import duckdb
root=Path(__file__).resolve().parents[1]
raw=zipfile.ZipFile(sys.argv[1]).read('KaggleV2-May-2016.csv')
assert hashlib.sha256(raw).hexdigest()=='9132d3e7d0246617df9041d3764f20ad6f08e7b0d9f0997fa254fc5e52eda27d'
db=duckdb.connect()
import tempfile
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'source.csv'
    path.write_bytes(raw)
    db.read_csv(str(path), all_varchar=True).create('bookings')
q=db.sql((root/'sql/cohorts.sql').read_text())
rows=q.fetchall()
labels=['0 Same day','1-3 days','4-7 days','8-14 days','15-30 days','31+ days']
seen=set()
counts=Counter()
miss=Counter()
dates=[]
bad=0
for r in csv.DictReader(io.StringIO(raw.decode())):
    assert r['AppointmentID'] not in seen and r['No-show'] in ('Yes','No') and r['SMS_received'] in ('0','1')
    seen.add(r['AppointmentID'])
    d,s=[dt.date.fromisoformat(r[k][:10]) for k in ('AppointmentDay','ScheduledDay')]
    lag=(d-s).days
    if lag<0:
        bad+=1
        continue
    dates.append(d)
    k=labels[sum(lag>x for x in [0,3,7,14,30])],['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][d.weekday()],['None','Recorded'][int(r['SMS_received'])]
    counts[k]+=1
    miss[k]+=int(r['No-show']=='Yes')
assert rows==sorted((*k,v,miss[k]) for k,v in counts.items())
assert len(seen)==110527 and bad==5
with (root/'results/model.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow(q.columns)
    w.writerows(rows)
totals=[]
for i,l in enumerate(labels):
    a=[r for r in rows if r[0]==l]
    n,b=[sum(r[j] for r in a) for j in (3,4)]
    totals.append((i,n,b))
    print(l,n,b,round(100*b/n,2),round(100*b/sum(miss.values()),2))
print(min(dates),max(dates),len(rows),len(dates),sum(miss.values()))
(root/'sql/snowflake.sql').write_text('WITH t(i,n,b) AS (SELECT * FROM VALUES '+','.join(str(t) for t in totals)+') SELECT SUM(n) booked,SUM(b) missed,ROUND(100*SUM(b)/SUM(n),2) pct,SUM(IFF(i>=4,b,0)) long_missed FROM t;')
if (root/'src/view.html').exists():
    (root/'Dashboard.html').write_text((root/'src/view.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(rows)),encoding='utf8')

