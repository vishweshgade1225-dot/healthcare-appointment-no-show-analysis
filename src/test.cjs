const fs=require('fs'),vm=require('vm'),assert=require('assert'),parts={},buttons=[{setAttribute(){}},{setAttribute(){}}],document={querySelector:s=>parts[s]??={value:'All'},querySelectorAll:()=>buttons};
vm.runInNewContext(fs.readFileSync('Dashboard.html','utf8').split('<script>')[1].split('</script>')[0],{document,location:{hash:''}});
const rows=fs.readFileSync('results/model.csv','utf8').trim().split(/\r?\n/).slice(1).map(x=>x.split(','));
let tests=0;
for(let day of ['All',...new Set(rows.map(x=>x[1]))])for(let sms of ['All','Recorded','None']){
 parts['#day'].value=day;parts['#sms'].value=sms;parts['#sms'].onchange();
 let a=rows.filter(x=>(day=='All'||x[1]==day)&&(sms=='All'||x[2]==sms)),sum=i=>a.reduce((s,x)=>s+Number(x[i]),0),n=sum(3),b=sum(4);
 for(const btn of buttons){
 btn.onclick();assert(!/NaN|undefined|Infinity/.test(JSON.stringify(parts)));
 for(const v of [n,b,n-b])assert(parts.section.innerHTML.includes('<b>'+v.toLocaleString('en-US')+'</b>'));
 assert(parts.section.innerHTML.includes((100*b/n).toFixed(2)+'%'));tests++;
 }}
console.log(tests+' views passed')
