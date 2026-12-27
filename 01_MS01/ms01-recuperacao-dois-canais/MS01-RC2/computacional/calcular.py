"""Verificação numérica de propostas fixas. A única entrada de dados é um objeto JSON em stdin."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product,permutations
from functools import cache
from math import prod, factorial, floor, ceil, comb
from collections import Counter
import json,sys
if not __debug__ or sys.flags.optimize: raise RuntimeError("asserções obrigatórias")
Z=[F(i,20) for i in range(1,10)]
H,eps=F('1e-5'),F('1e-15')
half=F(1,2)
def vec(xs): return tuple(map(F,xs))
def verify(ok,why):
    if not ok: raise ValueError(why)
def neg(fn,why):
    try: fn()
    except ValueError as ex:
        if str(ex)==why:
            details.setdefault('negativos',[]).append(why)
            return
        raise
    raise AssertionError("mutação aceita: "+why)
def triage(k,d):
    r={'F':F('1e-12'),'Q':H/2,'U':H+eps}[k]
    bg=F(0) if k=='F' else F('.1')
    assert vec(d['segundos'])==tuple(10*z for z in Z) and F(d['raio'])==r
    assert F(d['passo'])==(H if k=='Q' else 0) and F(d['fundo'])==bg
    assert list(map(vec,d['brancos']))==[(0,bg),(F('2.3'),bg)]
    y=vec(d['y'])
    assert len(y)==9 and all(0<t<F('1.2') for t in y)
    return y
def point(row):
    p=vec(row)
    assert len(p)==4 and all(1<=a<=2 and half<=e<=1 for a,e in zip(p[::2],p[1::2]))
    return p
def costs(p,q):
    return tuple(max(sum((p[i+j]-u[i+j])**2 for j in [0,1]) for i in [0,2]) for u in [q,q[2:]+q[:2]])
def d2(p,q):return min(costs(p,q))
def ac(data):
    A,B,C=[point((1,e,1,f)) for e,f in [('.75','.75'),('.699','.801'),('.6392','.8592')]]
    u=sum(A[1::2])-sum(C[1::2])
    v=prod(A[1::2])-prod(C[1::2])
    x=u/(2*v)
    peak=u*x-v*x*x
    # u log(u) decresce em (0,.144]. exp(2)>1/.144.
    m=F('.144')
    assert sum(F(2**j,factorial(j)) for j in range(6))*m>1
    factor=1-F('.4')*m*2
    assert m**3>(F('.46')*F('.6')/factor)**5
    assert F('.01')**3>(F('.04')*F('.6')/factor)**5
    assert F('.10')**3<(F('.46')*F('.6'))**5 and F('.01')<x<F('.10')
    assert v>0 and -peak<u*m-v*m*m<peak and peak<F('.0001')
    def common(radius): verify(peak<=2*radius,'banda abaixo do contato')
    common(F('.0001'))
    common(peak/2)
    neg(lambda:common(peak/2-eps),'banda abaixo do contato')
    midpoint=tuple((a+b)/2 for a,b in zip(A,B))
    assert d2(A,B)==F('.051')**2 and d2(A,midpoint)==d2(B,midpoint)==F('.0255')**2
    assert (prod(A[1::2])-prod(B[1::2]))*m*m<F('.0001')
    assert d2(A,C)==F('.1108')**2>F('.1')**2
    details.update(vertice=str(x),permutacoes=list(map(str,costs(A,C))))
    return dict(M=str(peak),metade=str(peak/2),piso=str(F('.1108')/2),AB=str(F('.051')))
def v5(data):
    a=data['sinais']
    def partition(rows,left):
        edge=F(left)
        for l,r in sorted(rows):
            verify(l==edge<r,'partição inválida')
            edge=r
        verify(edge==F('.92'),'partição inválida')
    def positive(l,h,c):
        verify(F(h)>=F(l)>F(c),'margem insuficiente')
    neg(lambda:positive('0','1',0),'margem insuficiente')
    neg(lambda:partition([(F('.06'),F('.92'))],'.05'),'partição inválida')
    blocks=[]
    total=modified=0
    for (l,r,n,d,L,c),rows in a['q']:
        assert 40<=l<r<=920 and not l<800<r and 13<=c<=d and 48<=d<=68 and L in (4,96) and n>1
        blocks.append((F(l,1000),F(r,1000)))
        edge=F(r,1000)
        for start,end,lo,hi in rows:
            assert F(end)==edge and F(start)==max(F(l,1000),edge*(n-1)/n)<edge
            positive(lo,hi,'.0015')
            edge=F(start)
            total+=1
            modified+=l>=800
        assert edge==F(l,1000)
    partition(blocks,'.04')
    keys=[]
    for *key,l,h in a['g']:
        positive(l,h,'.0306')
        keys.append(tuple(key))
    assert sorted(keys)==sorted((j,x,2,y,z) for j in range(1,5) for x,y,z in product([-1,1],repeat=3) if y<=z and min(x,y)<0)
    bands=[[] for i in range(5)]
    for i,l,h,d,c,s,t,*w in a['w']:
        l,h=F(l),F(h)
        assert 0<=i<5 and 0<(h-l)/(h+l)<=F(1,32) and 8<=d<=10 and 14<=c<=17
        assert t in [17,19,20,22,23,26] and len(w)==4 and min(w)>10**9
        bands[i].append((l,h))
    assert list(map(len,bands))==[140,142,142,142,143]
    for band in bands: partition(band,'.05')
    p,q,r,chi,*norm=list(map(vec,a['cinco']))
    lo,hi=vec(a['janela'])
    assert 0<p[0]<=p[1] and q[0]<=q[1]<0 and lo<r[0]<=r[1]<hi and hi-lo==F(1,2**37)
    assert F('.93791993719')<r[0] and r[1]<F('.93791993721') and F('-.05316')<chi[0]<=chi[1]<F('-.05314')
    assert len(norm)==5 and all(0<=l<=u<10**6 for l,u in norm)
    details.update(minimos=[str(min(F(t[2]) for _,b in a['q'] for t in b)),str(min(F(u[-2]) for u in a['g'])),str(F(min(min(w[-4:]) for w in a['w']),10**12))])
    return dict(blocos=len(blocks),quarta=total,modificadas=modified,mistos=len(keys),moveis=len(a['w']),margens=total+len(keys)+4*len(a['w']),cinco=True)
def pilot(data):
    tabs={k:[dict(zip(v[0],r,strict=True)) for r in v[1:]] for k,v in data['piloto'].items()}
    key=lambda r:(r['versao'],r['id'])
    series=tabs['contagens']
    assert len(series)==len(set(map(key,series)))==16
    main={r['id']:r for r in series if r['versao']=='L05.3' and r['id'] in tuple('FGBLUQE')}
    def check_panel(rows):
        verify(set(rows)==set('FGBLUQE'),'painel incompleto')
        for name,r in rows.items():
            state='correta' if name in 'FGBL' else 'inconclusao' if name in 'UQ' else 'recusa'
            flags='correta incorreta inconclusao recusa vazio falha_calculo instabilidade ausencia_cert'.split()
            verify(all(r[k]==str(int(k==state)) for k in flags),'desfecho principal')
            verify(r['cobertura']==str(int(name!='E')),'cobertura registrada')
            verify(r['iniciadas']==r['encerradas']=='1' and r['abandono_forcado']==r['nao_iniciadas']=='0','denominador')
    check_panel(main)
    neg(lambda:check_panel({**main,'G':dict(main['G'],cobertura='0')}),'cobertura registrada')
    neg(lambda:check_panel({**main,'U':dict(main['U'],correta='1')}),'desfecho principal')
    pref,=[r for r in tabs['tentativas'] if key(r)==('L05.3','U')]
    assert (pref['idx_ajuste'],pref['idx_primeira'])==('3','0')
    details.update(painel={k:[r['correta'],r['inconclusao'],r['recusa'],r['cobertura']] for k,r in main.items()},
                   campos_painel=['correta','inconclusao','recusa','cobertura'],U_indices=[3,0])
    for name in ['tentativas','custos']:assert list(map(key,tabs[name]))==list(map(key,series))
    for r in series:
        flags=list(map(int,[r[k] for k in 'correta incorreta inconclusao recusa vazio falha_calculo instabilidade ausencia_cert'.split()]))
        assert all(x in (0,1) for x in flags)
        assert int(r['literal_BC01'])==max(flags[4],flags[6]) and int(r['ampliada_BC02'])==max(flags[4:])
    assert sum(F(comb(9,i)*4**i,5**9) for i in range(6,10))==F('.914358272')
    radius={key(r):r['raio'] for r in tabs['tentativas']}
    rejects=[]
    for t in tabs['candidatos']:
        assert t['viavel128']==t['viavel256']
        if t['id'] in ('FT','G','B','L','F') and F(t['r_rapido'])<=F(radius[key(t)]) and t['viavel256']=='False':
            rejects.append([t['id'],int(t['idx'])])
    assert sorted(rejects)==sorted([[k,i] for k,ix in zip(['FT','G','B','L'],[(10,15),(8,9),(8,15),(9,15)]) for i in ix])
    details.update(rejeitadas=rejects)
    return dict(series=len(series),candidatos=len(tabs['candidatos']),rejeitadas=len(rejects))

# Motor numérico. Um processo independente por precisão.
def ar(x):return Ball(str(F(x)))
def ends(b):
    assert b.is_finite()
    return F(str(b.lower().fmpq())),F(str(b.upper().fmpq()))
def density(x):
    return ((x*(x.log()-(1-x).log())-x.log())*2/5).exp()
def build_integral():
    # Prefixo abaixo de 2^-12 por substituição u=2^-12 exp(-s).
    p=ctx.prec
    ctx.cap=p+24
    def integrand(s,analytic):
        logu=-12*Ball(2).log()-s
        u=logu.exp()
        return ((3*logu+2*u*(logu-(1-u).log(analytic=analytic)))/5).exp()
    tol=Ball(2)**(8-p)
    start=acb.integral(integrand,0,2*p,abs_tol=tol,rel_tol=tol)
    assert start.is_finite() and start.imag.contains(0)
    area=start.real+Ball(0,(2*(-6*Ball(p)/5).exp()).upper())
    tabs={}
    for i in range(12,1,-1):
        h=Ball(2)**(-i-2)
        for j in (5,7):
            mid=j*h
            # Disco de raio m/2. Usar p+16 termos do integrando.
            poly=Poly(density(Series([mid,1])).integral().coeffs()[:p+17])
            origin=area-poly(-h)+Ball(0,Ball(256)*Ball(2)**(-p-16))
            tabs[i,j]=mid,h,origin,poly
            area=origin+poly(h)
    assert ar('2.0517640002087187')<2*area<ar('2.0517640002087188')
    details['Y']=str(2*area)
    ctx.cap=40
    return tabs
@cache
def X(y):
    assert F('.04')<=y<=F('.92')
    target=ar(y)
    x=((target*3/5)**(Ball(5)/3)).mid()
    for iteration in range(12):
        i=2
        while i<12 and x<Ball(2)**(-i): i+=1
        m,h,origin,poly=tabs[i,5 if x<3*Ball(2)**(-i-1) else 7]
        assert abs(x-m)<=h
        residual=origin+poly(x-m)-target
        if residual.abs_upper()<Ball(2)**(24-ctx.prec):
            v=x+Ball(0,residual.abs_upper())
            assert 0<v<ar('.5')
            return v
        x=(x-residual/density(x)).mid()
    raise ArithmeticError('resíduo de inversão')
def signal(p,z):
    return prod(1-ar(e)*X(a*z) for a,e in zip(p[::2],p[1::2]))
def residuals(p,y,bg=F('.1')):
    return [ar(v-bg)-signal(p,z) for z,v in zip(Z,y,strict=True)]
def resolvable(p,y,bg,r):
    errors=list(map(abs,residuals(p,y,bg)))
    if all(e<=ar(r) for e in errors):return max(t.upper() for t in errors)
    assert any(e>ar(r) for e in errors)
    return None
@cache
def jet(tile,z,n):
    h=z/16
    m=(2*tile+17)*h
    x=X(m)
    span=X(m-h).union(X(m+h))
    def inverse(q):
        if n!=6:return density(Series([q,1],prec=n+3)).integral().reversion()
        u=Series([q,1],prec=10)
        return (((u-1)*u.log()-u*(1-u).log())*2/5).exp().integral().reversion()
    s=inverse(x)
    co=[x]+[s[k]*ar(h)**k for k in range(1,n)]
    err=inverse(span)[n]*ar(h)**n
    assert err.is_finite()
    return co,err
@cache
def models(tile,n):
    result=[]
    for z in Z:
        co,err=jet(tile,z,n)
        result.append(Poly([co[0]+Ball(0,err.abs_upper()),*co[1:]]))
    return result

def project(ys,radius,bias,record=None):
    n=26 if ctx.prec==128 else 28
    size=2*n-1
    W=[ar(1+F(int(bias),10)-y)+Ball(0,ar(radius)) for y in ys]
    base,alt,extras=((0,2,6,8),(1,3,5,7),(7,3,4)) if bias else ((1,5,8),(0,3,7),(7,3,0))
    cols='xuv'+('b' if bias else '')
    @cache
    def column(tile,a,b):
        polys=models(tile,n)
        value=prod((polys[i] for i in [a,b] if i is not None),start=Poly([1]))
        return [value[j] for j in range(size)]
    @cache
    def tensors(left,right):
        @cache
        def det(labels,rows):
            if 'w' in labels:
                pos=labels.index('w')
                terms=[det(labels.replace('w',''),rows[:i]+rows[i+1:])*(W[q]*(-1)**(i+pos)) for i,q in enumerate(rows)]
                return sum(terms[1:],terms[0])
            t1,t2=[],[]
            for perm in permutations(range(len(rows))):
                loc={k:rows[j] for k,j in zip(labels,perm)}
                sign=(-1)**sum(i>j for i,j in combinations(perm,2))
                t1.append(column(left,loc.get('x'),loc.get('v')))
                t2.append([v*sign for v in column(right,loc.get('u'),loc.get('v'))])
            return Matrix(t1).transpose()*Matrix(t2)
        matrices=[det(cols+'w',base+(j,)) for j in extras]
        d,e=matrices[:2]
        matrices.extend(d*e[i,1-i].mid()-e*d[i,1-i].mid() for i in range(2))
        matrices.extend([det(cols,alt),det(cols.replace('x','w'),alt),det(cols,base)])
        matrices.extend(det(cols.replace(k,'w'),base) for k in 'xuv')
        det.cache_clear()
        return [[Poly(row) for row in mat.tolist()] for mat in matrices]
    current=set(combinations_with_replacement(range(8),2))
    counts=[]
    trace=[]
    for depth in range(11 if bias else 12):
        k=2**depth
        survivors={}
        def bounds(i):return (1+F(i,8*k),1+F(i+1,8*k))
        def axis(i):return Ball(ar(F(2*(i%k)+1,k)-1),ar(F(1,k)))
        for i,j in sorted(current):
            m=tensors(i//k,j//k)
            s,t=axis(i),axis(j)
            def value(index):return Poly([row(t) for row in m[index]])(s)
            reason=1
            if all(value(x).contains(0) for x in range(5)):
                reason=2
                cap=Ball(.75,.25)
                if (value(6)-value(5)*cap).contains(0):
                    reason=3
                    den,x,y,prodneg=map(value,range(7,11))
                    if (x*y+den*prodneg).contains(0):
                        reason=4
                        if den.contains(0):
                            if all((u-den*cap).contains(0) for u in (x,y)):
                                cap_bounds=[(half,F(1))]*2
                                reason=0
                        else:
                            cap_bounds=[(max(half,l),min(1,h)) for l,h in map(ends,[x/den,y/den])]
                            if all(l<=h for l,h in cap_bounds) and (-prodneg/den).overlaps(Ball(.625,.375)):
                                reason=0
            trace.append([depth,i,j,reason])
            if not reason: survivors[i,j]=[bounds(i),cap_bounds[0],bounds(j),cap_bounds[1]]
        counts.append(len(survivors))
        if not survivors: break
        if bias and depth==9 and len(survivors)==2:break
        current={tuple(sorted((2*i+a,2*j+b))) for i,j in survivors for a,b in product(range(2),repeat=2)}
    tensors.cache_clear()
    column.cache_clear()
    if record is not None:
        verify(sorted(trace)==sorted(record),'topologia ou descarte')
    if not survivors:return [len(trace),counts],None
    hull=[(min(l for l,h in pairs),max(h for l,h in pairs)) for pairs in zip(*survivors.values())]
    return [len(trace),counts],hull
def widths(hull):
    w=max(sum((r-l)**2 for l,r in hull[i:i+2]) for i in [0,2])
    sep=sum(max(0,hull[i+2][0]-hull[i][1])**2 for i in [0,1])
    return w,sep
def topology(trace):
    batch=set(combinations_with_replacement(range(8),2))
    verify(len(trace)==223 and all(0<=row[0]<=11 for row in trace),'nó ausente ou duplicado')
    for depth in range(12):
        rows=[(i,j,r) for d,i,j,r in trace if d==depth]
        verify(len(batch)==len(rows) and {(i,j) for i,j,r in rows}==batch,'nó ausente ou duplicado')
        live=[(i,j) for i,j,r in rows if not r]
        batch={tuple(sorted((2*i+u,2*j+v))) for i,j in live for u,v in product([0,1],repeat=2)}
    assert live==[(3768,14909)] and Counter(r[-1] for r in trace)=={0:51,1:131,2:32,3:9}
def fit(data):
    y=triage('F',data['F'])
    pts=list(map(point,data['propostas']))
    assert len(pts)==16
    r=F('1e-12')
    good={i:e for i,p in enumerate(pts) if (e:=resolvable(p,y,0,r)) is not None}
    first=min(good)
    p=pts[first]
    assert good[first]<ar('7.507e-16') and resolvable(p[2:]+p[:2],y,0,r) is not None
    trace=data['arvore_F']['nos']
    topology(trace)
    for bad in [trace[:-1],trace[:1]+trace[:-1]]:
        neg(lambda:topology(bad),'nó ausente ou duplicado')
    (boxes,counts),hull=project(y,r,False,trace)
    assert hull==list(map(vec,data['arvore_F']['casco']))
    for i in good:
        u=pts[i]
        assert any(all(a<=x<=b for (a,b),x in zip(hull,v)) for v in (u,u[2:]+u[:2]))
    w,s=widths(hull)
    assert w<F('.000684')**2 and s>F('.7470')**2
    details.update(residuo=str(good[first]),vivas=counts,ponto=list(map(str,p)))
    return dict(valid=list(good),first=first,boxes=boxes,excluidas=boxes-sum(counts),
                upper2=str(w),sep2=str(s),lower2=str(max(d2(pts[i],pts[j]) for i,j in combinations(good,2))))
def score(data):
    p=point(data['selecionado'])
    truth=point(data['verdade'])
    assert resolvable(truth,triage('F',data['F']),0,F('1e-12')) is not None
    assert d2(p,truth)<F('2.518e-12')**2
    details['custos2']=list(map(str,costs(p,truth)))
    return dict(erro2=str(d2(p,truth)))
def continuous_contrast(p,q,lower,upper):
    # u em [-1,1]. Agrupar os coeficientes antes de limitar os módulos.
    def model(point,mid,rad):
        result=Poly([1])
        for a,e in zip(point[::2],point[1::2]):
            x=X(a*mid)
            span=X(a*(mid-rad)).union(X(a*(mid+rad)))
            def inverse(v):
                return density(Series([v,1],prec=9)).integral().reversion()
            co=inverse(x)
            h=ar(a*rad)
            tail=inverse(span)[5]*h**5
            assert tail.is_finite()
            # Resto de Taylor de ordem cinco, absorvido pelo termo constante.
            poly=Poly([x+Ball(0,tail.abs_upper())]+[co[i]*h**i for i in range(1,5)])
            result*=Poly([1])-poly*ar(e)
        return result
    stack=[(F('.04'),F('.46'),0)]
    leaves=0
    margin=F(1)
    while stack:
        l,r,depth=stack.pop()
        mid,rad=(l+r)/2,(r-l)/2
        if depth>=4:
            diff=model(p,mid,rad)-model(q,mid,rad)
            bound=diff[0]+Ball(0,sum(abs(diff[i]) for i in range(1,9)).abs_upper())
            if ar(lower)<bound<ar(upper):
                lo,hi=ends(bound)
                margin=min(margin,lo-lower,upper-hi)
                leaves+=1
                continue
        assert depth<22,'cobertura contínua inconclusiva'
        stack.extend([(mid,r,depth+1),(l,mid,depth+1)])
    assert margin>0
    return dict(folhas=leaves,folga=str(margin),limites=[str(lower),str(upper)])

def common_error(data):
    y=triage('U',data['U'])
    R=point(data['R'])
    C=vec(data['centros'])
    assert resolvable(R,C,F('.1'),eps/2) is not None
    pair=list(map(point,data['par_U']))
    assert d2(*pair)>F('.439772')**2
    for p in pair+[R]:
        err=residuals(p,y)
        assert max(abs(v).upper() for v in err)<ar(H)
        assert max(v.lower() for v in err)-min(v.upper() for v in err)>ar(2*eps)
    hist,empty=project(y,eps,True)
    assert empty is None
    family,hull=project(C,5*eps/2,True)
    w,s=widths(hull)
    assert w<F('.002816')**2 and s>F('.74596')**2
    def side(sign,p):
        verify(d2(R,p)>F('.12923985')**2 and all(0<sign*(signal(p,z)-signal(R,z))<ar(H) for z in Z),'sinal do viés')
    details['laterais_J']={}
    for k in (-1,1):
        p=point(data['laterais'][str(k)])
        side(k,p)
        neg(lambda:side(-k,p),'sinal do viés')
        left,right=(p,R) if k==1 else (R,p)
        details['laterais_J'][str(k)]=continuous_contrast(left,right,F(0),H)
    limit=F('1.719556e-5')
    assert limit<2*(H+eps)
    details['par_U_J']=continuous_contrast(*pair,-limit,limit)
    details.update(D2=str(w),separacao2=str(s),historico_d2=str(d2(*pair)))
    return dict(U=hist,familia=family,vazio=empty is None,livre='>0.12923985',constante='<0.002816')


unit=10**8
scale=10**19
box0=((unit,2*unit),(unit//2,unit))*2
def bisect(box,k):
    a,b=box[k]
    mid=(a+b)//2
    assert a<mid<b
    return tuple(box[:k]+(side,)+box[k+1:] for side in [(a,mid),(mid,b)])
def grid(box):
    def split(interval):
        l,h=interval
        points=[l]+[x for x in range(unit,2*unit,unit//8) if l<x<h]+[h]
        return list(zip(points,points[1:]))
    for u,v in product(split(box[0]),split(box[2])):
        if u[0]<=v[1]: yield u,box[1],v,box[3]
def exterior(box):
    for k,((a,b),(l,r)) in enumerate(zip(box0,box,strict=True)):
        assert a<=l<r<=b
        for u,v in [(a,l),(r,b)]:
            if u<v:yield from grid(box[:k]+((u,v),)+box0[k+1:])
@cache
def controls(axis):
    l,r=axis
    tile=8*l//unit-8
    assert 0<=tile<8 and 8*r<=(tile+9)*unit
    change=Poly([ar(F(8*(l+r),unit)-17-2*tile),ar(F(8*(r-l),unit))])
    rows=[]
    for model in models(tile,28 if ctx.prec==128 else 30):
        local=model(change)
        tail=Ball(0,sum(abs(local[k]) for k in range(3,len(local))).abs_upper())
        triple=[]
        for t in [-1,0,1]:
            u=local[0]+t*local[1]+(2*t*t-1)*local[2]+tail
            assert 0<u<1
            a,b=ends(u)
            triple.append((floor(a*scale),ceil(b*scale)))
        rows.append(triple)
    return tuple(zip(*rows))
@cache
def factors(axis,capacity):
    return [[(scale*unit-e*b,scale*unit-e*a) for a,b in t] for t,e in product(controls(axis),capacity)]
def lower(box,w):
    assert len(w)==9 and not sum(w) and all(type(t)==int for t in w)
    if not any(w):return 0
    active=[(k,c,c<0) for k,c in enumerate(w) if c]
    return min(sum(c*left[k][sgn]*right[k][sgn] for k,c,sgn in active)
               for left,right in product(factors(*box[:2]),factors(*box[2:])))
def gap(box,w,y):
    return (F(lower(box,w),(scale*unit)**2)-sum(a*b for a,b in zip(w,y,strict=True)))/sum(map(abs,w))
def read_tree(data,tag,y,outer=box0):
    doc=data['corte_'+tag]
    verify(doc['fim'] is True,'árvore incompleta')
    joint=tag=='conjunto'
    if joint:
        assert F(doc['raio'])==F('.0257') and 2*F('.0257')<=F('.052')
        roots=[a+b for a,b in combinations_with_replacement(grid(outer),2)]
        radius=H*F('.0257')+eps
        target=None
    else:
        target=tuple(map(tuple,doc['retida'])) if tag!='V' else None
        radius=H*F(dict(U='.3571',V='.3527',R='.0265',P='.052')[tag])+(eps if tag in 'UV' else 5*eps/2)
        assert F(doc['raio'])==radius and tuple(map(tuple,doc['dominio']))==outer
        assert target is not None or doc['retida'] is None
        roots=list(exterior(target) if target else grid(outer))
    square=0
    stats=[0,0,0]
    leaves=[]
    min_slack=None
    max_depth=0
    for box,stream in zip(roots,doc['fluxos'],strict=True):
        stack=[(box,0)]
        assert all(type(i)==int for i in stream)
        items=iter(stream)
        while stack:
            b,d=stack.pop()
            assert all(b[k][0]<=b[k+2][1] for k in range(0,len(b),4))
            stats[0]+=1
            max_depth=max(max_depth,d)
            kind=next(items)
            if kind==-1:
                assert joint
                stats[2]+=1
                distance=[max(abs(u-v) for u,v in product(i,j))**2 for i,j in zip(b[:4],b[4:])]
                square=max(square,sum(distance[:2]),sum(distance[2:]))
                assert 400*square<=unit**2
            elif kind==-2:
                stats[1]+=1
                a=tuple(next(items) for i in Z)
                c=tuple(next(items) for i in Z) if joint else (0,)*9
                w=[s+t for s,t in zip(a,c)]
                val=lower(b[:4],a)+(lower(b[4:],c) if joint else 0)
                multiplier=sum(map(abs,w)) if joint else 0
                norm=sum(map(abs,a+c))+multiplier
                slack=(F(val,(scale*unit)**2)-sum(u*v for u,v in zip(y,w))-eps*multiplier/2)/norm-radius
                assert slack>0,(tag,stats,slack)
                min_slack=min(slack,min_slack or slack)
                if not joint: leaves.append((b,a,slack))
            else:
                assert 0<=kind<len(b)
                stack.extend((child,d+1) for child in reversed(bisect(b,kind)))
        assert next(items,None) is None
    assert stats[0]==doc['n']==2*sum(stats[1:])-len(roots)
    if joint: assert F(square,unit**2)==F(4996774884461,2000000000000000)<F('.049984')**2
    details[tag]=dict(raizes=len(roots),profundidade=max_depth,folga_minima=str(min_slack),estatisticas=stats)
    return stats,target,leaves
def admitted(p,y,lam):
    a=[ends(v) for v in residuals(p,y)]
    s=lam*H+eps
    b=(1-lam)*H
    return max(-b,max(h for l,h in a)-s)<=min(b,min(l for l,h in a)+s)
def mixed(data):
    C=vec(data['centros'])
    R=point(data['R'])
    assert resolvable(R,C,F('.1'),eps/2) is not None
    r,inner,_=read_tree(data,'R',C)
    q,domain,_=read_tree(data,'P',C)
    assert widths([(F(l,unit),F(h,unit)) for l,h in inner])[0]<F('.049630')**2
    neg(lambda:read_tree({'corte_conjunto':{'fim':False}},'conjunto',C,domain),'árvore incompleta')
    j,_,_=read_tree(data,'conjunto',C,domain)
    m,a,b=map(point,data['misto']['p'])
    y=vec(data['misto']['y'])
    assert len(y)==9 and all(0<x<F('1.2') for x in y)
    assert admitted(a,C,F('.027')) and admitted(b,C,F('.027')) and d2(a,b)>F('.05012706')**2
    assert admitted(R,y,F('.02618')) and admitted(m,y,F('.02618')) and d2(R,m)>F('.05021991')**2
    err=residuals(R,y)
    intervals=list(map(ends,err))
    assert max(abs(x) for row in intervals for x in row)<H+eps
    mu=[(max(row[i] for row in intervals)-min(row[1-i] for row in intervals)-2*eps)/(2*H) for i in (0,1)]
    assert F('.02617313')<mu[0]<=mu[1]<F('.02617314')
    details['mu_min']=list(map(str,mu))
    return dict(R=r,P=q,conjunto=j,fixo=['0.0265','0.027'],prospectivo=['0.0257','0.02618'])
def robust(data):
    y=triage('U',data['U'])
    R=point(data['R'])
    p,q=map(point,data['u'])
    lam=F('.355')
    s=H*lam+eps
    B=H*(1-lam)
    r0,lo,hi,cut,pair,rl,rh=map(F,['2.1e-8','2.1022441196e-8','2.145e-8','2.149e-8','2.89e-8','2.81060116728289e-6','2.81060116728290e-6'])
    assert r0<lo<hi<cut<pair<rl<rh
    a,inner,ext=read_tree(data,'U',y)
    b,_,leaves=read_tree(data,'V',y,inner)
    assert len(ext)==109 and len(leaves)==4
    assert min(x[-1] for x in ext)+r0-cut>F('4.34e-12')
    assert min(x[-1] for x in leaves)>F('2.4478e-10')
    hull=[(F(l,unit),F(h,unit)) for l,h in inner]
    w=widths(hull)[0]
    assert w==F(457,200000)<F('.047802')**2
    for i in (0,2):
        assert sum(max(0,x-u,l-x)**2 for (l,u),x in zip(hull[:2],R[i:i+2]))>F('.278')**2
    direction=(-1,0,1,0,0,-1,1,-1,1)
    margins=[]
    for k,(box,weights,_) in enumerate(leaves):
        blocks=[box]
        if k in (1,2):
            left,right=bisect(box,0)
            blocks=[t for u in bisect(left,2) for t in bisect(u,0)]+[right]
        for sub in blocks:
            m=gap(sub,weights,[v+hi*t for v,t in zip(y,direction)])-s
            assert m>F('2.984e-11')
            margins.append(str(m))
    assert len(margins)==12
    vals=[[ends(v) for v in residuals(u,y)] for u in (R,p,q)]
    assert all(0<=h-l<F('1e-25') for row in vals for l,h in row)
    g,f,j=vals
    def peak(row,bias=0):
        return max(abs(v-bias) for line in row for v in line)
    def perturb(row,dr,r):
        return [(l+t*r,h+t*r) for (l,h),t in zip(row,dr,strict=True)]
    B0,B5,BR=vec(['.67710971570931e-6','-3.24941423e-6','1.160177867373354e-6'])
    assert max(abs(B0),abs(B5),abs(BR))<B
    assert peak(g)+pair<H and s-peak(f,B0)-lo>F('2.25e-19')
    dr=(1,1,0,0,0,0,-1,1,0)
    dp=(0,-1,0,0,0,1,-1,1,-1)
    for vecdir,rad in [(direction,hi),(dp,pair),(dr,rh)]:
        assert peak(perturb(g,vecdir,rad))<H and all(0<v+t*rad<F('1.2') for v,t in zip(y,vecdir))
    assert s-peak(perturb(f,dp,pair),B0)>F('2.10224e-8') and s-peak(perturb(j,dp,pair),B5)>F('5.6617e-12')
    assert F('.05004376023864')**2<d2(p,q)<F('.05004376023865')**2
    assert s-peak(perturb(g,dr,rh),BR)>F('5.79e-21')
    assert all(h<g[6][0] for i,(l,h) in enumerate(g) if i!=6) and all(l>g[7][1] for i,(l,h) in enumerate(g) if i!=7)
    contact=[(v-u)/2-s for v,u in zip(g[6],reversed(g[7]))]
    center=[(v+u)/2 for v,u in zip(g[6],g[7])]
    assert rl<min(contact)<=max(contact)<rh and max(map(abs,center))<B and dr[6:8]==(-1,1)
    for i,(row,t) in enumerate(zip(g,dr)):
        for v,c,r in product(row,center,contact):
            assert H-abs(v+t*r)>F('5.28982e-6')
            if i not in (6,7):assert abs(v+t*r-c)<F('2.684e-6')<s
    details.update(residuos=vals,refino=margins,contato=contact,vies=center,diametro_par2=d2(p,q))
    return dict(intervalos={k:list(map(str,pair)) for k,pair in [('vazio',[lo,hi]),('D',[cut,pair]),('R',[rl,rh])]},
        U=a,V=b,refino=len(margins),residuos=sum(map(len,vals)),lambda_=str(lam),D2=str(w),
        distancia='>0.278',folga=str(cut-hi),contato=[7,8],ordem='vazio<D>0.05<retorno_R',fixos=['R','datas','controles'])


def quantized(p,z):
    val=signal(p,z)+ar('.1')
    k=round(float(val)*100000)
    assert abs(val-ar(k*H))<ar(H/2)
    return k
def exclude_diagonal(y,extra):
    # Na diagonal, 1-eX é positivo. Ampliar as células antes da raiz.
    gaps=[]
    for m in range(64):
        lo,hi=half,F(1)
        for z,v in zip(Z,y,strict=True):
            s=v-F('.1')
            radius=H/2+extra
            assert 0<s-radius<s+radius<1
            lo=max(lo,ends((1-ar(s+radius).sqrt())/X((1+F(m+1,64))*z))[0])
            hi=min(hi,ends((1-ar(s-radius).sqrt())/X((1+F(m,64))*z))[1])
        gaps.append(lo-hi)
    assert len(gaps)==64 and min(gaps)>(F('.01322') if extra==0 else F('.01295'))
    return dict(faixas=64,ampliacao=str(extra),folgas=list(map(str,gaps)),minimo=str(min(gaps)))

def acquisition(data):
    y=triage('Q',data['Q'])
    names=['10','A','B','6','G']
    points=[point(data['cinco'][k]) for k in names]
    def same(observed):
        for p in points:
            verify(all(v==H*quantized(p,z) for v,z in zip(observed,Z,strict=True)),'código incompatível')
    same(y)
    neg(lambda:same([y[0]+H,*y[1:]]),'código incompatível')
    paircosts={a+'-'+b:costs(p,q) for (a,p),(b,q) in combinations(zip(names,points),2)}
    adj=[d2(p,q) for p,q in zip(points,points[1:])]
    assert adj==sorted(set(adj),reverse=True)
    assert min(adj)>F('.1')**2
    def slope(p,l,r):
        terms=[]
        for a,e in zip(p[::2],p[1::2]):
            x=X(a*l).union(X(a*r))
            terms.append((1-ar(e)*x,-ar(a*e)/density(x)))
        (a,b),(c,d)=terms
        return a*d+b*c
    cells=512 if ctx.prec==128 else 1024
    h=F(1,100*cells)
    low,high=F(1),F(0)
    for i in range(cells):
        l=Z[-1]+i*h
        slopes=[slope(p,l,l+h) for p in points]
        values=[signal(p,l+h/2) for p in points]
        for a,b in [(0,1),(1,2),(2,3),(3,4),(0,4)]:
            enclosure=values[b]-values[a]+Ball(0,ar(h/2))*(slopes[b]-slopes[a])
            assert 0<enclosure<ar(H)
            if (a,b)==(0,4):assert slopes[b]-slopes[a]>0
            v,u=ends(enclosure)
            low,high=min(low,v),max(high,u)
    def table(js):
        t={str(j):[quantized(p,Z[-1]+F(j,6400)) for p in points] for j in js}
        verify(len(set(zip(*t.values())))==5,'ramo ausente')
        return t
    codes=table([32,40,44,60])
    six,g=points[3:]
    gp=point([*g[:3],g[3]+F('1e-6')])
    end=point([g[0],g[1]+F('1e-6'),*g[2:]])
    for p in (gp,end):
        assert all(H*quantized(p,z)==v for z,v in zip(Z,y,strict=True))
    column=[quantized(gp,Z[-1]+F(int(j),6400)) for j in codes]
    assert column==[row[3] for row in codes.values()]==[66823,66642,66552,66190]
    assert d2(six,gp)>F('.11345')**2
    details.update(G_linha=column,distancia2_6_G_linha=str(d2(six,gp)),segmento_G=True,
                   diagonal=[exclude_diagonal(y,e) for e in (F(0),H)])
    neg(lambda:table([32,40,44]),'ramo ausente')
    paths=[]
    for i in range(5):
        seq=[32]
        if codes['32'][i]==66822:seq.append(40)
        else:
            assert codes['32'][i]==66823
            seq.append(44)
            if codes['44'][i]==66552:seq.append(60)
        paths.append(tuple((j,codes[str(j)][i]) for j in seq))
    assert len(set(paths))==5 and all(2<=len(path)<=3 for path in paths)
    assert round(F(5,2))==2 and round(F(7,2))==4
    collision=[quantized(points[3],z)==quantized(points[4],z) for z in (F('.4527'),F('.46'))]
    assert all(collision) and d2(points[3],points[4])>F('.10')**2
    aligned=six[2:]+six[:2]
    centers=[tuple((a+b)/2 for a,b in zip(aligned,other,strict=True)) for other in (points[2],g)]
    # O centro da tripla usado em RC1 tinha o segundo canal do outro centro.
    legacy=point(['1.27170746040715585','.60173877568451945','1.9024388502410521','.94414807065478225'])
    assert legacy!=centers[0] and max(d2(legacy,p) for p in points[2:])==adj[2]/4
    details['centro_RC1_distinto']=True
    radii=[]
    details['centros']=[]
    for k,c in enumerate(centers,2):
        # Um corte fixo pode remover no máximo uma fronteira adjacente.
        lb=sorted(adj,reverse=True)[k]/4
        groups=list(zip(*list(codes.values())[:k]))
        assert len(set(groups))==k+1 and len(set(groups[k:]))==1
        assert max(d2(c,p) for p in points[k:])==lb
        other=points[2] if k==2 else g
        assert d2(six,c)==d2(other,c)==lb
        past=[quantized(c,z) for z in Z]
        assert all(H*v!=obs for v,obs in zip(past,y,strict=True))
        new={j:quantized(c,Z[-1]+F(int(j),6400)) for j in ('32','40','44')}
        assert all(new[j]!=codes[j][3] for j in new)
        details['centros'].append(dict(ponto=list(map(str,c)),historico=past,novos=new))
        radii.append(str(lb))
    details.update(celulas=cells,d2=paircosts,limites=[low,high],raios2=radii,caminhos=paths)
    return dict(codigos=codes,pares=len(paircosts),fixas=len(codes),adaptativas=max(map(len,paths)),folhas=len(set(paths)),refutado=all(collision))

future=F('.46')
def weights(n):
    dates=Z[-n:]
    vals=[prod((future-u)/(v-u) for u in dates if u!=v) for v in dates]
    assert all(sum(w*z**k for w,z in zip(vals,dates))==future**k for k in range(n))
    return vals
def remainders(data):
    # Taylor sobre 8 intervalos e extremos das capacidades. Sexta ordem intervalar.
    def channel(k,e,z):
        a,t=jet(k,z,6)
        co=[-ar(e)*v for v in a+[t]]
        co[0]+=1
        return co
    def bound(n):
        w=list(map(ar,[-s for s in weights(n)]+[F(1)]))
        family=[[channel(k,e,z) for z in Z[-n:]+[future]] for k,e in product(range(8),[half,1])]
        lo,hi=F(1),F(-1)
        for u,v in combinations_with_replacement(family,2):
            def coefficient(i,j):
                return sum(f*x[i]*y[j] for f,x,y in zip(w,u,v))
            radius=sum(coefficient(i,j).abs_upper() for i,j in product(range(7),repeat=2) if i or j)
            a,b=ends(coefficient(0,0)+Ball(0,radius.upper()))
            lo,hi=min(lo,a),max(hi,b)
        return lo,hi
    # Checagem adicional da cúbica por Hermite com o mesmo inversor.
    def cubic(k,e,z):
        w=z/32
        a=X(z+k*w)
        b=X(z+(k+1)*w)
        interval=a.union(b)
        # Quarta derivada via coeficiente da série inversa.
        c=density(Series([interval,1],prec=8)).integral().reversion()[4]
        err=Ball(0,abs(c*ar(w)**4/16).upper())
        return [1-ar(e)*(v+err) for v in (a,a+ar(w/3)/density(a),b-ar(w/3)/density(b),b)]
    rows=[]
    for k,e in product(range(32),[half,1]):
        rows.extend(zip(*(cubic(k,e,z) for z in Z[-4:]+[future])))
    coeff=[11,-48,88,-176,125]
    herm=Matrix(rows)*Matrix([[v*j for v,j in zip(r,coeff)] for r in rows]).transpose()
    assert len(rows)==256
    lo=min(x.lower() for x in herm.entries())/125
    hi=max(x.upper() for x in herm.entries())/125
    assert ar('-.000022844')<lo<=hi<ar('.000019280')
    bounds=[]
    for n,limits in [(4,['-0.00002284399593','0.00001927935763']),(5,['-0.00002571859209','0.00000103002112'])]:
        l,h=bound(n)
        assert F(limits[0])<=l<=h<=F(limits[1]),(n,l,h)
        bounds.append(limits)
        details[str(n)]=[l,h]
    details['Hermite']=[str(lo),str(hi)]
    assert weights(4)==[F(t,125) for t in [-11,48,-88,176]] and sum(map(abs,weights(4)))==F(323,125)
    assert max(map(abs,vec(bounds[0])))+F(323,125)*(H+eps)<F('.000048684')
    return dict(M=32,coeficientes=len(rows)**2,cubica=bounds[0],quarta=bounds[1],uniforme='<0.000048684')
def close(data):
    y=triage('U',data['U'])
    def join(r):
        verify(r['M']==32 and r['coeficientes']==65536,'controle incompleto')
        intervals=[]
        for n,label in [(4,'cubica'),(5,'quarta')]:
            w=weights(n)
            est=sum(a*(v-F('.1')) for a,v in zip(w,y[-n:]))
            padding=sum(map(abs,w))*(H+eps)
            l,h=vec(r[label])
            verify(l<h,'extremos invertidos')
            intervals.append((est+l-padding,est+h+padding))
        return max(t[0] for t in intervals),min(t[1] for t in intervals)
    r=data['restos']
    neg(lambda:join(dict(r,M=16,coeficientes=16384)),'controle incompleto')
    neg(lambda:join(dict(r,quarta=r['quarta'][::-1])),'extremos invertidos')
    a,b=join(r)
    low,high='0.56095416','0.56104085'
    assert F(low)<=a<b<=F(high)
    assert (F(low)+F(high))/2==F('.560997505') and (F(high)-F(low))/2==F('.000043345')
    # Auditoria a posteriori. As testemunhas não entram em join().
    vals=[]
    for p in map(point,data['par_U']):
        assert resolvable(p,y,F('.1'),H+eps) is not None
        u=signal(p,future)
        assert ar(a)<u<ar(b)
        vals.append(u)
    assert (vals[0]-vals[1])/2>ar('.000008597776685')
    linear=sum(c*(x-F('.1')) for c,x in zip(weights(2),y[-2:]))
    assert abs(vals[1]-ar(linear))>ar('.0001848079')
    details.update(intersecao=[a,b],testemunhas=list(map(str,vals)),reta=linear)
    return dict(intervalo=[low,high],previsao='0.560997505',raio='0.000043345',piso='>0.000008597776685')

if __name__=='__main__':
    name=sys.argv[1]
    data=json.load(sys.stdin)
    details={}
    bits=int(sys.argv[2])
    if bits:
        import flint
        from flint import arb as Ball,arb_mat as Matrix,arb_poly as Poly,arb_series as Series,ctx,acb
        assert bits in (128,256) and flint.__version__=='0.9.0' and flint.__FLINT_VERSION__=='3.6.0'
        ctx.prec=bits
        ctx.threads=1
        tabs=build_integral()
        details.update(flint=flint.__version__,nativo=flint.__FLINT_VERSION__,threads=ctx.threads)
    fun={'V5':v5,'AC':ac,'L05':pilot,'F':fit,'PONTOS':score,'A02':common_error,
         'A03':mixed,'A05':robust,'Q':acquisition,'G01':remainders,'FECHO':close}[name]
    result=fun(data)
    print(json.dumps(dict(ensaio=name,bits=bits,resultado=result,evidencia=details),default=str,allow_nan=False))

