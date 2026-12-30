from pathlib import Path
import json,csv
root=Path(__file__).resolve().parents[1]
base=root/'07_Power_BI'
def save(path,obj):
    f=base/path
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(obj,indent=2),encoding='utf8')
def schema(name,v='1.0.0'):
    return {'$schema':'https://developer.microsoft.com/json-schemas/fabric/'+('item/'+name).replace('item/../','')+'/'+v+'/schema.json'}
save('Appointments.pbip',{**schema('../pbip/pbipProperties'),'version':'1.0','artifacts':[{'report':{'path':'Appointments.Report'}}],'settings':{'enableAutoRecovery':True}})
save('Appointments.Report/definition.pbir',{**schema('report/definitionProperties','2.0.0'),'version':'4.0','datasetReference':{'byPath':{'path':'../Appointments.SemanticModel'}}})
save('Appointments.SemanticModel/definition.pbism',{'version':'1.0','settings':{}})
path=root/'results/model.csv'
with path.open() as f:
    reader=csv.reader(f)
    cols=next(reader)
    data=list(reader)
columns=[dict(name=c,sourceColumn=c,dataType='string' if c in cols[:3] else 'int64') for c in cols]
m=['#table(type table ['+','.join(c+('=text' if c in cols[:3] else '=Int64.Type') for c in cols)+'],{'+','.join('{'+','.join([json.dumps(v) for v in row[:3]]+row[3:])+'}' for row in data)+'})']
measures=[]
for name,expr,fmt in [('Bookings',"SUM('Activity'[booked])",'#,0'),('Missed visits',"SUM('Activity'[missed])",'#,0'),('Attendance',"[Bookings]-[Missed visits]",'#,0'),('No-show rate',"DIVIDE([Missed visits],[Bookings])",'0.00%'),('Share of misses',"DIVIDE([Missed visits],CALCULATE([Missed visits],REMOVEFILTERS('Activity'[window_label])))",'0.00%')]:
    measures.append(dict(name=name,expression=expr,formatString=fmt))
table=dict(name='Activity',columns=columns,measures=measures,partitions=[dict(name='Activity',mode='import',source=dict(type='m',expression=m))])
save('Appointments.SemanticModel/model.bim',dict(name='Appointments',compatibilityLevel=1600,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',sourceQueryCulture='en-US',annotations=[dict(name='PBI_QueryOrder',value='["Activity"]')],tables=[table])))
r='Appointments.Report/definition/'
save(r+'version.json',{**schema('report/definition/versionMetadata'),'version':'2.0.0'})
save(r+'report.json',{**schema('report/definition/report','2.0.0'),'themeCollection':{'baseTheme':{'name':'CY24SU10','reportVersionAtImport':'5.59','type':'SharedResources'}}})
pg='a1010000000000000001'
save(r+'pages/pages.json',{**schema('report/definition/pagesMetadata'),'pageOrder':[pg],'activePageName':pg})
r+='pages/'+pg+'/'
save(r+'page.json',{**schema('report/definition/page','2.0.0'),'name':pg,'displayName':'Attendance by booking window','displayOption':'FitToPage','width':1280,'height':760})
def visual(i,t,x,y,w,h,**roles):
    name=f'{i:020x}'
    q={}
    for role,fields in roles.items():
        q[role]={'projections':[{'field':{('Column' if c in cols else 'Measure'):{'Expression':{'SourceRef':{'Entity':'Activity'}},'Property':c}},'queryRef':'Activity.'+c} for c in fields]}
    save(r+'visuals/'+name+'/visual.json',{**schema('report/definition/visualContainer','2.1.0'),'name':name,'position':dict(x=x,y=y,width=w,height=h,z=i,tabOrder=i),'visual':dict(visualType=t,query=dict(queryState=q))})
for i,n in enumerate(['Bookings','Attendance','Missed visits','No-show rate']):
    visual(i+1,'card',i*320,0,316,145,Values=[n])
visual(5,'clusteredBarChart',0,155,525,315,Category=['window_label'],Y=['No-show rate'])
visual(6,'slicer',1060,155,220,290,Values=['weekday'])
visual(7,'tableEx',0,490,1050,255,Values=['window_label','Bookings','Attendance','Missed visits','No-show rate','Share of misses'])
visual(8,'clusteredBarChart',530,155,525,315,Category=['window_label'],Y=['Missed visits'])
visual(9,'slicer',1060,470,220,240,Values=['sms'])
