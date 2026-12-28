"""Supervisor de leitura, comparação e publicação local dos resultados de uma rodada."""
import hashlib,json,platform,subprocess,sys,secrets,time,re
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
ROOT=Path(__file__).resolve().parent
VERSION='MS01-local-1.2.0'
def output_parent():
    # A pasta integrada também tem um inventário fechado. Nunca criar saídas nela.
    parent=ROOT.parent
    if any((parent/p).exists() for p in ('NOTA_CIENTIFICA.md','REPRODUCAO.md')) or (
            ROOT.name.casefold()=='computacional' and (parent/'SHA256SUMS').exists()):
        raise ValueError('Montagem integrada protegida. Copie apenas computacional para uma área de execução externa. Consulte REPRODUCAO.md.')
    return parent
def level(case):
    if case in ('L05','V5'):return 'registro'
    if case=='AC':return 'prova_racional'
    return 'certificado_intervalar'
PIN='791e108ae92adad5f4db7cafb72579bfcb3863d2f7d5d0b224858569df4acf0e'
# Os nomes após / são relativos à raiz deste arquivo.
PLAN={
 'V5':['sinais'],'AC':[],'L05':['piloto'],
 'F':['@F','propostas','arvore_F'],'PONTOS':['@F','!F'],
 'A02':['@U','centros','R','laterais','par_U'],
 'A03':['R','centros','misto','corte_R','corte_P','corte_conjunto'],
 'A05':['@U','R','u','corte_U','corte_V'],
 'Q':['@Q','cinco'],'G01':[],'FECHO':['@U','par_U']}
DEPS={'PONTOS':'F','FECHO':'G01'}
RELEASE={'F':'F','A02':'U','A05':'U','FECHO':'U','Q':'Q'}
def files(case):
    items={k.replace('@','').replace('!F','verdade'):
           ('entradas/'+k[1:] if k.startswith('@') else 'pontuacao/F' if k=='!F' else 'certificados/'+k)+'.json'
           for k in PLAN[case]}
    return items
def required(case):
    return ['calcular.py','verificar.py','referencias/'+case+'.json',*files(case).values()]+(
        ['controles/'+RELEASE[case]+'.json'] if case in RELEASE else [])
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def unique(entries):
    d=dict(entries)
    if len(d)!=len(entries): raise ValueError('chave repetida')
    return d
def decode(b):
    return json.loads(b.decode('utf8'),object_pairs_hook=unique,parse_constant=lambda _:1/0)
def save(p,b):
    with p.open('xb') as out: out.write(b)
def manifest(root):
    path=root/'SHA256SUMS'
    if path.resolve()!=path or path.stat().st_nlink!=1:raise ValueError('alias de manifesto')
    raw=path.read_bytes()
    lines=raw.decode('ascii').splitlines()
    if len(lines)!=42 or any(not re.fullmatch(r'[0-9a-f]{64}  [A-Za-z0-9_./-]+',line) for line in lines):
        raise ValueError('manifesto inválido')
    entries=unique([(r[66:],r[:64]) for r in lines])
    names={p for case in PLAN for p in required(case)}
    names.update(('.gitattributes','README.md','METODO.md','AMBIENTES.md','controles.py','requirements.txt'))
    if set(entries)!=names:raise ValueError('inventário computacional inesperado')
    rows=sorted(h+'  '+p+'\n' for p,h in entries.items() if p=='calcular.py' or p.endswith('.json'))
    if len(rows)!=35 or sha(''.join(rows).encode())!=PIN:
        raise ValueError('manifesto diverge da âncora dos dados e do cálculo')
    return entries,sha(raw)
def checked_manifest(root):
    try:
        return manifest(root),None
    except (ValueError,OSError) as exc:
        msg=str(exc).replace(str(root),'[raiz]')
        return None,['SHA256SUMS','manifesto válido e compatível com a âncora',type(exc).__name__+': '+msg[:250]]
def inventory(root,paths):
    d={}
    for p in paths:
        q=root/p
        if q.resolve()!=q or (q.exists() and q.stat().st_nlink!=1):d[p]='ALIAS'
        elif not q.is_file():d[p]=None
        else:d[p]=sha(q.read_bytes())
    return d
