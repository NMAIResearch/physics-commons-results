from fractions import Fraction as F
m=9;n=10;h=F(2,2**160);K=2**21; Y=2**30
print('T=2^160, Y scale 2^60, outer 2^-74 inner 2^-78, unit cutoff 2^-78 reject 2^-75; K<=2^21 Y<=2^30')
print('J rounding <=',float(Y*n*h*(2*m*K+1)),'< 2^-90?',Y*n*h*(2*m*K+1)<F(1,2**90))
print('g rounding <=',float(Y*n*h),'<2^-120?',Y*n*h<F(1,2**120))
r=F(1,2**74); s=K*r
print('L/(K^3 r) <=',float(n*(1/(1-s)+(3+s)/(1-s)**2)),'<100')
print('dev <1/16, residual <2^-82, 400*Y*K^3*r < 1; q < 1/2')
print('pair 40 bits, vector complex error <2^-39; dot err <=',float(10*(2*F(1,2**39)+F(1,2**78))))
print('squared err <2^-30?',21*10*(2*F(1,2**39)+F(1,2**78))<F(1,2**30),'threshold 2^-20')
print('F5 input shifts',1e-8,1e-5)
