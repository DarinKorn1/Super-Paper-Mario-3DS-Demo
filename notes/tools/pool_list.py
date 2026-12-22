import sys
d=open(sys.argv[1],'rb').read(); i=0
while i<len(d):
    j=d.find(b'\0',i)
    if j<0: j=len(d)
    if j>i:
        s=d[i:j]
        try: t=s.decode('ascii')
        except: t='<sjis %d bytes>'%len(s)
        print(hex(i),t[:70])
    i=j+1