def difference(a,b,path='$'):
    if type(a)!=type(b):return [path,a,b]
    if isinstance(a,dict):
        for k in sorted(set(a)|set(b)):
            if k not in a or k not in b:return [path+'.'+k,a.get(k,'AUSENTE'),b.get(k,'AUSENTE')]
            d=difference(a[k],b[k],path+'.'+k)
            if d:return d
    elif isinstance(a,list):
        if len(a)!=len(b):return [path+'.length',len(a),len(b)]
        for i,(x,y) in enumerate(zip(a,b)):
            d=difference(x,y,path+'['+str(i)+']')
            if d:return d
    elif a!=b:return [path,a,b]
def compare(record,reference,observed):
    record.update(identidade=reference==observed,sha_saida=sha(observed),equivalencia=False)
    try:
        diff=difference(decode(reference),decode(observed))
    except Exception as e:
        diff=['$','JSON completo',type(e).__name__]
    if diff:
        record['primeira']=diff
        return 'DIVERGENCIA_CIENTIFICA'
    record['equivalencia']=True
    if reference!=observed:
        i=next((i for i,(a,b) in enumerate(zip(reference,observed)) if a!=b),min(len(reference),len(observed)))
        record['primeira']=['byte '+str(i),reference[i:i+1].hex(),observed[i:i+1].hex()]
        return 'DIFERENCA_TEXTUAL'
    return 'IDENTICO'
def child(root,case,bits,inputs,trial):
    args=[sys.executable,'-I','-B','-X','utf8',str(root/'calcular.py'),case,str(bits)]
    trial.update(comando=['python',*args[1:5],'calcular.py',case,str(bits)],stdin=sha(dump(inputs)))
    proc=subprocess.run(args,cwd=root,input=dump(inputs),capture_output=True,timeout=180)
    stderr=proc.stderr.decode('utf8','replace').replace(str(root),'[raiz]').replace(sys.executable,'[python]')
    trial.update(retorno=proc.returncode,stderr=stderr,stdout_sha=sha(proc.stdout))
    proc.check_returncode()
    packet=decode(proc.stdout)
    if packet['ensaio']!=case or packet['bits']!=bits or not isinstance(packet['evidencia'],dict):
        raise ValueError('pacote inesperado')
    trial.update(evidencia=packet['evidencia'])
    return dump(packet['resultado'])
