from pathlib import Path
import time,sys,json
folder=Path(__file__).resolve().parent/'mind'
if len(sys.argv)>1:
 k=sys.argv[1]
 assert k.isdigit()
 reply=json.load(sys.stdin)
 assert (folder/(k+'.txt')).exists()
 temp=folder/(k+'.out')
 temp.write_text(json.dumps(reply,ensure_ascii=False))
 temp.rename(folder/(k+'.reply'))
 print('delivered',k,flush=True)
for _ in range(3600):
 if (folder/'done').exists():
  print('ALL DONE')
  break
 found=False
 for p in sorted(folder.glob('*.txt')):
  if p.with_suffix('.expired').exists() or p.with_suffix('.reply').exists() or time.time_ns()-int(p.stem)>43500000000:continue
  print('REQ',p.stem, '\n',p.read_text(), '\nREQ',p.stem)
  found=True
  break
 if found: break
 time.sleep(.25)
else: print('idle, continue')
