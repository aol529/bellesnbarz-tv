"""Tiny QR code maker for serve.py: byte mode, error correction M, versions 1-10 (links up to 213 bytes).
Standard library only, so serve.py needs no installs. Follows the QR spec (ISO/IEC 18004)."""

ECC_PER_BLOCK=[None,10,16,26,18,24,16,18,22,22,26]   # level M
BLOCKS=[None,1,1,1,2,2,4,4,4,5,5]

def _mul(x,y):
 z=0
 for i in reversed(range(8)):
  z=(z<<1)^((z>>7)*0x11D)
  z^=((y>>i)&1)*x
 return z

def _divisor(degree):
 result=[0]*(degree-1)+[1];root=1
 for _ in range(degree):
  for j in range(degree):
   result[j]=_mul(result[j],root)
   if j+1<degree:result[j]^=result[j+1]
  root=_mul(root,2)
 return result

def _remainder(data,divisor):
 result=[0]*len(divisor)
 for b in data:
  factor=b^result.pop(0);result.append(0)
  for i,c in enumerate(divisor):result[i]^=_mul(c,factor)
 return result

def _raw_modules(ver):
 n=(16*ver+128)*ver+64
 if ver>=2:
  a=ver//7+2;n-=(25*a-10)*a-55
  if ver>=7:n-=36
 return n

def _capacity(ver):return _raw_modules(ver)//8-ECC_PER_BLOCK[ver]*BLOCKS[ver]

def _align(ver,size):
 if ver==1:return []
 a=ver//7+2;step=(ver*8+a*3+5)//(a*4-4)*2
 return [6]+sorted(size-7-i*step for i in range(a-1))

def make(text):
 """Returns the QR code as a list of rows of booleans (True = dark), without the quiet zone."""
 data=text.encode('utf-8')
 for ver in range(1,11):
  if 4+(8 if ver<10 else 16)+8*len(data)<=_capacity(ver)*8:break
 else:raise ValueError('link too long for a QR code here')
 bits=[];put=lambda v,n:bits.extend((v>>i)&1 for i in reversed(range(n)))
 put(4,4);put(len(data),8 if ver<10 else 16)
 for b in data:put(b,8)
 cap=_capacity(ver)*8
 put(0,min(4,cap-len(bits)))
 put(0,(-len(bits))%8)
 words=[int(''.join(map(str,bits[i:i+8])),2) for i in range(0,len(bits),8)]
 pad=0xEC
 while len(words)<cap//8:words.append(pad);pad^=0xEC^0x11
 # error correction, interleaved
 nb,ecl=BLOCKS[ver],ECC_PER_BLOCK[ver];raw=_raw_modules(ver)//8
 short=nb-raw%nb;shortlen=raw//nb;div=_divisor(ecl);blocks=[];k=0
 for i in range(nb):
  d=words[k:k+shortlen-ecl+(0 if i<short else 1)];k+=len(d)
  e=_remainder(d,div)
  if i<short:d.append(0)
  blocks.append(d+e)
 code=[blk[i] for i in range(len(blocks[0])) for j,blk in enumerate(blocks) if i!=shortlen-ecl or j>=short]
 size=ver*4+17
 grid=[[False]*size for _ in range(size)];fixed=[[False]*size for _ in range(size)]
 def setf(x,y,dark):grid[y][x]=dark;fixed[y][x]=True
 for i in range(size):setf(6,i,i%2==0);setf(i,6,i%2==0)
 for cx,cy in ((3,3),(size-4,3),(3,size-4)):
  for dy in range(-4,5):
   for dx in range(-4,5):
    x,y=cx+dx,cy+dy
    if 0<=x<size and 0<=y<size:setf(x,y,max(abs(dx),abs(dy)) not in (2,4))
 al=_align(ver,size)
 for i,ax in enumerate(al):
  for j,ay in enumerate(al):
   if (i==0 and j==0) or (i==0 and j==len(al)-1) or (i==len(al)-1 and j==0):continue
   for dy in range(-2,3):
    for dx in range(-2,3):setf(ax+dx,ay+dy,max(abs(dx),abs(dy))!=1)
 def format_bits(mask):
  d=(0<<3)|mask;r=d   # level M = 0b00
  for _ in range(10):r=(r<<1)^((r>>9)*0x537)
  return ((d<<10)|r)^0x5412
 def draw_format(mask):
  b=format_bits(mask);bit=lambda i:(b>>i)&1==1
  for i in range(6):setf(8,i,bit(i))
  setf(8,7,bit(6));setf(8,8,bit(7));setf(7,8,bit(8))
  for i in range(9,15):setf(14-i,8,bit(i))
  for i in range(8):setf(size-1-i,8,bit(i))
  for i in range(8,15):setf(8,size-15+i,bit(i))
  setf(8,size-8,True)
 draw_format(0)   # reserves the format areas
 if ver>=7:
  r=ver
  for _ in range(12):r=(r<<1)^((r>>11)*0x1F25)
  v=(ver<<12)|r
  for i in range(18):
   dark=(v>>i)&1==1;a,b2=size-11+i%3,i//3
   setf(a,b2,dark);setf(b2,a,dark)
 i=0;right=size-1
 while right>=1:
  if right==6:right=5
  for vert in range(size):
   for j in range(2):
    x=right-j;upward=((right+1)&2)==0
    y=size-1-vert if upward else vert
    if not fixed[y][x] and i<len(code)*8:
     grid[y][x]=(code[i>>3]>>(7-(i&7)))&1==1;i+=1
  right-=2
 masks=[lambda x,y:(x+y)%2==0,lambda x,y:y%2==0,lambda x,y:x%3==0,lambda x,y:(x+y)%3==0,
  lambda x,y:(x//3+y//2)%2==0,lambda x,y:x*y%2+x*y%3==0,lambda x,y:(x*y%2+x*y%3)%2==0,lambda x,y:((x+y)%2+x*y%3)%2==0]
 base=[row[:] for row in grid];best=None
 for m,f in enumerate(masks):
  for y in range(size):
   for x in range(size):grid[y][x]=base[y][x]^(not fixed[y][x] and f(x,y))
  draw_format(m)
  score=_penalty(grid)
  if best is None or score<best[0]:best=(score,[row[:] for row in grid])
 return best[1]

def _penalty(g):
 n=len(g);p=0
 for lines in (g,[list(c) for c in zip(*g)]):
  for row in lines:
   run=1
   for a,b in zip(row,row[1:]):
    if a==b:
     run+=1
     if run==5:p+=3
     elif run>5:p+=1
    else:run=1
   s=''.join('1' if v else '0' for v in row)
   p+=40*(s.count('10111010000')+s.count('00001011101'))
 p+=3*sum(g[y][x]==g[y][x+1]==g[y+1][x]==g[y+1][x+1] for y in range(n-1) for x in range(n-1))
 dark=sum(map(sum,g));p+=10*(abs(dark*20-n*n*10)//(n*n))
 return p

def terminal(text):
 """The QR code as text, two rows per line, white on black so it scans on light and dark terminals."""
 g=make(text);n=len(g);q=2
 light=lambda x,y:not(0<=x<n and 0<=y<n and g[y][x])
 lines=[]
 for y in range(-q,n+q,2):
  row=''
  for x in range(-q,n+q):
   top,bottom=light(x,y),light(x,y+1)
   row+='█' if top and bottom else '▀' if top else '▄' if bottom else ' '
  lines.append('\x1b[97;40m'+row+'\x1b[0m')
 return '\n'.join(lines)
