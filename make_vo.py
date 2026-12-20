import re,os,subprocess,json,math
S=open('scene.html',encoding='utf-8').read()
blk=re.search(r'const SUBS=\[(.*?)\n\];',S,re.S).group(1)
items=re.findall(r"\[([\d.]+),([\d.]+),'([^']*)',(\d+)\]",blk)
os.makedirs('audio/vo',exist_ok=True)
def dur(p):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
        '-of','csv=p=0',p],capture_output=True,text=True).stdout.strip())
def say(txt,spd,out):
    subprocess.run(['espeak-ng','-v','th','-s',str(int(spd)),'-p','42','-a','190','-w',out,txt],
                   check=True,capture_output=True)
plan=[]
for i,(s,e,txt,hi) in enumerate(items):
    s,e=float(s),float(e); phrase=txt.replace('|',' ')
    raw=f'audio/vo/p{i:03d}_raw.wav'; fin=f'audio/vo/p{i:03d}.wav'
    say(phrase,165,raw); d0=dur(raw)
    slot=e-s; target=max(0.55,min(slot-0.30,4.2))
    spd=max(115,min(235,165*d0/target))
    say(phrase,spd,fin); d1=dur(fin)
    plan.append({'i':i,'start':round(s+0.12,3),'dur':round(d1,3),'slot':round(slot,2),
                 'spd':int(spd),'txt':phrase})
json.dump(plan,open('audio/vo/plan.json','w'),ensure_ascii=False,indent=0)
over=[p for p in plan if p['start']+p['dur']>float(items[p['i']][1])+0.05]
print(f"{len(plan)} phrases | speech total {round(sum(p['dur'] for p in plan),1)}s | overruns {len(over)}")
for p in over[:8]: print("  over:",p['i'],p['txt'],p['dur'],'slot',p['slot'])
