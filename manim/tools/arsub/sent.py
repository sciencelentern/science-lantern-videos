import re,sys,json
def parse(p):
    b=open(p,encoding='utf-8').read().strip().split('\n\n'); out=[]
    for x in b:
        l=x.split('\n'); 
        if len(l)<3: continue
        a,c=l[1].split(' --> ')
        ts=lambda s:int(s[:2])*3600+int(s[3:5])*60+float(s[6:].replace(',','.'))
        out.append((ts(a),ts(c),' '.join(l[2:])))
    return out
def sentences(p):
    cur=[];res=[]
    for a,b,t in parse(p):
        cur.append((a,b,t))
        if re.search(r'[.!?…]["”)]?$',t.strip()) or (cur and b-cur[0][0]>5.5):
            res.append([round(cur[0][0],2),round(b,2),' '.join(c[2] for c in cur)]);cur=[]
    if cur: res.append([round(cur[0][0],2),round(cur[-1][1],2),' '.join(c[2] for c in cur)])
    return res
if __name__=="__main__":
  for p in sys.argv[1:]:
    print("##",p.split('/')[-1])
    for i,s in enumerate(sentences(p)): print(i,s[0],s[1],s[2])
