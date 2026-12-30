from check_data import *
import sys
f='tmp/F2.json'
b='tmp/F2.bin'
sys.argv=['checker/check_pair.py',f,b,'--procs','1']
old=C.proth
C.proth=lambda bound,q:(15,(7,1,14))
print('alter candidate to composite with minus-one witness, exit',C.main())
C.proth=old
orig=C.euler
C.euler=lambda n,v,p:orig(n,v,p)+1
print('change Euler count by one, exit',C.main())
C.euler=orig
C.beta=lambda n,v,p:1
print('alter beta only, exit',C.main())
