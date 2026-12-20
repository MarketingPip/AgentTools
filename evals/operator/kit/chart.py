import csv, matplotlib as mpl, re, xml.etree.ElementTree as et
mpl.use("svg")
mpl.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"trial"})
import matplotlib.pyplot as plt
rows=list(csv.DictReader(open("input.csv")))
assert len(rows)==5 and len({r["source_row_id"] for r in rows})==5
v=[float(r["percent_yoy_unadjusted"]) for r in rows]
fig=plt.figure(figsize=(10,5.2))
ax=fig.add_axes([.34,.19,.63,.61])
fig.text(.035,.885,'Annual price changes by category',fontsize=20,weight='bold',color='#132c45')
fig.text(.035,.824,'Year-over-year change, unadjusted',fontsize=12,color='#435872')
fig.text(.035,.04,'Source  /  input.csv     •     Observation period unspecified',fontsize=9,color='#435872')
ax.set(xlim=(-8,17),ylim=(4.5,-.5))
ax.set_xticks([-5,0,5,10,15],['−5%','0%','5%','10%','15%'])
ax.grid(axis='x',color='#e0e7ed')
ax.set_axisbelow(True)
ax.set_yticks(range(5),[r["category"] for r in rows],fontsize=11)
ax.tick_params(length=0,pad=8,colors='#132c45')
ax.spines[:].set_visible(False)
for i,x in enumerate(v):
 c='#096e71' if x>=0 else '#b34621'
 ax.barh(i,x,height=.53,color=c,gid=rows[i]['source_row_id'])
 ax.text(x+(.32 if x>=0 else -.32),i,f'{x:+.1f}%',ha='left' if x>=0 else 'right',va='center',weight='bold',color=c)
ax.axvline(0,color='#132c45',lw=1,gid='zero')
fig.savefig('chart.svg',metadata={'Date':None})
svg=et.parse('chart.svg')
def coords(key):
 d=svg.find(f".//*[@id='{key}']").find('{*}path').get('d')
 return list(map(float,re.findall(r'-?\d+(?:\.\d+)?',d)))
zero=coords('zero')[0]
labels=[t.text for t in svg.findall('.//{*}text')]
for category,value,key in list(csv.reader(open('/tmp/input.csv')))[1:]:
 a,b,c,d=coords(key)[:4]
 assert a==zero and abs((c-a)-float(value)*720*.63/25)<1e-5
 assert category in labels and ('+' if float(value)>0 else '')+value+'%' in labels
print('All five categories verified')
