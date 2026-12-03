from math import comb

def partitions(n,limit):
    if n==0:
        yield ()
    for j in range(1,min(n,limit)+1):
        for rest in partitions(n-j,j):
            yield (3+j,)+rest

def profiles(t,ones,twos):
    ordinary=38-t
    excess=21*t+12-243+2*ones+twos
    for high in partitions(excess,min(t,10)-3):
        threes=81-ones-twos-len(high)
        if threes<0:
            continue
        b=(1,)*ones+(2,)*twos+(3,)*threes+high
        K=sum(comb(i,2) for i in b)-5*comb(t,2)-(4*t-22)
        T=sum(comb(i,2)*(10-i) for i in b)-ordinary*comb(t,2)
        if 0<=K<=2*ordinary and T>=max(0,6*ordinary-6*K):
            yield K,T,high

if __name__=='__main__':
    for t in range(8,13):
        # At most three projective special blocks. A second-type
        # special block needs two exceptional points of degree >=23.
        budget = 22*(12-t)
        limit = 81 if t==8 else 3+(7*(budget//4)//4 if t<=10 else 0)
        survivors=0
        for a in range(3 if t<=9 else 1):
            for b in range(min(81-a,limit)+1):
                survivors+=sum(1 for _ in profiles(t,a,b))
        print(f't={t}  b2_limit={limit}  surviving_profiles={survivors}')
        if survivors:
            raise SystemExit('Exclusion failed')
