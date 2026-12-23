from cert import *
grid={'U':[-100,-99.9921875,-99.96875,-99.875,-97,-75,-50,-49.875,-49.625,-49.25,-48.5,-48,-46,-43,-40,-30,-20,-10,0,20,50,100],'N':[-50,-49.984375,-49.875,-49.5,-49,-20,-10,0,10,18,19,19.75,19.875,19.96875,20,49,49.5,49.875,50]}
if __name__=='__main__':
 for g,ps in grid.items():
  for a,b in zip(ps,ps[1:]):
   try: print(g,a,b,cell(g,a,b),'wit',*[guess(g,j,[l+r for l,_,r,_ in get(g,j)]) for j in [a,b]])
   except ValueError as e:print(e)
