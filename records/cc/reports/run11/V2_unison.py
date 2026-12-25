import json,subprocess,time,sys
W='C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/V2/'
exes={'HEAD':'C:/s/MS/ninja_build_rel/batch_analyze.exe','U1':sys.argv[1]}
S='C:/s/MS/tools/dcml/'
sc={'op43n05':(S+'grieg_lyric_pieces/MS3/op43n05.mscx',list(range(26,37))),
    'op65n06':(S+'grieg_lyric_pieces/MS3/op65n06.mscx',list(range(64,72))),
    'BWV809':(S+'bach_en_fr_suites/MS3/BWV809_01_Prelude.mscx',[50,52,53,54,55,56,62,63,64,65])}
def run(exe,score,p,req):
    json.dump(req,open(p+'.req','w'));t=time.time()
    r=subprocess.run([exe,score,p,'--span-study',p+'.req'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    print('  run',p.split('/')[-1],r.returncode,round(time.time()-t,1),'s',r.stderr[-200:] if r.returncode else '',flush=True)
    try: return [x for x in map(json.loads,open(p,encoding='utf-8')) if x['type']=='selection']
    except OSError: return []
for n,(score,bars) in sc.items():
    for e,exe in exes.items():
        P=run(exe,score,f'{W}un_{n}_{e}_p.jsonl',{'mode':'product','capScoreS':300,'settings':[{'stopTest':'A','stepBars':1,'emptyStep':'E1','limitBars':8}],'selections':[{'lo':b,'hi':b} for b in bars]})
        G=run(exe,score,f'{W}un_{n}_{e}_g.jsonl',{'mode':'growth','capScoreS':300,'selections':[{'lo':b,'hi':b,'steps':[1]} for b in bars]})
        tot=dif=0
        for p in P:
            g=next((x for x in G if x['lo']==p['lo']),None)
            if not g or 'steps' not in p: continue
            for s,t in zip(p['steps'],g['steps']):
                tot+=1
                if s['reading']!=t['reading']:
                    dif+=1
                    f=lambda r:[(x['start'],x['end'],x['key'],x['romanNumeral']) for x in r]
                    print('   DIFF',e,n,'bar',p['lo'],'step',s['k'],s['spanStartTick'],s['spanEndTick'],'\n     product',f(s['reading']),'\n     whole  ',f(t['reading']))
        print(n,e,'steps compared',tot,'differ',dif,flush=True)
