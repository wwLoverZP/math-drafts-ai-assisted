# Erratas e limites da expansão do MS01

**Registro editorial · v1.0.0** · [Início](README.md) · [Nota científica](NOTA_CIENTIFICA.md) · [Reprodução](REPRODUCAO.md)

Este registro identifica a formulação que deve ser usada, a razão da mudança e o alcance preservado. Os resultados são de desenvolvimento sintético. Os IDs remetem ao [quadro científico](NOTA_CIENTIFICA.md#quadro). As correções de leitura preservam o registro das tentativas anteriores.

## 1. BC02 e a diferença entre duas decisões

**BC02-01/02 · BC02 v1.0, §4, exemplo A/B e última frase do exemplo.** O par com distância 0,051 e banda $10^{-4}$ impede uma conclusão a $\tau=0{,}05$ pelo critério de diâmetro. A coincidência é admissível. A frase sobre impossibilidade de recuperação uniforme só vale aqui com esse critério. As capacidades intermediárias $0{,}75\pm0{,}0255$, ambas de taxa 1, ficam a 0,0255 dos extremos. Isso resolve o par como problema pontual. A viabilidade de um centro para todo o conjunto exigiria prova adicional.

Para dois mundos indistinguíveis, o pior erro de qualquer ponto é pelo menos metade da distância. A igualdade em $2\tau$ ainda permite contato. Usar [A/C, d = 0,1108](NOTA_CIENTIFICA.md#ac) para o impedimento estrito. Para o conjunto inteiro, mesmo a ausência de pares acima de $2\tau$ pode deixar vazia a interseção das bolas. A [§5 da nota](NOTA_CIENTIFICA.md#aquisicao) dá o contraexemplo geométrico.

**Valores de fronteira.** Um teto provado $D_U=\tau$ com testemunha e controles válidos permite concluir. Um piso $D_L=\tau$ sozinho não decide. A igualdade foi testada na função decisória. A ausência de um certificado de separação pode significar coincidência viável ou uma questão em aberto. Distinguir as duas situações.

<a id="piloto"></a>
## 2. Piloto, diagnósticos e planejamento

**L05.3 · L05-01 a L05-06.** Foram planejadas, iniciadas e encerradas sete séries principais, uma por cenário, com R reutilizada. Os oito registros são recuperação correta, recuperação incorreta, inconclusão justificada, recusa, vazio, falha de cálculo, instabilidade e ausência de certificado indispensável. Os indicadores podem se sobrepor. Uma tentativa entra **uma vez** em cada união que se aplique.

* A conta literal BC01 reúne vazio provado e mudança de decisão ao dobrar a precisão.
* A conta ampliada BC02 acrescenta falha de cálculo e ausência de certificado indispensável.
* Preservar no denominador todas as tentativas planejadas, inclusive recusas e interrupções. Uma inconclusão estável e uma recusa instrumental são insucessos sem falha técnica. Cobertura operacional exige provar a pertinência da verdade para alguma calibração comum admissível.

| Série principal | Correta | Incorreta | Inconclusão | Recusa | Vazio | Falha de cálculo | Instabilidade | Falta de certificado | Cobertura | BC01 | BC02 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| G | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| B | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| L | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| U | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| Q | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1/1 | 0/1 | 0/1 |
| E | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0/1 | 0/1 | 0/1 |

A fonte é L05.3, `tabelas/contagens.csv`, cabeçalho e linhas 3 e 12–17. Em G, o desvio do primeiro pulso foi cerca de $5{,}094\times10^{-16}$ U, acima de meia unidade na 15ª casa e dentro do raio $10^{-15}$ U. Manter o arredondamento e o raio originais. G, B e L isolam intervenções distintas. A repetição das decisões e a reconferência pontual de 07B não completam uma auditoria alternativa da cobertura global dessas três árvores.

**Cobertura da verdade.** O CSV de desenvolvimento contém 26 campos. Na RC1, o extrato `piloto.json` omitia `cobertura`. A RC2 o inclui como 17º campo de `contagens`. L05 confronta os registros individuais das sete séries, inclusive os desfechos e as uniões. Um 1 significa que a pontuação posterior registrou pertinência nas duas precisões. Em E houve recusa por pulsos antes do ajuste. Seu 0 no denominador operacional indica ausência de confirmação, sem prova de que R esteja fora do conjunto. Reproduzir o registro difere de recalcular a pertinência ou auditar globalmente as árvores.

| Diagnóstico ou versão anterior | Registro que se conserva | BC01 | BC02 |
|---|---|---:|---:|
| FR | Repete F. A identidade dos dados permite herdar a prova. | 0 | 0 |
| FT | Mesmos centros com raio digital $10^{-15}$. Por inclusão, $D(FT)\le D(F)$. | 0 | 0 |
| AC | Inconclusão. Propostas 4 e 8 dão $D>0{,}17854$. A/C também são viáveis. | 0 | 0 |
| S6 | Limite de 1.024 caixas vivas excedido após 4.326 testes. Pertinência demonstrada, teto local insuficiente. | 0 | 1 |
| T5 | Recusa por cinco pulsos. | 0 | 0 |
| X6 | Seis tempos distintos, bandas incompatíveis num mesmo pulso. Único vazio. | 1 | 1 |
| INT | Interrupção deliberada, sem conclusão de pertinência. Zero operacional. | 0 | 1 |
| SEM | Recusa por falta de gatilho. | 0 | 0 |
| F em L05.2 | Pertinência demonstrada, profundidade esgotada. | 0 | 1 |

Os oito diagnósticos da versão L05.3 e a tentativa F de L05.2 ficam fora das contagens principais. Em AC e S6, falsa separação 0/1 em cada coincidência. O prefixo local `c1` designa a tentativa antiga de F. O certificado C1 da v5 §6 é outra prova, da qual depende o teto externo de S6. P01 e demais ensaios anteriores têm outros insumos e ficam separados.

**Oito rejeições rápidas.** Em `discrepancias.csv`, linhas 2–9, as propostas FT 10 e 15, G 8 e 9, B 8 e 15, L 9 e 15 passaram no teste rápido. Nas duas precisões os limites inferiores do resíduo excederam $10^{-15}$. Nenhuma foi devolvida. São oito propostas. A unidade de contagem do piloto continua sendo a série.

**BC02-03/04 · Metas provisórias.** O planejamento propõe sucesso ≥ 80%, cobertura ≥ 93%, falsa separação ≤ 5% em coincidência e falha ≤ 1%. A calibração nominal $\rho=0{,}95^{1/14}$ dá 95% conjuntos antes de seleção apenas para nove erros e cinco desvios uniformes independentes não degenerados, cada um retido na fração central $\rho$ do suporte. O piloto usa bandas determinísticas.

Com nove tempos distintos e perdas independentes de 20%, exigir seis tempos úteis dá, mesmo antes das outras recusas,

$$
\Pr(\text{ao menos seis retidos})=\sum_{j=0}^3\binom9j(0{,}2)^j(0{,}8)^{9-j}=0{,}914358272.
$$

O teto de 91,4358272% contradiz a meta de 93% nesse cenário. Repetições podem reduzir o teto. As metas seguem provisórias. Uma comparação futura requer população, cenários elegíveis e critérios fixados antes dos resultados, grades pareadas nas mesmas verdades, calibrações e inovações, nove aquisições totais inclusive perdas, discordâncias pareadas e intervalos simultâneos. Não há taxa populacional, poder, efeito causal da grade nem economia demonstrados.

<a id="velocidade"></a>
## 3. T06 e 07C, correção da velocidade

**II-T06-01 e II-07C-01 · T06, PROVA §3, argumento auxiliar de malha uniforme, e derivação preliminar 07C.** Retirar $x'\le2x^{2/5}$ e $1/g(x)\le x^{0{,}4}$. O sinal do expoente após extrair a potência foi decisivo. Para $x=X(az)$, o índice 3 de U tem $a=1{,}929824426701299$ e passa por $x=1/4$. Nesse ponto a razão $x'/x^{2/5}=a\,3^{1/10}$ excede 2.

A forma correta é $x'=a\exp(\phi(x))$, $\phi=\log(1/g)$. No intervalo certificado $0{,}001<x<0{,}45$, vale $0<x\phi'(x)<0{,}46$ e o fator exponencial após extrair $x^{2/5}$ é menor que $\exp(3/20)<7/6$. Para U 3/14 e Q 1/10/14, $a<1{,}93$ permite usar 2,26. Para a caixa inteira, com $a\le2$, 07C divide o argumento.

| Trecho | Cota de velocidade | Cota usada em $x''=(x')^2\phi'(x)$ |
|---|---|---|
| $x\le0{,}01$ | $x'<2{,}05x^{2/5}$ | $x\phi'<0{,}42$ e $x^{-1/5}<4$, logo $x''<2{,}05^2\cdot0{,}42\cdot4<9{,}6$ |
| $x\ge0{,}01$ | $x'<(7/3)x^{2/5}$ | $x^{-1/5}<3$, logo $x''<(7/3)^2\cdot0{,}46\cdot3<9{,}6$ |

No produto, os termos puros da segunda derivada somam mais de −19,2 e o misto está entre 0 e 8, pois $g\ge1$ e $a\le2$. Para a diferença de dois produtos, $|C''|<28$ em derivadas por $z$. O resto de interpolação de $n$ subintervalos é limitado por $28(0{,}42/n)^2/8$. Com os tetos nodais registrados, 512 partes dão contraste abaixo de $1{,}955075\times10^{-5}$ U em U e 1.024 dão menos de $9{,}639782\times10^{-6}$ U na tripla Q.

A prova principal de U usa a fórmula exata e o resto local nas 55 folhas. A prova contínua da tripla em 07C usa primeiras derivadas em 280 partes. O erro corrigido afeta o argumento auxiliar. Não se altera a classificação de U nem a necessidade de mais de uma consulta na tripla.

<a id="erros"></a>
## 4. Confiabilidade e robustez

| IDs | Limitação e consequência |
|---|---|
| A02-01/02 | A primeira cota de contraste foi insuficiente. A prova posterior usa o contraste da §4.1 da nota e a cobertura por caixas. A constância é refutada para o arquivo U, mas pode ser assumida na família gerada de forma constante. |
| A03-01 a 07 | Em 0,027 e 0,02618 basta uma história adversa em cada família. Falha em toda história constante desde 0,056 usa outro argumento. O valor mínimo de ajuste não estima a lei do erro. O orçamento histórico mencionava 24 níveis. A implementação limitou por eixo, com até 8 por eixo e caminho de 48 divisões totais na conjunta. Excede 24 se a leitura for de profundidade binária total. |
| A04-01/02 e A04B | Em 0,3529 a pergunta binária fixa o conjunto anterior. Um viés admitido no ajuste não equivale ao viés medido do gerador. O branco tardio tampouco separa os dois passados livres. A existência física da referência requerida em 4,55 s permanece em aberto. |
| A05-01 a 04 | Em 0,355 variam as leituras de U. As bolas inferiores fechadas excluem os respectivos eventos, mesmo que um ínfimo coincida com a sua cota inferior. Não se localizou o primeiro vazio nem o primeiro excesso de diâmetro com exatidão. A entrada de R tem contato demonstrado. Variação dos geradores, horários ou controles exigiria outra análise. |
| A05-05 | O programa histórico v0.1 pode chegar a `OK` sem referência ou depois de detectar divergência. A [comparação da edição de trabalho](REPRODUCAO.md#comparacao) requer diagnósticos separados. Preserva-se a repetição idêntica histórica no seu escopo. |

## 5. Aquisição, previsão e transferência

* **II-07C-02 a II-07E-02.** O calendário que serve aos 16 falha ao acrescentar G. A questão então aberta sobre outros calendários com duas consultas foi resolvida pelas cinco testemunhas. A busca inicial entre 17 pontos não produziu cinco mutuamente afastados. Bastou ordenar os sinais e separar vizinhos. As primeiras 128 células foram insuficientes para a alegação de decréscimo da amplitude. A prova posterior mostra crescimento e refina o contraste 6 menos B. Manter separadas suficiência nas cinco e necessidade global.
* **II-09A.** A tentativa parcial de cálculo com a permutação incorreta de 6 não sustenta as cotas. Usar os dois pareamentos dos registros completos. As contas de cortes robustos herdam inclusões de 06B. As taxas assintóticas supõem malha paga e passo fixo. Q confere o afastamento em uma nova partição de 64 faixas. As tabelas históricas de 21 faixas permanecem externas. Coincidência exige os dois pares completos iguais.
* **III-G01.** A malha inicial de 16 subdivisões por taxa não fechou o controle alternativo. A malha com 32 o fechou. A faixa mais estreita depende também do grau quatro e dos dados de U. A leitura tardia é controle de liberação. Recalcular a derivada, o platô ou o tempo de cruzamento requer especificar outro alvo.
* **III-D1 e III-D10.** O levantamento documental não mede latência nem valida uma aplicação. O evento a 653 s no aço 3 difere do evento a 630 s. A [comparação com o aço 1 e as referências de origem](NOTA_CIENTIFICA.md#perspectivas) delimitam a conclusão. Acesso a Guo parcial, redistribuição MAP NÃO VERIFICADO. Sem arquivos de terceiros nesta documentação.
* **BIB08 e BIB08B.** A atualização do registro de Niu, Shen e Yong inclui o texto consultado após a leitura inicial. Para Gottschling et al., o Teorema 3.4 da v2 corresponde ao 3.1 publicado. As demais limitações de acesso estão na §7.2 da nota. Ausência de precedente integral num recorte não comprova prioridade.

## 6. Precisão do limite de previsão e estado da edição

Para U, o extremo inferior calculado a partir do resto exportado de grau quatro, `−0,00002571859209`, é `0,5609541643128317888`. O limite interno, mais apertado, permite `0,56095416431284`. A diferença entre as projeções não altera a faixa conservadora **[0,56095416 a 0,56104085]**, o centro nem o raio indicados na nota. A reconstrução deve usar a precisão dos insumos que efetivamente acompanha.

A montagem 0.1 e a RC1 pertencem ao histórico. A [reprodução](REPRODUCAO.md) identifica o componente herdado da RC4. A RC2 e a RC3 usavam a mesma versão anterior. O fechamento da seleção distribuível, a revisão humana especializada e o canal público de correções estão pendentes. Para localizar uma divergência, registrar a versão, o ID, a premissa que falhou, o trecho ou arquivo, o valor observado e a consequência para os resultados dependentes. A publicação exige identificar os arquivos aprovados e conferir as partes afetadas pelas mudanças.

<a id="centros-rc2"></a>
## 7. Mudanças da RC1 para a RC2

* **A04B-02.** O vão entre bandas não está disponível inteiro de cada lado do limiar. A [§4.6 da nota](NOTA_CIENTIFICA.md#confiabilidade) explicita as duas folgas.
* **II-07D-02 e II-07E.** Em RC1 o primeiro centro livre de `acquisition` combinava o primeiro canal do ponto médio alinhado de $B_Q$ e 6 com o segundo canal do ponto médio de 6 e G. O centro ainda atingia o raio ótimo da tripla. A RC2 constrói os dois pontos médios completos a partir dos pares racionais, verifica os raios, a falha nos códigos e o raio do centro anterior. A prova de exclusão de **todos** os centros viáveis nas bolas de 07E continua externa.
* **II-09A-04/05.** A [§5.5](NOTA_CIENTIFICA.md#aquisicao) explicita o fator uniforme do ganho e a regularidade fora da diagonal. O ensaio Q testa as células fechadas e ampliadas, os extremos do segmento de G e a colisão de 6 com G′. Essas verificações não substituem os certificados de sinais de S4.
* **A02, A03 e A05.** A02 verifica no contínuo os contrastes das duas laterais e de U 3/14. A03 delimita a fração geradora mínima do vetor misto. Em A05, `D2` é o quadrado da largura do casco que limita o diâmetro por cima. A realização da igualdade por soluções não foi demonstrada.
* **Instrumentação e leitura.** A nota distingue amostragem direta e extrapolação da reta anterior ao início, preferência numérica e ordem de devolução, distância adjacente e estatística de ordem. O quadro separa a natureza de cada alegação do que se pode executar.
* **Supervisor.** A rejeição de manifesto inválido já ocorria na RC1. A RC2 identifica `SHA256SUMS` como primeira divergência e registra cálculo não iniciado. O controle testa esse diagnóstico no ensaio e no modo de integridade. `IDENTICO` compara os bytes da projeção após as verificações próprias de cada caso. Os novos detalhes ficam em `rodadas[].evidencia`. As onze referências foram preservadas.

<a id="edicao-rc3"></a>
## 8. Revisão editorial da RC3

* **Precisão e cobertura.** A nota §2 distingue os três critérios de decisão. A tabela da §4.2 e os registros A03-02/03 identificam o gerador R. A §5 explicita a janela e o alcance das obstruções e das margens. A garantia de F continua em $D<0{,}000684$ sob as premissas do ensaio.
* **Leitura das evidências.** O guia §4 explicita índices, árvores e pesos do verificador. A nota §7.1 distingue os registros originais de Guo e as duas colunas derivadas. O alcance da consulta aos dados permanece parcial.
* **Instalação.** A receita offline solicita um caminho de CPython e confere o hash da dependência de referência. O componente preservado da RC2 inclui uma verificação contínua própria para U 3/14. A reconstrução das 55 folhas históricas continua fora do ensaio. As rotas de previsão da distribuição compartilham o inversor numérico.

<a id="edicao-rc4"></a>
## 9. Revisão da RC4 após as avaliações da RC3

**O que se pôde repetir.** Em ambiente Windows com a dependência local, a avaliação de reprodução da RC3 obteve os 11 resultados de referência em 19 rodadas e os desfechos previstos dos 16 controles. Outra avaliação, sem a dependência, documentou V5, AC e L05 e uma falha de importação em F. Seu cálculo alternativo foi útil como confronto parcial. O roteiro alternativo de Taylor com oito subdivisões por taxa falhou em G01 e a versão com 16 passou. A implementação distribuída continua usando oito em Taylor e 32 no controle de Hermite–Bernstein. As três contagens pertencem a testes distintos.

**Limites científicos.** Permanecem os 66 enunciados do quadro. A §1.2 da nota identifica as premissas herdadas da v5. A §3 distingue os tetos registrados de G, B e L de uma cobertura recalculada e preserva a tentativa inconclusiva em S6. Os cortes percentuais da §4.2 valem para histórias de R. A §4.6 contextualiza a pequena margem do limiar. Na §5, o piso por realização e a ordem temporal das consultas restringem as conclusões. A §6 explica qual benefício teria de ser demonstrado para agir antes da medição.

**O que mudou no programa.** A interface `MS01-local-1.2.0` conserva os cálculos de `calcular.py`, os 34 JSON e o esquema dos diagnósticos dos ensaios. O supervisor verifica a lista dos 42 alvos computacionais. Os programas recusam criar resultados na raiz integrada. O [guia](REPRODUCAO.md#comparacao) explica como interpretar o teste positivo e as 15 recusas mesmo se faltar FLINT. O [método](computacional/METODO.md) documenta o código de descarte 4 usado em A02. Os manifestos da RC4 são próprios desta versão.

## 10. Versão 1.0.0

A edição consolida autoria, agradecimentos, assistência de IA, escopo, citação, declarações e licenças CC BY 4.0 e MIT por componente. Mantém os 66 enunciados e a interface MS01-local-1.2.0 da RC4 com os mesmos dados, certificados e programas. As ressalvas das seções anteriores continuam aplicáveis. Para cada correção futura, registrar versão, data, enunciado, motivo, alcance e evidência de verificação.
