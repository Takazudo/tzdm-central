import sys,re
b=sys.argv[1]; s=open(b).read(); o=open(sys.argv[2]).read()
a=o[o.index('LABELS = ['):o.index('\n]\n')+3]; t=re.sub(r"  # [\d.]+",'',o[o.index('TEST_POINTS'):]).rstrip()+'\n'
i,j=s.index('LABELS = ['),s.index('\n]\n')+3; s=s[:i]+a+s[j:]
i=s.index('TEST_POINTS = {'); j=s.index('\n}\n',i)+3; s=s[:i]+t+s[j:]
open(b,'w').write(s)
