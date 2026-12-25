import subprocess,json,itertools
W='C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/V2/'
def note(p,d,ch=False):
    s=p[0];a={'#':1,'b':-1}.get(p[1:-1],0)
    return f"<note>{'<chord/>' if ch else ''}<pitch><step>{s}</step>{f'<alter>{a}</alter>' if a else ''}<octave>{p[-1]}</octave></pitch><duration>{d}</duration><voice>1</voice></note>"
def chord(ps,d): return ''.join(note(p,d,i>0) for i,p in enumerate(ps))
def score(fifths,mode,chs):
    m1=f"<measure number='1'><attributes><divisions>1</divisions><key><fifths>{fifths}</fifths><mode>{mode}</mode></key><time><beats>4</beats><beat-type>4</beat-type></time><clef><sign>G</sign><line>2</line></clef></attributes>{note('C4',1)}<note><rest/><duration>3</duration><voice>1</voice></note></measure>"
    m2="<measure number='2'>"+''.join(chord(c,2) for c in chs[:2])+"</measure>"
    m3="<measure number='3'>"+''.join(chord(c,2) for c in chs[2:4])+"</measure>"
    return f"<?xml version='1.0' encoding='UTF-8'?><score-partwise version='3.1'><part-list><score-part id='P1'><part-name>P</part-name></score-part></part-list><part id='P1'>{m1}{m2}{m3}</part></score-partwise>"
C=['C4','E4','G4'];F=['F4','A4','C5'];G=['G4','B4','D5'];A=['A4','C5','E5'];D=['D4','F4','A4']
exe='C:/s/MS/ninja_build_rel/batch_analyze.exe'
def key(r): return json.dumps(r)
for n,(fi,mo,chs) in enumerate([(-3,'minor',[C,G,C,C]),(0,'minor',[C,A,C,F]),(1,'major',[C,G,C,C]),(-1,'major',[C,G,C,C]),(3,'major',[A,D,A,A])]):
    p=f'{W}cr{n}'; open(p+'.musicxml','w').write(score(fi,mo,chs)); res={}
    for reuse in (True,False):
        rq={'mode':'product','reuseAnalyses':reuse,'capScoreS':600,'settings':[{'stopTest':'B','stepSoundingSetChanges':1,'emptyStep':'E1','limitBars':8}],'selections':[{'startTick':1920,'endTick':2880},{'startTick':1920,'endTick':3840}]}
        json.dump(rq,open(p+'.req','w'))
        r=subprocess.run([exe,p+'.musicxml',p+f'_{reuse}.jsonl','--span-study',p+'.req'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        if r.returncode: print(n,r.returncode,r.stderr[-300:]);continue
        res[reuse]=[x for x in map(json.loads,open(p+f'_{reuse}.jsonl',encoding='utf-8')) if x['type']=='selection']
    if len(res)<2: continue
    for a,b in zip(res[True],res[False]):
        for s,u in zip(a['steps'],b['steps']):
            print(n,fi,mo,'sel',a['index'],'step',s['k'],s.get('fromTick'),s['spanStartTick'],s['spanEndTick'],s['reachesStart'],s['reachesEnd'],'SAME' if s['reading']==u['reading'] else 'DIFF\n  reuse '+key(s['reading'])[:400]+'\n  fresh '+key(u['reading'])[:400])
        print('   answer', 'same' if a.get('answer')==b.get('answer') else 'DIFF',a.get('answerStep'),b.get('answerStep'),a.get('ending'),b.get('ending'))
