from speed import *
def check(m,k):
 Y=np.load(f'r{m}_{k}.npz')['Y'];assert Y.shape==(3*k+1,318*k+1)
 def pt(s):
  a,b=joint(s,m,k)
  h,i=np.nonzero(a)
  j=Y[h,i].astype(np.int64);assert j.max()<len(b)-1
  u=(1+(2*(651*m+8*i)+168*j)//152).clip(0,len(b)-1)
  risk=1-F(int(a[h,i].astype(object)@(b[u]-b[j]).astype(object)),Q**2)
  print(m,k,s,float(risk),flush=True)
  assert 20*risk<1
  return risk
 f=open(f'new{m}_{k}','w')
 def go(a,b,x,y):
  u=F(1800)/a**2;v=F(1800)/b**2;h=F(m,8)*((u-v)/v)**2;z=max(x,y)/(1-h) if h<1 else F(1)
  if 20*z<=1:print(a,b,x,y,z,file=f,flush=True);return z
  t=(a+b)/2;v=pt(t)
  return max(go(a,t,x,v),go(t,b,v,y))
 print('done',m,k,go(F(18),F(22),pt(F(18)),pt(F(22))),flush=True)
if __name__=='__main__':check(*map(int,sys.argv[1:]))
