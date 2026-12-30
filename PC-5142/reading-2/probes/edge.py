from probes import *
import subprocess,os
def trial(label,js,raw):
 f=Path("tmp/"+label+".json");b=f.with_suffix(".bin");b.write_bytes(raw);f.write_text(json.dumps(js))
 r=subprocess.run([sys.executable,"-B","-I","checker/check_pair.py",str(f),str(b),"--procs","1"],capture_output=True,text=True)
 print(label,r.returncode,r.stdout.strip().splitlines()[-2:],r.stderr.strip().splitlines()[-1:])
raw=struct.pack('<4d',0,1,0,-1)
trial('F2',four(2),raw)
trial('nan',four(2),struct.pack('<2d',math.nan,1)+raw[16:])
trial('overflow',four(2),struct.pack('<2d',sys.float_info.max,1)+raw[16:])
trial('empty',four(2),b'')
trial('partial',four(2),raw[:-1])
trial('zero',four(2),struct.pack('<4d',0,0,0,-1))
trial('tiny',four(2),struct.pack('<4d',2**-160,0,0,-1))
trial('near',four(2),struct.pack('<4d',0,1,0,math.nextafter(1,0)))
trial('Gaussian',dict(kind='gaussian',n=2,name='scaled F2',E=[[[3,4,5],[5,12,13]],[[3,4,5],[-5,-12,13]]]),raw)
x=four(2);x['q']=8;x.pop('family');x['name']='scaled F2';x['E']=[[1,3],[1,7]];trial('cyclo',x,raw)
