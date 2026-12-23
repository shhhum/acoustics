import numpy as np
# Tang, Jeong, Yan JASA 144 EL100 (2018) Table 1: mass kg/m2, v[mm/s] at 50,100,150,200 Pa, Rs ISO 9053 [Pa.s/m]
T="""F-1 0.292 486.4 753.2 951.7 1113.3 28.6
F-2 0.319 504.0 799.2 1010.9 1222.9 32.4
F-3 0.253 568.8 887.8 1124.6 1349.1 34.8
F-4 0.366 391.5 598.4 771.8 915.9 37.7
F-5 0.324 410.7 670.4 864.5 1015.5 38.8
F-6 0.371 422.7 679.6 871.5 1019.3 39.0
F-7 0.373 385.3 611.2 806.2 968.7 45.0
F-8 0.367 384.2 602.8 791.7 947.8 48.1
F-9 0.288 387.3 628.8 825.6 982.8 49.0
F-10 0.301 342.5 547.1 732.4 888.4 49.4
F-11 0.326 338.4 522.3 689.2 827.9 49.5
F-12 0.306 349.7 534.7 699.3 836.8 52.0
F-13 0.232 420.5 704.0 918.9 1093.6 52.6
F-14 0.229 461.5 748.6 969.1 1151.7 55.0
F-15 0.368 416.7 655.3 845.3 995.4 64.5
F-16 0.345 287.2 456.7 585.0 706.9 67.2
F-17 0.228 248.6 421.1 565.9 707.6 68.6
F-18 0.276 326.9 519.9 695.2 842.9 72.6
F-19 0.247 481.7 805.4 1034.9 1262.2 79.0
F-20 0.248 342.0 555.3 744.3 903.3 114.0
F-21 0.356 303.9 482.1 623.1 752.6 116.0
F-22 0.315 255.5 411.9 544.7 664.7 129.0
F-23 0.273 261.6 436.4 578.2 718 135.0
F-24 0.245 236.5 401.5 540.9 681.2 172.0"""
P=np.array([50,100,150,200.])
rows=[]
print("fab  Rs9053  R100=100/v  a(fit)  b(fit)  n(exp)  R100/a  R100/Rs9053  a/Rs9053  nonlin_frac@100Pa")
for l in T.splitlines():
    s=l.split(); v=np.array(list(map(float,s[2:6])))/1000; Rs=float(s[6])
    R=P/v                      # apparent resistance at each pressure
    b,a=np.polyfit(v,R,1)      # dp/v = a + b v  (Forchheimer / two-term)
    n=np.polyfit(np.log(P),np.log(v),1)[0]
    rows.append((Rs,R[1],a,b,n))
    print(f"{s[0]:5s}{Rs:7.1f}{R[1]:10.1f}{a:9.1f}{b:8.1f}{n:7.3f}{R[1]/a:8.2f}{R[1]/Rs:9.2f}{a/Rs:9.2f}{b*v[1]/R[1]:8.2f}")
A=np.array(rows)
print("median n",np.median(A[:,4]),"range",A[:,4].min(),A[:,4].max())
print("median b",np.median(A[:,3]),"range",A[:,3].min(),A[:,3].max())
print("median R100/a",np.median(A[:,1]/A[:,2]), (A[:,1]/A[:,2]).min(), (A[:,1]/A[:,2]).max())
print("R100/Rs9053 median, min, max",np.median(A[:,1]/A[:,0]),(A[:,1]/A[:,0]).min(),(A[:,1]/A[:,0]).max())
print("a/Rs9053 median,min,max",np.median(A[:,2]/A[:,0]),(A[:,2]/A[:,0]).min(),(A[:,2]/A[:,0]).max())
m=A[:,0]>80
print("Rs>80: R100/Rs",A[m,1]/A[m,0]," a/Rs",A[m,2]/A[m,0])
# extrapolation to dense fabric: dp = a v + b v^2 ; what does a 100 Pa test read for true a=600,900,1200 with b in observed range and scaled?
for a in (600,900,1200):
    for b in (100,200,400,1000,3000):
        v=(-a+np.sqrt(a*a+4*b*100))/(2*b)
        v200=(-a+np.sqrt(a*a+4*b*200))/(2*b)
        v125=(-a+np.sqrt(a*a+4*b*125))/(2*b)
        print(f"a={a} b={b}: v100={v*1000:6.1f} mm/s  R100={100/v:7.1f} ratio={100/v/a:5.3f} | v200={v200*1000:6.1f} ratio200={200/v200/a:5.3f} | v125={v125*1000:6.1f} cfm={v125*1000/5.08:5.1f}")
