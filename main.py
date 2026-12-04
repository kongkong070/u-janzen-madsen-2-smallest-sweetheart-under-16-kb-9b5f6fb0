import json,os,re,sys
W=re.compile(r'[^\W_]+')
w=W.findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def N(s):return[x for x in w(s)if x[0].isupper()and x!='I']


def run(d):
    n=d['name'];s=d['message'];h=d['history']
    U=[x[6:]for x in h if x[:6]=='user: '];C=[x[11:]for x in h if x[:11]=='companion: ']
    q={x.lower()for x in w(s)if len(x)>2};r=[]
    for u in U:
        if q&{x.lower()for x in w(u)if len(x)>2}:
            for x in N(u):
                if x not in r:r.append(x)
    t=n+', '+M.get(d['mood'],'yay')+'!'
    if r:t+=' '+' '.join(r)
    if C and[x.lower()for x in w(t)]==[x.lower()for x in w(C[-1])]:t+=' again.'
    return{'reply':t,'remember':N(s)}


def main():
    try:fs=sorted(f for f in os.listdir('/input')if f.endswith('.in'))
    except:fs=[]
    if fs:
        os.makedirs('/output',exist_ok=True)
        for f in fs:
            d=json.load(open('/input/'+f,encoding='utf-8'))
            open('/output/'+f[:-3]+'.out','w').write(json.dumps(run(d))+'\n')
    else:print(json.dumps(run(json.load(sys.stdin))))
main()
