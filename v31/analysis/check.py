exec(open('run.py').read())
p=np.diff(np.r_[0,1-np.exp(-d*d/800)]);p/=p.sum()
t=brentq(lambda t:t-2/(17+16*(c:=1-(1-t)**127)*sum((2*c)**i for i in range(6))),0,1)
s=128*t*(1-t)**127
def duration(x):
 tail=np.cumsum(x[:,::-1],axis=1)
 # tail sum identity for expected max - single data term cancelled
 return 9*(1-t)**128+50*(1-(1-t)**128)+data[0]*(1-(1-t)**128)+(1-(1-t)**tail[:,:-1])@np.diff(data)[::-1]+s*(x@ack)/128
r=np.random.default_rng(260024);n=0
for _ in range(80):
 x=r.multinomial(96,p,100000);y=r.multinomial(32,p,100000)
 n+=np.count_nonzero(abs(duration(x+y)/duration(x+32*p)-1)>.05)
print(n,n/80000)
