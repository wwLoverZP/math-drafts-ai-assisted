"""Ensaios adversos em cópias mínimas, com retorno separado para cada processo."""
import json,sys,subprocess,tempfile,runpy,secrets
from pathlib import Path
from unittest.mock import patch
if not __debug__ or not sys.flags.isolated:raise SystemExit('usar -I sem -O')
base=Path(__file__).resolve().parent
V=runpy.run_path(str(base/'verificar.py'))
run=V['attempt']
sha,dump,save=V['sha'],V['dump'],V['save']
ref='referencias/A05.json'
inputs=V['required']('A05')+['SHA256SUMS']
def fingerprint():
    return V['inventory'](base,inputs)
def copy(where,mode):
    where.mkdir()
    for p in inputs:
        if (mode=='ausente' and p==ref) or (mode=='entrada' and p=='certificados/corte_V.json'):continue
        dest=where/p
        dest.parent.mkdir(exist_ok=True,parents=True)
        b=(base/p).read_bytes()
        if mode=='adulterada' and p==ref:b=b.replace(b'\n',b'\r\n')
        if mode=='manifesto' and p=='SHA256SUMS':
            b=b.replace(sha((base/ref).read_bytes()).encode(),b'0'*64)
        save(dest,b)

def execute(folder,name,temporary):
    dest=temporary/('Cópia '+name)
    copy(dest,name)
    before=V['inventory'](dest,inputs)
    def mutated(i,trial):
        trial.update(tipo='comparador isolado',base=sha(original))
        if name=='texto':return original.replace(b'\n',b'\r\n')
        doc=json.loads(original)
        if name=='ciencia':doc['intervalos']['D'][0]='2148/100000000000'
        if name=='folha':doc['refino']-=1
        if name=='sinal':doc['distancia']='<0.278'
        if name=='parcial':del doc['contato']
        return dump(doc)
    if name in ('igual','ausente','entrada','adulterada','manifesto','otimizacao','gravar'):
        flags=['-O'] if name=='otimizacao' else []
        job=[sys.executable,'-I','-B','-X','utf8',*flags,str(dest/'verificar.py'),'A05']
        if name=='gravar':job.append('--gravar')
        p=subprocess.run(job,capture_output=True,cwd=folder,timeout=200)
        summary=json.loads(p.stdout)
        assert p.returncode==summary['retorno']
        if 'pasta' in summary:
            out=temporary/summary['pasta']
            result=json.loads((out/'A05.json').read_bytes())
            assert result['veredito']==summary['veredito']
            assert result['nivel']==summary['nivel']=='certificado_intervalar'
            if name=='manifesto':
                assert result['calculo']=='NAO_EXECUTADO' and result['rodadas']==[]
                assert result['primeira'][0]=='SHA256SUMS' and 'âncora' in result['primeira'][2]
                probe=subprocess.run([*job[:-1],'INTEGRIDADE'],capture_output=True,cwd=folder,timeout=30)
                report=json.loads(probe.stdout)
                assert probe.returncode==report['retorno']==1 and report['veredito']=='INTEGRIDADE_FALHOU'
                assert report['primeira']==result['primeira']
            if name=='igual':
                global original
                original=(out/'A05.resultado.json').read_bytes()
                assert original==(base/ref).read_bytes()
        else:result=summary
        save(folder/(name+'.json'),dump(result))
    elif name in ('excecao','sem_json','tempo','importacao'):
        # Exercita o supervisor com falhas de processo simuladas. Sem depender de módulo ausente no sistema.
        fake={'excecao':subprocess.CompletedProcess([],1,b'',b'AssertionError'),
              'importacao':subprocess.CompletedProcess([],1,b'',b'ImportError'),
              'sem_json':subprocess.CompletedProcess([],0,b'OK',b'')}
        cfg={'side_effect':subprocess.TimeoutExpired([],180)} if name=='tempo' else {'return_value':fake[name]}
        with patch.object(subprocess,'run',**cfg):result,_=run(dest,'A05',{})
        save(folder/(name+'.json'),dump(result))
    else:
        result,data=run(dest,'A05',{},mutated)
        save(folder/(name+'.json'),dump(result))
        save(folder/(name+'.bin'),data)
    assert V['inventory'](dest,inputs)==before
    if name=='ausente':assert not (dest/ref).exists()
    if name=='texto':assert result['equivalencia'] and not result['identidade']
    if name in ('ciencia','folha','parcial','sinal'):assert result['equivalencia'] is False
    return result
if __name__=='__main__':
    if len(sys.argv)!=1:raise SystemExit(2)
    start=fingerprint()
    folder=base.parent/('controles_'+secrets.token_hex(5))
    folder.mkdir()
    modes={'igual':'IDENTICO','ausente':'REFERENCIA_AUSENTE','entrada':'ENTRADA_AUSENTE',
           'adulterada':'INTEGRIDADE_FALHOU','manifesto':'INTEGRIDADE_FALHOU','texto':'DIFERENCA_TEXTUAL',
           **dict.fromkeys(('ciencia','folha','sinal','parcial'),'DIVERGENCIA_CIENTIFICA'),
           **dict.fromkeys(('excecao','sem_json','tempo','importacao','otimizacao','gravar'),'ERRO_EXECUCAO')}
    outcome=[]
    for name,expected in modes.items():
        with tempfile.TemporaryDirectory(dir=folder) as temp:
            r=execute(folder,name,Path(temp))
        good=r['veredito']==expected and (r['retorno']==0)==(name=='igual') and start==fingerprint()
        row=dict(controle=name,esperado=expected,obtido=r['veredito'],retorno=r['retorno'],passou=good)
        print(json.dumps(row),flush=True)
        outcome.append(row)
    save(folder/'resumo.json',dump(outcome))
    print(json.dumps(dict(pasta=folder.name,total=len(outcome),passaram=sum(q['passou'] for q in outcome))))
    raise SystemExit(int(not all(q['passou'] for q in outcome)))
