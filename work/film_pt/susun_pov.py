import json,subprocess,shutil
shutil.rmtree('pp',ignore_errors=True); print(subprocess.run(['python3','/home/claude/eng/cycles/paket.py','dp','pp'],capture_output=True,text=True)); shutil.copy('p/pov_jalur.json','pp/00_pov_jalur.json')
J=json.load(open('pp/00_pov_jalur.json')); j=json.load(open('pp/00_pov.json')); j['cam']={'m':J[0]['m'],'fov':56}; json.dump(j,open('pp/00_pov.json','w'),separators=(',',':'))
