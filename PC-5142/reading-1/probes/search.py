import json,urllib.parse,subprocess,datetime
for q in ('repo:OpenRSI-Foundation/physics-commons "PC-5142"','repo:OpenRSI-Foundation/physics-commons "G10" "Zauner"','"mutually unbiased" "dimension ten" created:>2026-12-20'):
 u='https://api.github.com/search/issues?'+urllib.parse.urlencode(dict(q=q,per_page=60))
 print(datetime.datetime.now(datetime.timezone.utc),u,flush=True)
 v=subprocess.run(['curl','-q','-sSL','--max-time','15',u],capture_output=True)
 try:r=json.loads(v.stdout)
 except Exception:print('no JSON',v.returncode,v.stdout[:90]);continue
 print(r.get('total_count'),r.get('incomplete_results'))
 for x in r.get('items',[]):print(x['html_url'],x['title'][:150])
