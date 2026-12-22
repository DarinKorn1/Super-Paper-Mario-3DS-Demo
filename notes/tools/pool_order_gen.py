import sys
d=open(sys.argv[1],'rb').read(); end=int(sys.argv[2],0); name=sys.argv[3]
i=0; k=0; out=[]
while i<end:
    j=d.find(b'\0',i)
    s=d[i:j]
    parts=[]; cur=''
    for c in s:
        if 32<=c<127 and c not in (34,92): cur+=chr(c)
        else:
            if cur: parts.append('"%s"'%cur); cur=''
            parts.append('"\\x%02x"'%c)
    if cur: parts.append('"%s"'%cur)
    out.append('    if (i == %d)\n        s = %s;'%(k,' '.join(parts)))
    k+=1; i=j+1
print('// TEMPORARY: strings of stubbed code, referenced here in the original order so this file\'s string pool has the original layout.\n// Remove entries as the real functions are decompiled. It does not exist in the game.')
print('const char * %s(s32 i);\nconst char * %s(s32 i)\n{\n    const char * s = NULL;\n'%(name,name))
print('\n'.join(out)); print('\n    return s;\n}\n')
