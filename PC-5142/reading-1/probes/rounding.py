from small import *
c=C.Case(fourier(2));C.init(c)
T=C.ONE; a=[(1,0),(T,0)]
B,g,J=C.local(a)
print('order 2, centre (2^-160,1), B computed scaled',B,'true B[0][0]=1/(2^160+1), relative error',1,'cap',2**20,'claimed bound 2^-130')
print('F2 at z=i, dPhi/dz=1/z-1/(z+1)-1/(z-1)',1/1j-1/(1j+1)-1/(1j-1),'exp Phi=i/(i²-1)',1j/(1j**2-1))