def attempt(root,case,previous,control=None):
    t=time.perf_counter()
    ref='referencias/'+case+'.json'
    paths=required(case)
    precision=[0] if case in ('AC','L05','V5') else [128,256]
    rec=dict(esquema='1.1',edicao=VERSION,ensaio=case,nivel=level(case),utc=datetime.now(timezone.utc).isoformat(),
        ambiente=dict(python=platform.python_version(),plataforma=platform.platform(),maquina=platform.machine(),
        otimizacao=sys.flags.optimize,utf8=sys.flags.utf8_mode,isolado=sys.flags.isolated),
        precisao=precision,obrigatoria=True,politica='identidade binária e certificado completos',
        integridade=False,calculo='NAO_EXECUTADO',identidade=None,equivalencia=None,primeira=None,
        sha_saida=None,sha_esperado=None,rodadas=[],dependencias={})
    status='ERRO_EXECUCAO'
    out=None
    result,problem=checked_manifest(root)
    if problem:
        rec.update(veredito='INTEGRIDADE_FALHOU',retorno=1,primeira=problem,segundos=round(time.perf_counter()-t,6))
        return rec,None
    entries,stamp=result
    try:
        pre=inventory(root,paths)
        wanted={p:entries.get(p) for p in paths}
        rec.update(antes=pre,esperado=wanted,manifesto=stamp,sha_esperado=wanted[ref])
        for p in [ref]+paths:
            if pre[p] is None or pre[p]!=wanted[p]:
                rec['primeira']=[p,wanted[p],pre[p]]
                status=('INTEGRIDADE_FALHOU' if pre[p] else 'REFERENCIA_AUSENTE' if p==ref else 'ENTRADA_AUSENTE')
                break
        else:
            rec['integridade']=True
            if not __debug__ or sys.flags.optimize or not sys.flags.isolated or not sys.flags.utf8_mode:
                raise ValueError('usar -I -B -X utf8 sem -O')
            baseline=(root/ref).read_bytes()
            inputs={k:decode((root/v).read_bytes()) for k,v in files(case).items()}
            if case in DEPS:
                parent=previous[DEPS[case]]
                if parent['retorno'] or parent['manifesto']!=stamp:raise ValueError('dependência reprovada')
                rec['dependencias'][DEPS[case]]=sha(dump(parent))
            rec['calculo']='INICIADO'
            for i,bits in enumerate(precision):
                trial={'bits':bits}
                rec['rodadas'].append(trial)
                if case=='PONTOS':inputs['selecionado']=parent['rodadas'][i]['evidencia']['ponto']
                if case=='FECHO':inputs['restos']=parent['resultado']
                out=child(root,case,bits,inputs,trial) if control is None else control(i,trial)
                status=compare(rec,baseline,out)
                trial.update(sha_resultado=sha(out),comparacao=status)
                if status!='IDENTICO':break
            rec['calculo']='CONCLUIDO' if len(rec['rodadas'])==len(precision) else 'INTERROMPIDO'
            if status=='IDENTICO':
                if case in RELEASE:
                    k=RELEASE[case]
                    date,bg=map(Fraction,decode((root/('controles/'+k+'.json')).read_bytes())['branco'])
                    if date!=Fraction('4.6') or bg!=Fraction(inputs[k]['fundo']):raise ValueError('branco final')
                    rec['controle_final']='conferido após cálculo'
                rec['resultado']=decode(out)
    except Exception as e:
        status='ERRO_EXECUCAO'
        reason=str(e).replace(str(root),'[raiz]').replace(sys.executable,'[python]')
        if isinstance(e,subprocess.SubprocessError):reason='falha do processo científico'
        rec.update(calculo='ERRO',primeira=['execucao','resultado completo',type(e).__name__+': '+reason[:250]])
    try:
        post=rec['depois']=inventory(root,paths)
        if post!=rec.get('antes') or sha((root/'SHA256SUMS').read_bytes())!=stamp:
            rec['integridade']=False
            status='INTEGRIDADE_FALHOU'
            if rec.get('antes') is not None:
                rec['primeira']=difference(rec.get('antes'),post) or ['manifesto','imutável','alterado']
    except Exception:
        rec['integridade']=False
        status='INTEGRIDADE_FALHOU'
    rec.update(veredito=status,retorno=int(status!='IDENTICO'),segundos=round(time.perf_counter()-t,6))
    return rec,out
def main():
    args=sys.argv[1:] or ['TODOS']
    if len(args)!=1 or args[0] not in [*PLAN,'TODOS','INTEGRIDADE']:
        raise ValueError('escolher um caso, TODOS ou INTEGRIDADE. Gravação de referências proibida')
    mode=args[0]
    if mode=='INTEGRIDADE':
        result,problem=checked_manifest(ROOT)
        if problem:
            print(json.dumps(dict(veredito='INTEGRIDADE_FALHOU',retorno=1,primeira=problem)))
            return 1
        expected,h=result
        allfiles={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p!=ROOT/'SHA256SUMS'}
        bad=expected!=inventory(ROOT,expected) or allfiles!=set(expected)
        print(json.dumps(dict(manifesto=h,arquivos=len(expected),veredito='INTEGRIDADE_FALHOU' if bad else 'IDENTICO',retorno=int(bad))))
        return int(bad)
    out=output_parent()/('resultados_'+secrets.token_hex(5))
    out.mkdir(mode=0o755,exist_ok=False)
    out=out.resolve()
    if out.is_relative_to(ROOT):raise ValueError('destino inválido')
    selected=list(PLAN) if mode=='TODOS' else ([DEPS[mode]] if mode in DEPS else [])+[mode]
    previous={}
    for name in selected:
        r,data=attempt(ROOT,name,previous)
        save(out/(name+'.json'),dump(r))
        if data is not None:save(out/(name+'.resultado.json'),data)
        previous[name]=r
        print(json.dumps(dict(pasta=out.name,ensaio=name,nivel=r['nivel'],veredito=r['veredito'],primeira=r['primeira'],segundos=r['segundos'],retorno=r['retorno'])),flush=True)
    return int(any(r['retorno'] for r in previous.values()))
if __name__=='__main__':
    try:code=main()
    except Exception as exc:
        print(json.dumps(dict(veredito='ERRO_EXECUCAO',retorno=2,primeira=str(exc))))
        code=2
    sys.exit(code)
