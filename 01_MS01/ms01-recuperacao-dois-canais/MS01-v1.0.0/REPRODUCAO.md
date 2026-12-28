# Como conferir os resultados do MS01

**MS01 · v1.0.0** · [Página inicial](README.md) · [Quadro científico](NOTA_CIENTIFICA.md#quadro) · [Correções](ERRATAS_E_LIMITES.md)

Interface `MS01-local-1.2.0` em `computacional/`. Use este roteiro para a montagem da v1.0.0. O componente contém os 11 ensaios, os 16 controles e os diagnósticos adicionais desta edição.

## 1. Escolha o nível de verificação

| Nível | Pergunta respondida | Exemplo |
|---|---|---|
| Registros | Os arquivos e resultados arquivados são consistentes entre si? | Recontar as linhas de L05 e as partições e margens declaradas na v5. |
| Prova ou certificado | As propostas fornecidas, os dados e as desigualdades permitem a conclusão? | Testar a árvore de F, as cinco testemunhas de Q ou os restos de G01. |
| Regeneração | A partir de quais insumos o processo refaz sorteios, otimização, construção de árvores e resultados? | Repetir o piloto desde o gerador e a busca. Fora da promessa integral desta edição. |

Conferir um certificado pode exigir recalcular integrais e refazer subdivisões. Isso não mostra que a busca voltaria a propor a mesma solução. Uma repetição do desenvolvimento que compartilha dados e Arb/FLINT deixa dependências numéricas comuns.

## 2. Ambiente e comandos da versão 1.0.0

**Manifesto computacional v1.0.0 — `5b92877deb810dcd38e6a40d15a30757268d35ea4f527844ca575450eb7fef1a`.** A raiz tem manifesto próprio. O guia usa PowerShell 7 no Windows. Os cálculos são executados pelo CPython. A instalação completa usa o wheel local descrito em [Ambientes](computacional/AMBIENTES.md). As avaliações externas anteriores referem-se a outras versões.

### Verifique o pacote antes de executar

Extraia o ZIP em uma pasta nova. No PowerShell 7, entre em `MS01-v1.0.0`, ao lado deste guia. Para o ZIP da edição, compare seu hash e o do manifesto da raiz com os valores publicados. No arquivo automático do repositório inteiro, use apenas a subpasta da edição e confira o manifesto da raiz dessa subpasta. A verificação abaixo confere todos os arquivos, inclusive os ocultos. Cada manifesto deixa de fora apenas a si próprio. Uma cópia destinada a controle de versão precisa ser conferida antes de criar metadados locais.

~~~powershell
$ErrorActionPreference = 'Stop'
Get-FileHash -Algorithm SHA256 -LiteralPath .\SHA256SUMS
function Testar-InventarioMS01([string]$pasta, [int]$quantidade) {
    $base = (Resolve-Path -LiteralPath $pasta).Path
    $linhas = @(Get-Content -LiteralPath (Join-Path $base 'SHA256SUMS') -Encoding utf8)
    $lista = @(Get-ChildItem -LiteralPath $base -Recurse -Force -File)
    if ($linhas.Count -ne $quantidade -or $lista.Count -ne ($quantidade+1)) { throw "Contagem em $base" }
    $mapa = @{}
    foreach ($linha in $linhas) {
        if ($linha -cnotmatch '^([0-9a-f]{64})  ([A-Za-z0-9_./-]+)$') { throw $linha }
        $nome = $Matches[2]
        if ($mapa.ContainsKey($nome) -or $nome -eq 'SHA256SUMS') { throw $nome }
        $mapa[$nome] = $Matches[1]
    }
    foreach ($item in $lista) {
        $rel = $item.FullName.Substring($base.Length + 1).Replace('\','/')
        if ($rel -ceq 'SHA256SUMS') { continue }
        if ($mapa.Keys -cnotcontains $rel -or (Get-FileHash -Algorithm SHA256 -LiteralPath $item.FullName).Hash -ne $mapa[$rel]) { throw $rel }
    }
    "Conferidos $quantidade arquivos em $base"
}
Testar-InventarioMS01 . 48
Testar-InventarioMS01 .\computacional 42
if ((Get-FileHash -Algorithm SHA256 -LiteralPath .\computacional\SHA256SUMS).Hash -ne '5b92877deb810dcd38e6a40d15a30757268d35ea4f527844ca575450eb7fef1a') { throw 'Manifesto computacional divergente' }
~~~

Use a mesma sessão do PowerShell para os próximos passos. O formato de cada linha exige 64 dígitos hexadecimais minúsculos, dois espaços e um caminho relativo. A comparação do valor calculado pelo PowerShell aceita letras maiúsculas ou minúsculas.

### Prepare uma cópia descartável

Preserve a montagem como referência. O supervisor e os controles escrevem no diretório **pai** da cópia computacional. Se reconhecerem a edição integrada, recusam criar essas pastas, com retorno 2. Apenas `INTEGRIDADE` pode ser consultado ali pelo supervisor. Prepare a cópia em uma área irmã gravável.

Nos dois campos abaixo, informe **caminhos absolutos, sem aspas** mesmo que haja espaços. Use o executável de um CPython confiável. Para localizá-lo, pode-se consultar `Get-Command python.exe -All`. Se faltar a pasta do wheel, deixe o segundo campo vazio para a via parcial. Os caminhos são resolvidos antes de mudar de pasta.

~~~powershell
$basePython = Read-Host 'Executável CPython 3.12.10, caminho absoluto sem aspas'
$rodas = Read-Host 'Pasta do wheel, caminho absoluto sem aspas ou vazio para a via parcial'
if ($basePython -notmatch '^[A-Za-z]:[\\/]') { throw 'Informe uma unidade e um caminho absoluto para o CPython' }
$basePython = (Resolve-Path -LiteralPath $basePython).Path
if (-not (Test-Path -LiteralPath $basePython -PathType Leaf)) { throw 'Executável ausente' }
if ($rodas) {
    if ($rodas -notmatch '^[A-Za-z]:[\\/]') { throw 'Informe o caminho absoluto da pasta do wheel' }
    $rodas = (Resolve-Path -LiteralPath $rodas).Path
}
$montagem = (Resolve-Path -LiteralPath .).Path
$area = Join-Path (Split-Path -Parent $montagem) ('ms01-execucao-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $area | Out-Null
Copy-Item -LiteralPath (Join-Path $montagem 'computacional') -Destination $area -Recurse -Force
Set-Location -LiteralPath (Join-Path $area 'computacional')
Testar-InventarioMS01 . 42
if ((Get-FileHash -LiteralPath .\SHA256SUMS).Hash -ne (Get-FileHash -LiteralPath (Join-Path $montagem 'computacional\SHA256SUMS')).Hash) { throw 'Cópia divergente' }
~~~

Na cópia de execução, `entradas/`, `controles/`, `certificados/`, `pontuacao/` e `referencias/` mantêm os papéis especificados adiante. Os resultados ficam na área de execução, ao lado dessa cópia.

A referência de preparação é Windows 11 x64 e CPython 3.12.10. Para os ensaios intervalares, o motor requer `python-flint==0.9.0` com FLINT nativo 3.6.0, uma thread e precisões de 128 e 256 bits. V5, AC e L05 usam a biblioteca padrão, com o marcador `bits=0`. A dependência direta consta de `requirements.txt`. As bibliotecas não vêm incorporadas. As chamadas usam o executável explícito do ambiente virtual. Empregue modo isolado e UTF-8, sem otimização de asserções. Compatibilidade limpa em outras plataformas é NÃO VERIFICADO.

Crie um ambiente novo em `$area`. O pacote não acompanha o instalador nem o wheel. Para a passagem completa, use uma pasta com apenas o wheel indicado. O bloco confere o arquivo e instala sem índice ou cache. Se a instalação falhar, preserve o erro. Nunca aceite uma rodada completa sem conferir as versões.

~~~powershell
& $basePython -I -B -X utf8 -c "import sys; assert sys.version_info[:3] == (3, 12, 10); print(sys.version)"
if ($LASTEXITCODE -ne 0) { throw 'Versão do CPython' }
& $basePython -I -B -X utf8 -m venv (Join-Path $area 'venv')
if ($LASTEXITCODE -ne 0) { throw 'Criação do ambiente' }
$python = Join-Path $area 'venv\Scripts\python.exe'
if ($rodas) {
    $wheel = Join-Path $rodas 'python_flint-0.9.0-cp310-abi3-win_amd64.whl'
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $wheel).Hash -ne '8f1059536b7393e48b1444894c3b54ce1b961e4aa4a356e19217b26690f20db0') { throw 'Dependência divergente' }
    & $python -I -B -X utf8 -m pip --isolated install --no-index --no-cache-dir --only-binary=:all: --no-deps $wheel
    if ($LASTEXITCODE -ne 0) { throw 'Instalação offline' }
    & $python -I -B -X utf8 -m pip --isolated check
    if ($LASTEXITCODE -ne 0) { throw 'Dependências' }
    & $python -I -B -X utf8 -c "import flint; print(flint.__version__, flint.__FLINT_VERSION__); assert (flint.__version__, flint.__FLINT_VERSION__) == ('0.9.0','3.6.0')"
    if ($LASTEXITCODE -ne 0) { throw 'Versão do FLINT' }
}
~~~

**Via parcial sem wheel.** Com o ambiente novo e sem FLINT, execute `INTEGRIDADE`, depois apenas V5, AC e L05 nas chamadas dirigidas abaixo. A bateria da §5 também pode diagnosticar os 15 controles adversos. Espere falha no positivo de A05 e retorno global 1. Repita a integridade no fim. Registre o bloqueio dos oito ensaios intervalares. Se o wheel aparecer depois, repita a passagem completa em ambiente novo.

### Execute os ensaios

Na cópia computacional, compare o SHA-256 com o valor recebido por via independente. Prossiga somente com integridade `IDENTICO` e retorno zero. Confira `$LASTEXITCODE` após cada chamada. Guarde os comandos usados e os códigos de retorno em registro privado. Remova dados pessoais antes de encaminhar diagnósticos.

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\SHA256SUMS
& $python -I -B -X utf8 .\verificar.py INTEGRIDADE
~~~

Na passagem completa, o comando seguinte solicita **11 ensaios** em sequência. Para completar a passagem, execute depois os controles da [§5](#comparacao) e repita a verificação de integridade. Cada processo de cálculo tem limite de 180 s.

~~~powershell
& $python -I -B -X utf8 .\verificar.py TODOS
~~~

Para uma conferência dirigida, escolha uma das linhas seguintes. Cada linha é uma chamada separada. `PONTOS` inclui primeiro `F`. `FECHO` inclui primeiro `G01`.

~~~powershell
& $python -I -B -X utf8 .\verificar.py V5
& $python -I -B -X utf8 .\verificar.py AC
& $python -I -B -X utf8 .\verificar.py L05
& $python -I -B -X utf8 .\verificar.py F
& $python -I -B -X utf8 .\verificar.py PONTOS
& $python -I -B -X utf8 .\verificar.py A02
& $python -I -B -X utf8 .\verificar.py A03
& $python -I -B -X utf8 .\verificar.py A05
& $python -I -B -X utf8 .\verificar.py Q
& $python -I -B -X utf8 .\verificar.py G01
& $python -I -B -X utf8 .\verificar.py FECHO
~~~

`INTEGRIDADE` imprime o resumo do manifesto. Nas outras chamadas, cada resumo informa a pasta `resultados_…` criada ao lado da raiz computacional, o ensaio, o veredito, a primeira diferença, o tempo e o retorno. Consulte `$LASTEXITCODE` logo depois da chamada. Na pasta nova, `F.json`, por exemplo, descreve a execução e `F.resultado.json` contém o objeto científico quando produzido. Compare este último com `referencias/F.json`. O relatório com tempos e ambiente não é o padrão binário. Uma saída parcial pode existir após falha.

Para aceitar uma rodada, verifique integridade antes e depois, dependências, todos os ensaios e precisões solicitados, controles aplicáveis, `veredito` igual a `IDENTICO` e retorno 0. Leia `rodadas` e `primeira` diante de divergência. O modo individual confere seus insumos. O supervisor vincula o módulo de cálculo e os 34 JSON a uma impressão interna. A conferência externa do manifesto continua necessária para controlar o próprio supervisor. A verificação global do manifesto é um passo próprio. A identidade é relativa ao manifesto usado.

O campo `nivel` diferencia `registro` (V5 e L05), `prova_racional` (AC) e `certificado_intervalar` (os demais). Em L05 há também um cálculo binomial racional. Os arquivos de referência contêm as projeções estáveis. Em cada `CASO.json`, confira os novos campos de `rodadas[].evidencia` descritos na §4. A ausência de um valor na projeção não dispensa a asserção que o verifica antes da emissão.

<a id="exemplos"></a>
## 3. Exemplos no formato aceito

Os JSON a seguir são do recorte de trabalho. As frações estão em cadeias de caracteres. Não converter para decimais de baixa precisão. Os arquivos originais do piloto guardavam cada observação como `[z,y,raio,t]` em `obs`, além de `cal`, `controls` e `interrupt`. A extração conserva os nove tempos e valores, fixa a relação $z=t/10$ e separa o último branco. O supervisor monta a entrada de cada processo. Os exemplos não são uma interface para séries arbitrárias.

### F e a separação da verdade

Conteúdo de `entradas/F.json`, aqui indentado para leitura.

~~~json
{
  "brancos": [["0","0"],["23/10","0"]],
  "fundo": "0",
  "passo": "0",
  "raio": "1/1000000000000",
  "segundos": ["1/2","1","3/2","2","5/2","3","7/2","4","9/2"],
  "y": [
    "989329646038419/1000000000000000",
    "241434670317907/250000000000000",
    "931914339227683/1000000000000000",
    "444499715052933/500000000000000",
    "20948084948409/25000000000000",
    "779693367164347/1000000000000000",
    "3577599397547/5000000000000",
    "646868491240771/1000000000000000",
    "575451826187921/1000000000000000"
  ]
}
~~~

`F` testa as 16 propostas e a árvore fornecidas. A primeira proposta viável é a terceira de `certificados/propostas.json`, índice 2. Em decimais exatos, suas coordenadas são (1,2299999999980085 e 0,6300000000015393) e (1,9100000000002308 e 0,939999999999894). `controles/F.json` fornece o branco final. O resultado esperado em `referencias/F.json` é

~~~json
{"boxes":223,"excluidas":172,"first":2,"lower2":"2282537195412437/3125000000000000000000000000000","sep2":"10052616853597001/18014398509481984","upper2":"539283349337/1152921504606846976","valid":[2,7,10,15]}
~~~

Os campos com sufixo `2` são **quadrados**. `lower2` usa as testemunhas, `upper2` limita o conjunto e `sep2` limita por baixo a separação. A saída histórica `state=conclusivo` segue desses testes e da triagem. Não faz parte das chaves do JSON de comparação acima.

Em `PONTOS`, só depois de aprovada F, o ponto selecionado da própria rodada é confrontado com `pontuacao/F.json`. Confiram-se os dois pareamentos. O resultado esperado de `referencias/PONTOS.json` é

~~~json
{"erro2":"316775837/50000000000000000000000000000000"}
~~~

A raiz é o erro observado, cerca de $2{,}51705\times10^{-12}$. A verdade é conhecida retrospectivamente no material de desenvolvimento. A separação é de fluxo de dados. Não se mede cegamento de um participante com acesso ao pacote inteiro.

<a id="casco"></a>
### Como conferir o teto de F a partir do casco

O certificado histórico 07B, memória técnica §E, e `certificados/arvore_F.json` dão os intervalos abaixo na ordem das coordenadas do representante sobrevivente.

| Canal | Taxa | Capacidade |
|---|---|---|
| 1 | [2519/2048, 20153/16384] | [42256489/67108864, 676835253/1073741824] |
| 2 | [31293/16384, 15647/8192] | [1009045661/1073741824, 504780639/536870912] |

Some os quadrados das larguras de taxa e capacidade em cada linha. Tome o maior para `upper2`. Para `sep2` some os quadrados das lacunas entre as taxas e entre as capacidades. Para justificar o uso do casco, confira as 36 raízes, todos os filhos possíveis módulo troca, as bordas fechadas e o representante final (3768, 14909) no nível 11. Os descartes históricos se repartem em 131 por determinantes ou combinações, 32 pela segunda base e 9 pelo produto. Remover ou duplicar um nó deve invalidar o teste.

### U, Q e o corte da previsão

Em `entradas/U.json`, o fundo é `"1/10"`, o passo é `"0"` e o raio é `"10000000001/1000000000000000"`. A última leitura é `"33772667566247/50000000000000"` em `"9/2"` s. A correção do fundo dá 0,57545335132494. As últimas quatro leituras corrigidas, com pesos $(-11,48,-88,176)/125$, dão 0,560995729044445608. As últimas cinco com pesos $(44,-231,504,-616,924)/625$ dão aproximadamente 0,5610169869049255.

`G01` recalcula os limites de resto de graus 3 e 4 e faz o controle adicional da cúbica. `FECHO` usa os restos aprovados na chamada e os dados de U. Para cada grau, some o intervalo do resto à estimativa e amplie cada lado por $\|w\|_1(10^{-5}+10^{-15})$, com normas 2,584 e 3,7104. Intersecte. Com o resto exportado, o piso do grau quatro é 0,5609541643128317888. O valor de 0,56095416431284 depende do limite interno de maior precisão. O teto da cúbica no registro histórico é no máximo 0,56104084840208. Arredonde para fora e compare com `referencias/FECHO.json`.

~~~json
{"intervalo":["0.56095416","0.56104085"],"piso":">0.000008597776685","previsao":"0.560997505","raio":"0.000043345"}
~~~

`piso` decorre do par 3/14, examinado depois da construção da faixa. Não se usa a verdade ou o sinal futuro como preditor. `controles/U.json` contém `{"branco":["23/5","1/10"]}`. O supervisor confere a integridade dos insumos e considera esse controle para liberação após o cálculo. A disponibilidade física do branco começa em 4,60 s.

Em `entradas/Q.json` o passo é `"1/100000"` e o raio é `"1/200000"`. Divida cada `y` pelo passo para obter os nove inteiros da [nota §5.2](NOTA_CIENTIFICA.md#aquisicao). O terceiro branco fica em `controles/Q.json`. As propostas retrospectivas de `certificados/cinco.json` estão nas chaves `10`, `A`, `B`, `6` e `G`, na ordem **dos sinais** usada para as colunas de códigos. O resultado esperado de `referencias/Q.json` é

~~~json
{"adaptativas":3,"codigos":{"32":[66822,66822,66823,66823,66823],"40":[66641,66642,66642,66642,66642],"44":[66551,66551,66551,66552,66552],"60":[66190,66190,66190,66190,66191]},"fixas":4,"folhas":5,"pares":10,"refutado":true}
~~~

`refutado` marca a colisão de 6/G nas duas datas de 4,527 e 4,600 s. As cinco folhas são a suficiência **finita**. A necessidade global usa ainda a ordem contínua e a amplitude estritamente menor que um passo. O verificador exige interior estrito para os códigos pontuais dessas testemunhas. Para o problema geral, o empate vai ao par. A colisão de 6/G′ nas quatro datas da §5.3 é uma verificação adicional registrada em `G_linha`.

<a id="ensaios"></a>
## 4. O que os ensaios cobrem

### Como ler os pulsos, pesos e árvores

Na prosa, o primeiro pulso é 1. No código, o índice inicial é 0. As bases de F (2, 6, 9) e (1, 4, 8) correspondem a `(1,5,8)` e `(0,3,7)`. Essa mudança de índice vale para pulsos. As propostas já usam números a partir de zero.

Em `read_tree`, cada raiz tem seu fluxo em pré-ordem. Um inteiro de 0 a 3 indica a coordenada a dividir na caixa de um candidato. Na árvore conjunta, de 0 a 7, o segundo grupo de quatro descreve o outro candidato. Após o eixo vêm os dois filhos, metade inferior seguida da superior. O leitor exige o consumo integral do fluxo.

| Marcador | Conteúdo | Teste |
|---|---|---|
| `-2` | Nove pesos inteiros de soma zero, ou dois grupos desses pesos na árvore conjunta | O limite inferior ponderado exclui a caixa com folga estritamente positiva. |
| `-1` | Folha curta, somente na conjunta | O teto da distância calculado pelas faces da caixa fica dentro da tolerância. |

Para entender `controls`, tome $p(t)=a+bt+ct^2$ e $u=(t+1)/2$. Expandindo $(1-u)^2(a-b+c)+2u(1-u)(a-c)+u^2(a+b+c)$ obtemos $p(2u-1)$. Assim, o controle central é $a-c$ e a implementação usa o fator $2t^2-1$ nos três índices $t=-1,0,1$ para formar os coeficientes de controle. O cálculo inclui ainda uma envoltória do resto. A prova de cobertura depende de visitar os dois filhos em cada divisão.

Cada caso usa `verificar.py`, `calcular.py`, o manifesto e `referencias/<caso>.json`. Na coluna de insumos, nomes simples são arquivos `.json` de `certificados/`. Entradas e controles com a mesma letra pertencem a pastas distintas. Os alvos são valores esperados, sujeitos à aceitação do ensaio.

**Como interpretar a comparação.** As datas, os controles, as propostas de solução e as árvores entram como dados. A aceitação depende da conferência especificada em cada caso. `IDENTICO` compara a projeção registrada de cada ensaio. Em V5 e L05 os registros não substituem as fontes nem o processo que os gerou. F informa índices e limites. A pontuação da coordenada selecionada é conferida separadamente em PONTOS. Uma igualdade isolada de F não autentica a lista de propostas. Confira também os manifestos e as dependências.

| Caso | Insumos ou dependência | Comparação esperada e limite |
|---|---|---|
| V5 | `sinais` | Registro de 24 blocos, 307 células, 23 modificadas, 20 sistemas mistos, 709 móveis, 3.163 margens e teste de cinco. A releitura depende dos sinais gravados. Não produz as integrações da v5, a prova C1 ou os resultados de todas as subjanelas. |
| AC | Constantes no programa | Prova racional de A/C e controle A/B. Máximo 4/83121, metade 2/83121, piso 277/5000 e distância A/B de 51/1000. O argumento para políticas está na nota §5.1. |
| L05 | `piloto` | Registros de 16 linhas de séries incluindo F anterior, 176 propostas e 8 rejeições. Verifica as uniões, os desfechos individuais, a cobertura registrada em seis das sete séries e os índices 3 e 0 em U. Ver `painel` e `campos_painel`. Não regenera os ajustes. |
| F | Entrada e controle F, `propostas` e `arvore_F` | Viabilidade, topologia, exclusões e casco da §3. Sem acesso à verdade no cálculo de F. |
| PONTOS | F aprovado, entrada F e `pontuacao/F.json` | Confere a pertinência de R e o erro quadrático do ponto da rodada. |
| A02 | Entrada e controle U, `centros`, `R`, `laterais` e `par_U` | Regenera duas coberturas com propostas fixadas. Histórico sob hipótese constante vazio, 253 caixas. Família constante de R, 274 caixas e duas sobreviventes finais. D < 0,002816 contra D > 0,12923985 sob ajuste livre. Ver `laterais_J` e `par_U_J` para as inclusões contínuas, com partição de Taylor própria. |
| A03 | `R`, `centros`, `misto`, `corte_R`, `corte_P`, `corte_conjunto` | Árvores R e P com 232 e 202 nós. Conjunta com 7.611 nós, 2.945 exclusões e 862 folhas curtas. Geração constante com garantia até 0,0265 e contraexemplo a 0,027. Geração mista com garantia até 0,0257 e contraexemplo a 0,02618. `mu_min` limita a fração mínima de geração por R no vetor misto entre 0,02617313 e 0,02617314. |
| A05 | Entrada e controle U, `R`, `u`, `corte_U` e `corte_V` | U com 148 nós e 109 exclusões, V com 7 e 4, respectivamente. Refino em 12 caixas, 27 resíduos e contato de R nos pulsos 7 e 8. Ver §5. A verificação dessas árvores não executa todos os cortes históricos de A03 ou A04. |
| Q | Entrada e controle Q, `cinco` | 45 códigos passados, dez pares, ordem e amplitude no contínuo, cortes e cinco folhas. O argumento por blocos e os raios livres estão na nota §5. Ver `centros`, `G_linha`, `segmento_G` e `diagonal`. Ficam fora a exclusão global por Bernstein de 07E e as agendas modificadas de 09A. |
| G01 | Modelo no programa | Taylor para graus 3 e 4. Controle cúbico adicional com 32 subdivisões e 65.536 coeficientes, usando o mesmo inversor nessa implementação. Erro uniforme da cúbica < 0,000048684. |
| FECHO | G01 aprovado, entrada e controle U, `par_U` | Interseção, centro, raio e piso da §3. O teste deve rejeitar extremos invertidos ou controle insuficiente. A faixa vale só no instante-alvo de U. |

**Limites adicionais.** A derivação de A03 para as frações entre pontos testados usa a monotonicidade provada na nota. Os centros H/C e a cronologia de A04B não são saídas desse ensaio. O teste numérico de Q precisa ser lido com a prova de necessidade. A extração de dados experimentais, o levantamento bibliográfico e o teste de uma máquina real ficam fora das chamadas. Para todos os demais IDs, vale a prova impressa ou a condição documental da linha correspondente da [nota §8](NOTA_CIENTIFICA.md#quadro).


**Limites por ID.** Use a última coluna da [nota §8](NOTA_CIENTIFICA.md#quadro). Em especial, V5 não recalcula a base, L05 não regenera as séries, A05 cobre apenas os cortes usados em 0,355 de A03-05, e Q verifica o afastamento da diagonal sem calcular o ganho da v5. Os registros experimentais e bibliográficos são documentais.

<a id="comparacao"></a>
## 5. Como ler a comparação e o caso A05

Na raiz computacional íntegra, o teste dos controles de A05 tem chamada própria.

~~~powershell
& $python -I -B -X utf8 .\controles.py
& $python -I -B -X utf8 .\verificar.py INTEGRIDADE
Testar-InventarioMS01 . 42
Testar-InventarioMS01 $montagem 48
Testar-InventarioMS01 (Join-Path $montagem 'computacional') 42
~~~

Confira o retorno de cada linha separadamente. O roteiro de controles usa cópias mínimas e cria uma pasta irmã `controles_…` com `resumo.json`. Há um controle positivo e 15 adversos. No controle `manifesto`, ambos os modos devem registrar `SHA256SUMS` na primeira divergência. O ensaio deve manter `NAO_EXECUTADO` e nenhuma rodada. A cópia íntegra deve passar. As negativas precisam falhar pela causa esperada, preservando os originais. O sucesso do conjunto de testes exige que cada `passou` seja verdadeiro, inclusive quando o retorno esperado do caso individual é diferente de zero. As falhas de processo, importação, tempo e resposta sem JSON são simuladas. As alterações de conteúdo exercitam o comparador isolado. Os testes também exigem recusa de execução otimizada e da opção de sobrescrita.

A bateria valida a referência e os insumos antes de iniciar. As mutações do comparador partem da referência íntegra. Uma falha no cálculo positivo permanece no resumo e permite executar os demais testes. O positivo exige saída nova, idêntica à referência, nas duas precisões. `FALHA_CONTROLE` identifica defeito na própria execução do teste. Esse estado sempre reprova a bateria. Confira `resumo.json` e o retorno de `controles.py` antes da consulta final de integridade. O zero da consulta final só atesta o inventário.

O programa histórico A05 v0.1 podia imprimir `OK` e terminar com zero quando a referência faltava ou divergia. A opção histórica de gravação substituía o padrão. O supervisor da versão 1.0.0 usa resultados separados e trata a comparação como obrigatória. Não use o script antigo para declarar identidade.

| Condição examinada | Veredito esperado do supervisor |
|---|---|
| Insumos íntegros, cálculo completo e resultado idêntico | `IDENTICO`, retorno 0 |
| Falta o padrão do caso | `REFERENCIA_AUSENTE` |
| Falta um insumo obrigatório do caso, por exemplo `corte_V.json` | `ENTRADA_AUSENTE` |
| Arquivo obrigatório alterado contra o manifesto confiável | `INTEGRIDADE_FALHOU` |
| Mesmo objeto JSON, bytes de apresentação diferentes no teste do comparador | `DIFERENCA_TEXTUAL` |
| Fração, tipo, campo ou conteúdo científico divergente no teste do comparador | `DIVERGENCIA_CIENTIFICA` |
| Exceção, processo incompleto ou tempo excedido | `ERRO_EXECUCAO` ou falha de execução sem relatório completo |

Só a primeira linha passa na política estrita. Diferenciar uma mudança nos bytes do **padrão**, detectável na integridade, de injetar uma divergência na **saída** para testar o comparador. Comparam-se objetos e tipos, sem tolerância genérica. O motor testa inclusões e desigualdades antes de emitir o objeto. Igualdade de JSON isolada não demonstra as desigualdades. Os controles negativos pertencem a cópias separadas e a testes do comparador. Jamais substituir a referência para conseguir aprovação.

Em `referencias/A05.json`, `lambda_` é `"71/200"` e `D2` é `"457/200000"`. O campo `intervalos` dá os limites seguintes em U. `D2` denota uma cota superior para o quadrado do diâmetro, obtida pela largura do casco.

~~~json
{
  "D": ["2149/100000000000","289/10000000000"],
  "R": ["281060116728289/100000000000000000000","28106011672829/10000000000000000000"],
  "vazio": ["5255610299/250000000000000000","429/20000000000"]
}
~~~

A ordem é a dos ínfimos para vazio, conjunto existente com diâmetro acima de 0,05 e readmissão de R. `folga` vale `"1/25000000000"` U entre o teto do primeiro e o piso do segundo. A comparação mantém as direções e o contato descritos na nota §4.5. O verificador não encontra os dois primeiros ínfimos exatos.

## 6. O que depende do acervo anterior

A documentação distingue os executáveis da versão 1.0.0 dos procedimentos históricos. A v5 usou como referência CPython 3.12.10, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0 e python-flint 0.9.0. L05.3 e a preparação das propostas de A02/A03 registram NumPy 2.5.5 e SciPy 1.18.1 com CPython 3.12.10 e python-flint 0.9.0. Esses conjuntos pertencem a ambientes distintos. Instalar os dois pares NumPy/SciPy juntos não reproduz as versões históricas.

* O controle de registros do suplemento v5 é diferente da produção das 202 tarefas de sinais. A origem dos sinais inclui determinantes de Hermite, Wronskianos e verificações intervalares. O recorte deixa a geração dessas inclusões como dependência herdada.
* L05.3 tinha sorteios, busca numérica, pontuação e selos próprios. A reconstrução integral depende de versões históricas de textos de controle, programas específicos de Windows e nomes lógicos. O comparador histórico podia apenas imprimir uma lista de diferenças. O resultado só era aceitável com lista vazia.
* A02 continha caminhos absolutos. A03 e 07F dependiam de nomes e selos específicos. O recorte usa dados racionais e árvores derivadas. O controle de dez fontes de 09A também dependia da versão e do caminho lógico dos documentos. O material interno correspondente fica fora da distribuição. Um resumo de integridade não reconstitui os bytes omitidos.
* G01 originalmente lia saídas em posições fixas. Confrontar esses registros históricos não equivale a aplicar o fecho a uma rodada nova. No fluxo de trabalho, `FECHO` exige a saída aprovada de `G01` da mesma chamada.

Como referência de custo de desenvolvimento, em F o ajuste e a conferência direta levaram 1,515 e 0,354 s. As certificações levaram 0,580 e 1,173 s sem o preparo comum. L05.2 reutilizou o ajuste. Esses tempos não são cumulativos entre versões nem uma previsão de custo no computador do leitor. O registro de cada nova rodada precisa incluir versão, manifesto, plataforma, comando, precisão, duração, retorno e primeira divergência.

[Voltar à nota](NOTA_CIENTIFICA.md) · [Entender as limitações](ERRATAS_E_LIMITES.md)
