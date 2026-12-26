import contextlib, io, json, os, signal, sys, time
from pathlib import Path
T0=time.time(); base=Path.home()/'nightly-apl'; ENV=base/'nightly-2026-12-10/env'
os.environ.update(APL_HOME=str(ENV),APL_LIBRARIES=str(ENV/'libraries'))
# APL_NO_CACHE is not forced on: the library index is part of the product now,
# and forcing it off made startup read 7,017 configs twice. Pass
# APL_NO_CACHE=1 from the caller when the slow path itself is what is tested.
sys.path.insert(0,str(base/'APL'))
from core.runner.execution import Compilation, execute
rows_file,start,count=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
rows_path=base/'reports'/rows_file
paths=sorted((base/'APL-Examples/examples').glob('*.apl'),key=lambda p:int(p.name.split('-')[0]))
mine=paths[start:start+count]
class Timeout(Exception): pass
ALARM=float(os.environ.get('ALARM_SECONDS','10'))
def alarm(*a): raise Timeout(f'timeout {ALARM:g} second')
signal.signal(signal.SIGALRM,alarm); sys.stdin=open('/dev/null')
done=ok=0
for p in mine:
    source=p.read_text(encoding='utf-8'); buf=io.StringIO(); rec={'file':p.name,'ok':False}
    t0=time.time(); signal.setitimer(signal.ITIMER_REAL,ALARM)
    try:
        with contextlib.redirect_stdout(buf),contextlib.redirect_stderr(buf):
            execute(Compilation(source,str(p)),{'__name__':'__main__'})
        rec['ok']=True; ok+=1
    except BaseException as e: rec['error']=type(e).__name__+': '+str(e)[:300]
    finally: signal.setitimer(signal.ITIMER_REAL,0)
    rec['seconds']=round(time.time()-t0,3); rec['output']=buf.getvalue()[-800:]
    with rows_path.open('a',encoding='utf-8') as f: f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    done+=1
print(json.dumps({'rows_file':rows_file,'start':start,'done':done,'ok':ok,'failed':done-ok,'wall_s':round(time.time()-T0,1)}),flush=True)
