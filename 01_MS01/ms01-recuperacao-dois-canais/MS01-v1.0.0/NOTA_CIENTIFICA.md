# O que nove medições permitem recuperar?

**MS01 · Nota científica da expansão · v1.0.0**  
[Início](README.md) · [Verificação](REPRODUCAO.md) · [Erratas](ERRATAS_E_LIMITES.md) · [Quadro por ID](#quadro)

Uma curva observada reúne dois canais. Procuramos os pares completos de taxa e capacidade, com uma medida de incerteza e a possibilidade de nos abstermos. O caso F mostra como provar que todas as explicações estão próximas. U mostra por que isso ainda deixa uma pergunta sobre a origem dos dados. Em Q, a ordem dos sinais explica quanto se aprende com cada leitura. Por fim, voltamos a U para prever o sinal sem resolver os dois canais.

### Guia de leitura

| Pergunta | Bloco de origem | Onde conferir na v1.0.0 |
|---|---|---|
| O que uma grade ideal identifica? | v5, sinais S4, raio C1 | §1 e registros V5. As provas completas da v5 são externas. |
| Quando devolver uma solução? | A01, BC01 e BC02 | §2 e erratas. BC02 é a regra de decisão. BC01 identifica aqui a contagem literal de falhas. |
| O que o piloto realmente fez? | L05.1 a L05.3 e auditoria 07B | §3, L05, F e PONTOS |
| O que muda com a estrutura dos erros? | A02, A03 e auditoria 07F | §4, A02 e A03 |
| Quem detecta a perda de cobertura? | A04 e A04B | §§4.4 e 4.6 |
| A exclusão resiste a perturbações? | A05 | §4.5, A05 e controles do supervisor |
| Quais pares continuam indistinguíveis? | 07, T06 e revisão 07C | §5.1, AC e A02 |
| Quanto custa separar hipóteses quantizadas? | 06B, 07D, 07E e 09A | §§5.2–5.5 e Q, com limites por ID |
| O que se pode prever sem recuperar os pares? | G01 | §6, G01 e FECHO |
| O que falta para aplicar ou comparar com a literatura? | D1, D10, BIB08 e BIB08B | §7, registros documentais |

**Convenções.** U após um número é a unidade instrumental. A série U é o arquivo histórico. R é a referência sintética. “Árvore U” ou “árvore R” designa uma partição. No quadro final, a marca R significa reprodução registrada. Os pontos $A_Q,B_Q$ e G de Q são testemunhas, distintas dos cenários B e G do piloto. A testemunha G de Q tem os parâmetros de R. No arquivo `cinco.json` as chaves `A`, `B` e `G` representam $A_Q$, $B_Q$ e essa testemunha G. A variante $G'$ da §5.3 altera uma capacidade. Nesta nota $E$ é o orçamento analógico e $H$ o passo do quantizador. Ambos valem $10^{-5}$ U nas respectivas experiências. Os brancos observam o fundo do instrumento. O viés $\beta$ da amostra não é observado por eles.

<a id="base"></a>
## 1. Modelo, identificabilidade e estabilidade

### 1.1 A incógnita

Usamos *Sharp stability and finite sampling for two Li-type survival channels*, MS01 v5, manuscrito de circulação restrita, §3, (1)–(5). Para $0<u<1$ e expoente comum conhecido $\delta=2/5$, sejam

$$
g(u)=u^{-\delta(1-u)}(1-u)^{-\delta u},\quad I(x)=\int_0^x g(u)\,du,\quad Y=I(1),\qquad
X(y)=\begin{cases}I^{-1}(y)&0\le y<Y,\\1&y\ge Y.\end{cases}
$$

A integral é crescente e finita. A simetria do integrando dá $X(Y-y)=1-X(y)$ em $[0,Y]$. Com relógio $z$ e amplitude $q>0$ conhecidos,

$$
S_\theta(z)=\frac{m_\theta(z)}q=\prod_{j=1}^2(1-e_jX(a_jz)),\qquad
\theta=\{p_1,p_2\},\quad p_j=(a_j,e_j).
$$

A cinética individual remonta a [Li, Niebuhr, Meekisho e Atteridge (1998), eqs. 12–15](https://doi.org/10.1007/s11663-998-0101-3). A transcrição disponível da equação 13 de Li é ambígua. A forma integral aparece em [Collins, Piemonte, Taylor, Fellowes e Pickering (2023), §2.1, eq. 2](https://doi.org/10.3390/met13071168). Multiplicar as frações remanescentes é uma hipótese do MS01. Os canais não recebem nomes de fases físicas.

Cada $p_j$ pertence a $K=[a_-,a_+]\times[e_-,1]$, com $0<a_-<a_+$ e $0<e_-<1$. Chamaremos de **base geral** esse domínio com uma janela compacta $J=[z_-,z_+]$ tal que $0<z_-<z_+<Y/a_+$. A **caixa de referência** usa $K=[1,2]\times[1/2,1]$, $J=[0{,}04,0{,}46]$ e $q=1$. Como $g\ge1$, $a_jz\le0{,}92<Y$ nessa caixa. As grandezas $a,e,z,S$ são adimensionais.

A incógnita admite multiplicidades. Na comparação com $\phi=\{p'_1,p'_2\}$, permutar só as capacidades alteraria a associação que se deseja conhecer. Medimos

$$
d(\theta,\phi)=\min_{\pi\in\mathfrak S_2}\max_{j=1,2}\|p_j-p'_{\pi(j)}\|_2,
\qquad s(\theta)=\|p_1-p_2\|_2 .
$$

Compor os pareamentos ótimos e aplicar a triangular em cada canal prova a triangular de $d$. A mesma conta dá $|s(\theta)-s(\phi)|\le2d(\theta,\phi)$. Duas taxas iguais ainda permitem capacidades diferentes.

### 1.2 Da curva inteira a uma grade

**Resultados herdados da v5, §§3–5.** A edição toma esses resultados como premissas nos argumentos que os utilizam. O ensaio V5 verifica registros de sinais. As demonstrações completas e a produção dos certificados do suplemento S4 continuam fora da montagem.

Na base geral, igualdade exata das curvas num subintervalo aberto identifica o multiconjunto. A prova do Lema 1 cancela fatores comuns, continua a identidade até a primeira saturação discrepante e usa a reflexão de $X$. Uma razão racional não constante exigiria uma expansão em potências fracionárias de $I$ incompatível com seu termo logarítmico. A fatoração restante recupera capacidades e multiplicidades. Permitir capacidade zero esconderia uma taxa.

A inversa é localmente Lipschitz fora de $p_1=p_2$ e satisfaz em todo o domínio

$$
d(\theta,\phi)\le C(K,J)\sqrt{\|S_\theta-S_\phi\|_{\infty,J}} .
$$

Fora da coincidência a diferencial tem posto quatro. Perto dela, o centro dos canais e a matriz $\xi\xi^\top$ da semidiferença $\xi=(p_1-p_2)/2$ removem a troca de sinal. A extensão analítica tem posto cinco no espaço ambiente. As configurações físicas continuam sujeitas à restrição de posto da matriz. Recuperar $\xi$ módulo sinal custa uma raiz quadrada. Compacidade e identificabilidade permitem reunir as estimativas locais.

A perda é inevitável. Tome uma dupla interior de taxa $a$ e capacidade $e$ e substitua as capacidades por $e+h,e-h$. O erro é $|h|$, enquanto a mudança de sinal é $-h^2X(az)^2$. Um expoente global maior que $1/2$ falharia quando $h$ tende a zero.

Para uma grade $Z$, o **ganho** $\gamma(Z)$ é o ínfimo, sobre curvas diferentes, da razão entre o máximo de $|\Delta S|$ nos nós e em $J$. Ganho positivo permite substituir a norma contínua pela amostrada dividida por $\gamma$. Se duas explicações passam nas mesmas bandas normalizadas de raio $\epsilon$, resulta $d\le C\sqrt{2\epsilon/\gamma}$. Sem valores úteis dessas constantes, isso não decide o corte do piloto.

* Na base geral, nove tempos internos distintos em um aberto denso de medida plena dão ganho positivo. A prova controla zeros de secantes normalizadas e de seus limites diferenciais, em famílias de dimensões 8, 7 e 6. Tempos arbitrários e tempos repetidos não recebem essa garantia geral.
* Na caixa de referência, **quaisquer seis tempos distintos** de $J$, inclusive extremos, bastam sob os certificados de sinais da v5. Cinco admitem um aberto de ambiguidades exatas. Na grade (0,449, 0,451, 0,453, 0,455, 0,457), uma raiz simples e um núcleo indefinido permitem aplicar o teorema da função implícita. Isso explica o mínimo genérico seis sem condenar toda quíntupla. Para a suficiência, a v5, §§5.5–5.6, representa cada diferença de curvas por uma combinação de cinco funções. Diferenças divididas acomodam taxas repetidas. Os sinais de determinantes de Hermite e Wronskianos limitam os zeros com multiplicidades a cinco numa região e quatro na outra. Seis nós distintos impedem a anulação simultânea. Normalizar os coeficientes e tomar o mínimo no domínio compacto dá ganho positivo. Os mínimos dos determinantes não são o ganho da grade.
* Nas subjanelas $[0{,}082,0{,}151]$ e $[0{,}442,0{,}460]$, os limiares respectivos são $n=5$ e $n=6$. Cada escolha de $n-1$ pontos distintos na respectiva janela admite ambiguidade. Para $n$ pontos distintos, com $P_n=\min_i\prod_{j\ne i}|z_i-z_j|$, o ganho é comparável a $P_n$ e o risco minimax sob erro limitado a $\min(1,\sqrt{\epsilon/P_n})$. Aproximar demais os tempos deteriora o ganho. As comparações dependem das provas de sinais do suplemento S4. Uma grade de seis nós pode, portanto, identificar os pares exatamente e amplificar muito o erro das leituras. O número de tempos úteis é apenas um dos critérios de triagem.
* A v5, §§4–5, trata também cada expoente fixo $0<\delta<1$ para estabilidade e nove tempos genéricos, ajustando janela e constantes. Não se estima aqui um expoente desconhecido. Os cortes numéricos seguintes mantêm $2/5$.

<a id="decisao"></a>
## 2. Do instrumento à decisão

No modelo A01 v1.0 uma leitura antes de eventual arredondamento tem a forma

$$
y_i=B(t_i)+A S_\theta(z_i)+\varepsilon_i,\quad
B(t)=b+d_B(t-t_r),\quad A=Gq>0,\quad z_i=c\max(0,t_i-t_0).
$$

Reescalas recíprocas conservam $Gq$ e $ca_j$. Para $t\le t_0$, a leitura sem erro vale $b+A+d_B(t-t_r)$. Ela dá diretamente $b+A$ quando se amostra $t=t_r\le t_0$, ou em qualquer ponto do pré-início se $d_B=0$. Com deriva conhecida desconta-se o termo linear. Com duas leituras exatas distintas antes do início, a inclinação é o quociente das diferenças e a reta pode ser avaliada em $t_r$, mesmo fora desse trecho. Essa extrapolação não representa a leitura física após o início. Com erro, é preciso propagar as bandas. O platô normalizado $(1-e_1)(1-e_2)$ pode ser positivo. Portanto precisamos de gatilho, escala, branco e amplitude independentes para usar a normalização proposta. Uma deriva arbitrária poderia absorver a diferença entre sinais.

**Convenções do piloto L05.3.** A grade T usa $t_i=i/2$ s e $z_i=i/20$, $i=1,\ldots,9$, com $c=0{,}1$ s⁻¹ e $t_0=t_r=0$. Em escala instrumental, salvo intervenção indicada, $b=0{,}1$ U, $A=1$ U, deriva nula, faixa aberta de 0 a 1,2 U e brancos em 0, 2,30 e 4,60 s. U é a unidade instrumental e também o nome de uma série. Nos controles normalizados o fundo é zero. Pulso 1 é o primeiro tempo. Índices de propostas começam em zero.

**Quantificadores.** Seja $V(y)$ o conjunto de configurações para as quais existe uma calibração admissível comum a todas as leituras retidas, com erros simultaneamente permitidos. A calibração testemunha pode variar entre explicações. O protocolo BC02 usa a letra F para esse conjunto. Aqui reservamos F para o exemplo favorável. Para $V\ne\varnothing$, sejam $D=\sup_{\theta,\phi\in V}d(\theta,\phi)$ e $s_{\min}=\inf_{\theta\in V}s(\theta)$.

| Evidência na ordem de decisão de BC02 v1.0, §§3–5, com errata | Registro |
|---|---|
| Controles insuficientes ou menos de seis tempos úteis distintos entre nove aquisições | Recusa instrumental antes do ajuste. A triagem é uma opção de protocolo motivada por V5-04, sob as hipóteses da caixa e de S4. Excluir perdas, saturações, início ambíguo e pulsos cujo intervalo admissível de tempo ultrapasse a janela, sem selecionar por resíduo. Com tempos latentes exigir seis intervalos válidos mutuamente disjuntos sem contato. |
| Exclusão provada de todo o domínio | Vazio por incompatibilidade. |
| Soluções certificadas com limite inferior $D_L>\tau$, $\tau=0{,}05$ | Inconclusão científica. Conservar as alternativas. |
| Testemunha viável e limite superior global $D_U\le\tau$ | Conclusão. Devolver a primeira testemunha certificada na ordem predefinida e seus limites. Só declarar separação com prova adicional de $s_{\min}>0$. |
| Orçamento esgotado sem prova suficiente, exceção ou decisão instável | Falha de cálculo. Indicar a prova ausente e registrar a instabilidade quando aplicável. |

**Três decisões com a mesma tolerância.** Para um conjunto compatível $V$ não vazio, denote por $r(c)$ o maior erro possível de um centro $c$ diante das configurações de $V$.

| Pergunta | Critério a verificar |
|---|---|
| O protocolo BC02 permite concluir? | Além da triagem e de uma testemunha certificada, provar $D(V)\le\tau$. A garantia vale para qualquer retorno viável se a verdade estiver em $V$. |
| Existe um centro viável suficiente? | Encontrar $c\in V$ e provar $r(c)\le\tau$. Isso pode ocorrer mesmo quando $D(V)>\tau$. |
| Existe um centro livre suficiente? | Admitir qualquer configuração do domínio como centro e provar $r(c)\le\tau$. O centro pode deixar de explicar os dados. |

O teste com dois pontos a distância maior que $2\tau$ exclui qualquer centro com o raio pedido. Na direção inversa, limitar as distâncias de todos os pares a $2\tau$ pode deixar a pergunta sobre o centro comum em aberto.

**Cobertura tem dois usos.** Uma árvore de caixas precisa cobrir todas as soluções. Já a cobertura da verdade exige $\theta_{\rm real}\in V$. Se resposta e verdade pertencem a $V$, o erro é limitado por $D$. Em desenvolvimento é possível verificar a inclusão da verdade após selar a decisão. Resíduo pequeno sozinho não a estabelece.

**Errata BC02, §4.** Com taxas 1, compare A, duas capacidades 0,75, e B, capacidades $0{,}75\pm0{,}051$. Como $X(0{,}46)<0{,}16$, a diferença de sinais é menor que 0,0000665856. Dados centrados em A com raio $10^{-4}$ admitem ambos. Assim $D\ge0{,}051$ e $s_{\min}=0$. A regra se abstém. Mas as capacidades $0{,}75\pm0{,}0255$ dão erro 0,0255 para cada extremo. Para impedir todo ponto pelo argumento de dois mundos, é suficiente **$d>2\tau$**. Na igualdade, a triangular dá apenas erro pelo menos $\tau$. A [prova A/C](#ac) alcança a desigualdade estrita.

<a id="favoravel"></a>
## 3. F e o custo de cobrir todas as alternativas

A referência R usa $(a_1,e_1)=(1{,}23,0{,}63)$ e $(a_2,e_2)=(1{,}91,0{,}94)$. A busca recebe só os observáveis. Em F são nove números normalizados, sem ruído analógico, com **raio digital fechado $10^{-12}$**. A [entrada e a primeira proposta certificada](REPRODUCAO.md#exemplos) permitem separar três verificações.

1. **Existência.** A proposta 2 tem resíduo máximo inferior a $7{,}507\times10^{-16}$. Os intervalos de avaliação cabem nas bandas. A busca rápida preferiu a 7.
2. **Abrangência.** Para taxas fixadas, ponha $x_i=X(a_1z_i)$, $u_i=X(a_2z_i)$. O vetor $W$ dos complementos compatíveis precisa satisfazer $W=e_1x+e_2u-e_1e_2xu$ com produto componente a componente. Em três linhas, escreva $\Delta=\det[x,u,xu]$. Trocar cada coluna por $W$ dá $e_1\Delta,e_2\Delta,-e_1e_2\Delta$. São identidades necessárias mesmo se o intervalo de $\Delta$ contém zero. Só se divide quando zero está excluído. Em quatro linhas, o determinante com $W$ anexado deve anular-se. Uma violação estrita exclui a caixa inteira.
3. **Pontuação.** Uma vez selada a saída, os dois pareamentos da proposta 2 com R dão aproximadamente $2{,}51705\times10^{-12}$ e 0,747329. O menor é o erro observado. A proposta 7 errou cerca de $1{,}02\times10^{-11}$.

Na primeira tentativa, L05.2, a base de pulsos 2, 6 e 9 deixou 272 caixas no nível 25. L05.3 acrescentou a base 1, 4 e 8. Na partição das duas taxas, os 64 quadrados iniciais dão 36 representantes por simetria, preservando a diagonal fechada. Dos 50 pais refinados, 13 eram diagonais e perdem só um filho duplicado por troca. Resultam $36+4\cdot50-13=223$ caixas examinadas, 172 descartes e 51 sobrevivências ao longo dos níveis, uma delas final no nível 11. A conferência 07B usa outra integração, mas compartilha condições algébricas, dados e Arb/FLINT.

O [casco racional de F](REPRODUCAO.md#casco) contém um representante de toda solução. A maior diagonal dos dois retângulos limita a distância entre representantes. O melhor pareamento só a reduz. A distância mínima entre retângulos limita a separação interna por baixo. Sob as inclusões certificadas,

$$
D^2\le\frac{539283349337}{1152921504606846976},\qquad
\boxed{D<0{,}000684,\quad s_{\min}>0{,}7470}.
$$

### 3.1 O que aconteceu nas outras séries

Cada cenário principal teve **uma série**, com a mesma R. A simulação de L05.3 (arquivos históricos fora da edição `L05.3/gerar.py`, linhas 20–67, e `L05.3/METODO.md`, seções *Entradas e isolamento* e *Observação simulada*) aplicou a intervenção de cada cenário aos intervalos do sinal, arredondou o ponto médio e registrou observações e controles em `dados.json` de cada série. Ajustes em precisão binária de 64 bits forneceram propostas. As decisões foram conferidas a 128 e 256 bits sobre essas propostas.

| Cenário | Intervenção | Decisão de desenvolvimento |
|---|---|---|
| F | Raio digital $10^{-12}$ | Correta e separada. |
| G | $A=(1+10^{-4}w)$ U, $-1\le w\le1$ comum | Correta no registro, $D<0{,}005633$. Teto herdado. |
| B | Deriva $(0{,}0002+0{,}00002w)$ U/s, $w$ comum na mesma faixa | Correta no registro, $D<0{,}002827$. Teto herdado. |
| L | Perda do pulso 5 | Correta no registro, $D<0{,}02948$. Teto herdado. |
| U | Erros livres com raio $(10^{-5}+10^{-15})$ U | Inconclusiva. Propostas 0 e 1 dão $D>0{,}06016$. |
| Q | Somente arredondamento, passo $10^{-5}$ U | Inconclusiva. Propostas 3 e 6 dão $D>0{,}06986$. |
| E | Perda dos pulsos 6 a 9 | Recusa com cinco tempos. |

G, B e L têm raio digital $10^{-15}$ U. A verificação alternativa reconferiu testemunhas, e a cobertura global independente desses três casos permanece NÃO VERIFICADO. Em U o ajuste preferido errou cerca de 0,20665 apesar de resíduo próximo de $5{,}19\times10^{-6}$ U. A primeira solução teria errado 0,02788, o que só se soube depois. Em FT, G, B e L a conferência rejeitou oito propostas aceitas na etapa rápida. Os [diagnósticos e as duas contas de falha](ERRATAS_E_LIMITES.md#piloto) preservam também fracassos e interrupções.

**Ordem de escolha.** A busca rápida minimiza primeiro a parte positiva do excesso sobre a banda, depois a soma dos quadrados dos resíduos e, em empate, conserva o índice mais baixo. O campo `r_rapido` mede o máximo absoluto. Em U, os índices 2 e 7 têm máximo menor que o do preferido 3. A primeira proposta certificada na ordem predefinida é 0. A inconclusão por diâmetro impede devolver ambas. A origem é L05.3, `busca.py` L68–71 e `tabelas/tentativas.csv`, externos. O extrato local conserva os índices e resíduos máximos. O ensaio L05 não refaz a otimização.

### 3.2 O caso S6 depende de uma prova anterior

S6 repete os **nove** dados da v5 §6 com banda $10^{-4}$. São os inteiros abaixo divididos por $10^9$ na ordem da grade T. O centro fixo repete o canal de taxa 1,40000414 e capacidade 0,79999586.

~~~text
991935733  973791040  948428885  915973357  877910828  834093100  786018815  733672372  678737882
~~~

O cálculo local parou com 2.532 caixas vivas para um limite de 1.024 e deu apenas $0{,}03551<D<0{,}82503$. No certificado C1 do manuscrito, o raio do centro duplo fixado está em $(0{,}039235888,0{,}039235890]$ e o ótimo livre em $(0{,}019623691,0{,}019623693]$. O dobro do teto livre implica $D\le0{,}039247386$ pela triangular, mesmo com centro externo a $V$. Essa conclusão favorável requer C1 integral, ausente da montagem. O ensaio L05 registra apenas a tentativa local. A falha local permanece registrada.

<a id="confiabilidade"></a>
## 4. Confiabilidade e estrutura dos erros

### 4.1 Uma mesma banda marginal admite hipóteses diferentes

Em U escrevemos $f_\theta(t)=0{,}1+S_\theta(t/10)$ em U. Sejam $E=10^{-5}$ U o orçamento analógico e $\eta=10^{-15}$ U a margem digital adicional por pulso. Os brancos observam o fundo. O viés $\beta$ da medição da amostra é uma variável distinta. Mantemos controles exatos, T, sem perdas e sem quantização adicional.

No **ajuste** com fração variável $\lambda\in[0,1]$, os resíduos $v_i=y_i-f_\theta(t_i)$ devem admitir

$$
v_i=\beta+r_i+d_i,\qquad |\beta|\le (1-\lambda)E,\quad |r_i|\le\lambda E,\quad |d_i|\le\eta .
$$

Na **geração**, a fração é $\mu$. Denotamos por $\mathcal Y_\mu(R)$ todas as histórias que R pode gerar nessas condições. $V_\lambda(y)$ reúne os concorrentes aceitos para um único vetor $y$. Fixar R e variar a história difere de variar o gerador.

Com $M=\max_i v_i$, $m=\min_i v_i$, $s_\lambda=\lambda E+\eta$ e $B_\lambda=(1-\lambda)E$, o viés comum precisa pertencer a $[-B_\lambda,B_\lambda]\cap[M-s_\lambda,m+s_\lambda]$. A interseção é não vazia exatamente quando

$$
\max_i|v_i|\le E+\eta,\qquad M-m\le2s_\lambda .
$$

Basta escolher um viés na interseção e truncar a parte restante em $\pm\lambda E$, deixando até $\eta$ para o termo digital. Os contatos contam. Logo os conjuntos crescem com $\lambda$ e, se $\mu\le\lambda$, toda história gerada por R conserva R no ajuste. Impor de fora o valor do viés pode invalidar esse encaixe.

**A02.** Para o U histórico, $\lambda=0$ dá vazio. Um contraste de pesos $(1,-16,84,-224,350,-336,196,-64,9)$ elimina o viés. A diferença entre o valor observado 0,000733211107515 U e o teto 0,000251660 U sobre a caixa, dividida por 1.280, exige raio variável superior a $3{,}7621\times10^{-7}$ U. O teto usa os quatro cantos das capacidades e a soma ponderada antes de majorar os termos em cada caixa de taxas. A árvore de 253 caixas confirma a exclusão. A hipótese original $\lambda=1$ conserva a inconclusão.

Para **toda história de $\mathcal Y_0(R)$**, por sua vez, o ajuste constante inclui R e dá $D<0{,}002816$ e $s_{\min}>0{,}74596$. Descontado o intercepto comum, basta cobrir o problema auxiliar com raio $5\eta/2$. Nos mesmos números, sob ajuste livre, há $D>0{,}12923985$ e pior erro pontual superior a 0,0646199. Escolhe-se uma alternativa acima ou abaixo da curva de R conforme o sinal do desvio. As diferenças orientadas ficam entre 0 e $E$ em todo $J$. A obstrução persiste se a continuação de R mantiver o mesmo desvio. O arquivo U não pertence a essa família constante. O ensaio A02 desta edição confere os dois contrastes em todo $J$ por subdivisão com resto de Taylor. A continuação supõe que o mesmo desvio de R seja mantido.

### 4.2 A03 compara garantias entre famílias

| Geração e ajuste | Garantia para todas as histórias geradas por R na família indicada, com separação | Uma história que derruba a garantia de diâmetro | Intervalo de transição em aberto |
|---|---|---|---|
| $\mu=0$, varia $\lambda$ | Até 0,0265 inclusive, $D<0{,}049630$ | Em 0,027, f50 e f51 distam mais de 0,05012706 | (0,0265 a 0,027) |
| $\mu=\lambda$ | Até 0,0257 inclusive, $D<0{,}049984$ | Em 0,02618, R e m5 distam mais de 0,05021991 | (0,0257 a 0,02618) |

Nesta tabela, R, os nove instantes, a calibração e os controles são fixos. A garantia abrange todos os dados admissíveis da respectiva família e todos os concorrentes viáveis na caixa. A uniformidade é sobre histórias de R. Os cortes desta tabela não fornecem uma garantia uniforme quando se varia o gerador em toda a caixa. Em termos do orçamento analógico, **2,57%** permitem $2{,}57\times10^{-7}$ U variáveis. Em **2,618%** já há um vetor misto adverso. Para R esse vetor exige $\mu>0{,}02617313$. Ele escapa à família constante, que ainda tem garantia até **2,65%**. Os percentuais medem frações da banda. Um contraexemplo afasta uma garantia universal. Para afirmar que **cada** história constante tem $D>\tau$, há outra prova, desde $\lambda=0{,}056$, usando as testemunhas hi e lo e só a grade T.

**Por que a prova conjunta é necessária.** A árvore P, isoladamente, limita concorrentes que podem vir de histórias distintas. Para a mesma história, tome $c_{\rm aux}$ a aproximação de $f_R$ com erro menor que $\eta/2$ e pesos $w,w'$ de soma zero cada um. Para $\mu=\lambda$, os dois concorrentes precisam satisfazer

$$
w\cdot(f_\theta-c_{\rm aux})+w'\cdot(f_\phi-c_{\rm aux})
\le s_\lambda(\|w\|_1+\|w'\|_1)+(s_\lambda+\eta/2)\|w+w'\|_1 .
$$

Os pesos anulam os interceptos. A mesma perturbação geradora aparece nas duas expressões, daí a norma da soma. Se o limite inferior do lado esquerdo supera o direito em uma caixa de pares, podemos descartá-la. A árvore conjunta usou 7.611 nós, 2.945 exclusões e 862 folhas em que a distância já era pequena. A auditoria 07F reviu U, V, R, P e a conjunta, com outra implementação e dados, cortes e biblioteca numérica compartilhados. A [ressalva de profundidade](ERRATAS_E_LIMITES.md#erros) acompanha essa contagem.

### 4.3 A03 também varia o ajuste sobre o arquivo U fixo

Nesta comparação, os nove valores ficam fixos. A testemunha u0 tem pares $(1,\,0{,}8590521785227563)$ e $(1{,}9371521946448582,\,0{,}928791986672953)$, com decimais exatos. Ela é a primeira configuração de `certificados/u.json` no ensaio A05.

| Fração de ajuste $\lambda$ | Resultado com as nove leituras históricas |
|---|---|
| De 0 a 0,3527 inclusive | Vazio provado. |
| Acima de 0,3527 e abaixo de 0,3529 | Existência em aberto. Se houver solução, $D^2\le457/200000$. |
| De 0,3529 a 0,3571 inclusive | u0 viável, $D<0{,}047802$, $s_{\min}\ge0{,}891$. **Toda solução dista mais de 0,278 de R.** |
| Acima de 0,3571 e abaixo de 0,3579 | Há solução. A decisão sobre $D\le0{,}05$ está em aberto. |
| De 0,3579 a 1 inclusive | u0 e u5 dão $D>0{,}05004376$. Inconclusão, inclusive no modelo histórico. |

As letras U, V, R, P, H e C denominam árvores de exclusão em A03. A árvore U deixa, em algum pareamento, um canal com $a\le1{,}029$ e $e\ge0{,}823$. Contra o primeiro canal de R a distância é pelo menos $\sqrt{0{,}201^2+0{,}193^2}>0{,}278$. Contra o segundo, só a taxa já custa 0,881. O teto de diâmetro por si só não produziria essa exclusão. A árvore V completa a exclusão interna no corte de vazio. Para o arquivo U fixo, quando há solução e $0\le\lambda\le0{,}3571$, a árvore exterior U garante $D^2\le457/200000$. O valor exato é o quadrado da maior diagonal dos dois retângulos do casco. As caixas não provam que duas soluções atinjam seus vértices.

Um **centro livre** é qualquer configuração da caixa, mesmo que não explique as leituras. A meia diagonal do casco H garante raio inferior a 0,049071 para U viável até 0,366. Assim pode haver abstenção BC02 e ainda existir ponto livre aceitável. Desde 0,3679, u0 e u10 dão pior erro livre superior a 0,051060885. O intervalo entre esses cortes fica aberto.

R só entra no limiar fechado $\lambda_R$ estritamente entre 0,63606011672828 e 0,63606011672829, pelos resíduos 7 e 8. Como $d(\mathrm{u0},R)>0{,}3245996$ nas duas associações, o erro minimax livre passa a exceder **0,1622998**. Esse último piso combina a inclusão de u0, a distância racional e a triangular. Distingue-se do piso anterior de 07F e de um erro realmente observado contra R.

Para as famílias constante e mista, o casco C dá raio livre inferior a 0,049645 até 0,0532 e 0,0266, respectivamente. Em 0,054, f100 e f101 ficam a mais de 0,10037503 no mesmo vetor admissível em ambas. As lacunas entre esses limites persistem. H e C ficam fora das cinco árvores auditadas por 07F.

### 4.4 A04 pergunta se os próprios dados diagnosticam a cobertura

Fixe $\lambda=0{,}3529$. Em unidades de $10^{-6}$ U, a oscilação aceita é 7,058000002. Observe os dois cenários possíveis para **a mesma entrada**, inclusive os três brancos.

| Possível gerador | Pico absoluto | Oscilação | Pertence ao ajuste estreito? |
|---|---:|---:|---|
| u0 | < 4,207 | 7,0579551196… | Sim, viés de ajuste 0,67711 nessas unidades |
| R | < 7,521 | 12,7212023365… | Não |

Ambos geram a entrada sob $\mu=1$ e viés gerador zero. A04 confrontou os resíduos por aritmética intervalar e por uma via inteira que compartilha os dados e a expansão analítica. Uma resposta binária determinística à pergunta de cobertura terá de ser igual nos dois mundos e falhará em um deles. Uma regra que exija certeza precisa abster-se **sobre a cobertura** nessa entrada. Pelo diâmetro, todo retorno viável acertaria no mundo u0. Pela caixa externa, erraria no mundo R. Uma justificativa independente para $\mu\le\lambda$ mudaria a premissa.

### 4.5 A05 mede a robustez dessa exclusão em outra fração

Agora $\lambda=0{,}355$. Mantemos R, os tempos, a calibração, os brancos, a ausência de perdas e a regra de decisão. Variamos só as nove leituras para $y+h$ ainda gerável por R com erro livre contínuo. Não se exige reproduzir uma semente nem uma retícula digital. A distância da perturbação é $\|h\|_\infty$ em U.

Em **toda a bola fechada de raio $2{,}1\times10^{-8}$ U** há solução, $D<0{,}047802$ e todos os viáveis distam mais de 0,278 de R. Para existência, u0 e o mesmo viés $0{,}67710971570931\times10^{-6}$ U cobrem a bola. Para exclusão, somar esse raio variável ao de ajuste dá $0{,}3571E+\eta$ nos contrastes de soma zero, permitindo transportar a caixa de A03.

Defina $a$ como o ínfimo da norma das perturbações admissíveis que produzem cada evento. Na última coluna, multiplica-se a direção pela cota superior testemunhada nas duas primeiras linhas e pelo mínimo exato na terceira.

| Evento | Limites em U | Direção nos pulsos 1 a 9 |
|---|---|---|
| Ajuste vazio | $2{,}1022441196\times10^{-8}\le a_{\varnothing}\le2{,}145\times10^{-8}$ | (−1, 0, 1, 0, 0, −1, 1, −1, 1) |
| Ajuste não vazio com $D>0{,}05$ | $2{,}149\times10^{-8}\le a_D\le2{,}89\times10^{-8}$ | (0, −1, 0, 0, 0, 1, −1, 1, −1) |
| R volta a ser viável | $a_R=(M_R-m_R)/2-(0{,}355E+\eta)\approx2{,}810601167282894\times10^{-6}$ | (1, 1, 0, 0, 0, 0, −1, 1, 0) |

* u0 cobre inclusive a bola inferior da primeira linha. Na direção adversa, U exclui o exterior e 12 subcaixas fechadas do refinamento de V excluem o interior com folga maior que $2{,}984\times10^{-11}$ U. A árvore antiga sem refinamento era insuficiente.
* Até a segunda cota inferior inclusive, as 109 exclusões externas deixam folga maior que $4{,}34\times10^{-12}$ U. Todo ajuste **existente** permanece estreito. A bola já contém casos vazios, aos quais não se atribui diâmetro. Na direção indicada, u0 e u5 com vieses próprios ultrapassam 0,05004376.
* Para R, a oscilação entre os pulsos 7 e 8 encolhe no máximo $2\|h\|_\infty$. O deslocamento indicado e o viés médio atingem o contato, com folga nas outras sete leituras.

Portanto $a_{\varnothing}<a_D<a_R$. Os $4\times10^{-11}$ U separam duas **cotas**, e os dois primeiros ínfimos exatos e sua realização seguem em aberto. As direções podem diferir. A ordem dos raios não prevê uma sequência de eventos ao longo de uma trajetória nem suas probabilidades. A [limitação do comparador v0.1](REPRODUCAO.md#comparacao) afeta a confirmação automática.

### 4.6 A04B identifica o dado que separaria os dois mundos

Voltamos a $\lambda=0{,}3529$ e à pertinência ao **conjunto original**, sem reajuste. A escolha ocorre em 4,50 s. Sem leitura adicional, esperar o último branco mantém a ambiguidade. Em qualquer $4{,}50<t\le4{,}60$ s, uma leitura ordinária pode dar o ponto médio. Um branco que revele perfeitamente o viés gerador também pode coincidir, pois os dois passados admitem viés zero.

Na classe de ações estudada, uma referência independente do mesmo sinal e da mesma amostra é mínima e suficiente se e somente se algum horário acessível satisfizer $2\rho(t)<f_R(t)-f_{\mathrm{u0}}(t)$, com raio total $\rho$ e todos os erros da banda fechada realizáveis em cada passado. Se forem apenas envoltórias, a disjunção continua suficiente. A diferença é decrescente. Com toda a janela acessível, o supremo excluído de raio constante é cerca de $1{,}340475128\times10^{-6}$ U.

Em 4,55 s, raio $10^{-6}$ U basta. Abaixo de 0,6682289732749 U decide-se u0, acima decide-se R. O empate fica fora das bandas. O vão total entre elas é de aproximadamente $7{,}72\times10^{-13}$ U. As distâncias do limiar às duas bordas próximas são cerca de $3{,}79036\times10^{-13}$ e $3{,}92717\times10^{-13}$ U. Uma tolerância adicional simétrica teria de respeitar o menor desses valores, com desigualdade estrita para evitar contato. Em 4,60 s o mesmo raio admite resposta comum. A chegada depende da latência, e o último branco ainda condiciona a triagem completa. A discriminação vale só para esse par. Para interpretar a escala, dividir a menor folga, cerca de 3,79 × 10⁻¹³ U, por uma velocidade local de aproximadamente 0,145 U/s dá cerca de 2,6 picossegundos. É uma estimativa linear com limiar fixo. O modelo do exemplo exige relógio exato. Qualquer aplicação precisaria de um orçamento próprio para tempo, fundo e demais erros.

<a id="aquisicao"></a>
## 5. Informação e aquisição

Uma política escolhe datas em função do passado, ou as fixa de antemão. Uma **folha** reúne as configurações que ainda podem produzir a mesma história terminal. Os limites a seguir valem no pior caso, por realização, fixando a mesma semente se houver sorteio interno. Uma variável instrumental comum deve poder explicar a série inteira. Uma garantia por realização deve valer em cada sorteio. Limitar o erro médio dos sorteios quando o mundo já está fixado é uma exigência diferente.

Para que toda folha não vazia tenha $D\le\tau$, é necessário e suficiente que nenhum par a distância maior que $\tau$ compartilhe uma história terminal. Para devolver um centro livre com erro até $\tau$, as bolas fechadas de raio $\tau$ em torno de **todos** os membros da folha precisam de interseção comum. Para centro viável, essa interseção ainda precisa encontrar a folha.

Separar todos os pares acima de $2\tau$ é necessário para o ponto livre e pode ser insuficiente. Fixe um canal em (1,9 e 0,9) e varie o outro nos vértices de um triângulo equilátero com base de (1,2 e 0,65) a (1,29 e 0,65), terceiro vértice acima. A separação do canal fixo força o mesmo alinhamento a 0,05. Os lados medem 0,09, mas o raio é $0{,}09/\sqrt3>0{,}05$. Este é um exemplo geométrico abstrato de folha.

<a id="ac"></a>
### 5.1 A/C e U, quando repetir não basta

As duas obstruções abaixo usam hipóteses separadas por mais de duas tolerâncias e respostas que podem coincidir em todos os instantes permitidos. Elas impedem uma garantia uniforme nas condições indicadas. Outros pares, bandas e janelas podem permitir discriminação adicional.

**A/C.** Compare A da §2 a C, taxas também iguais a 1, capacidades 0,6392 e 0,8592. Com $x=X(z)$,

$$
S_C-S_A=0{,}0016x-0{,}01329936x^2,\qquad d(A,C)=0{,}1108.
$$

O vértice está em $v=5000/83121$. Para $0<x\le0{,}144$, $0{,}8848x^{3/5}/(3/5)\le I(x)\le x^{3/5}/(3/5)$, pois $0\le u\log((1-u)/u)<0{,}288$ na integração e $\exp(-s)\ge1-s$. Segue $X(0{,}04)<0{,}01<v<0{,}1<X(0{,}46)<0{,}144$. No limite 0,144 a parábola vale −0,00004537552896, menor em módulo que o máximo positivo. Portanto o contraste máximo absoluto em $J$ é $4/83121$.

Esse é o raio necessário e suficiente para preservar toda a história limpa de A sob C. Para *alguma* história comum na janela, basta e é preciso metade, $2/83121$. O ponto médio dos sinais realiza o contato. Com erros livres de raio $10^{-4}$, cada resposta pode ser a mesma nos dois mundos. Por indução, uma estratégia adaptativa escolhe a mesma próxima data. Qualquer ponto final erra pelo menos $0{,}1108/2=0{,}0554$ em um mundo. O argumento admite repetição e depende da liberdade por leitura. Para uma grade finita usa-se o máximo na grade.

**U.** Os candidatos 3 e 14 respeitam os nove dados já observados e distam cerca de 0,439773839. O contraste máximo no contínuo é inferior a $1{,}719556\times10^{-5}$ U, em 4,60 s, abaixo de $2(E+\eta)$. Preservar o passado e responder pela média nos novos tempos de $J$ dá pior erro **superior a 0,219886**. A prova T06 usa secantes e restos locais em 54 intervalos e crescimento na última das 55 folhas. Essas alternativas podem diferir da verdade arquivada. Esta edição também verifica em A02 o limite superior estrito do módulo em todo $J$, por uma partição própria. Essa verificação basta para a história comum. Ela não localiza o máximo nem reproduz as 55 folhas originais.

**Errata 07C, junto ao resultado.** Com $x=X(az)$ a derivada em $z$ é
$$
x'=a x^{2/5}\exp\!\left[(2/5)x\log((1-x)/x)\right].
$$
Retiram-se $x'\le2x^{2/5}$ da prova auxiliar T06 e $1/g\le x^{0{,}4}$ da derivação preliminar 07C. No índice 3 de U, $x=1/4$ é atingível e $a\,3^{1/10}>2$. Para as taxas selecionadas de U 3/14 e Q 1/10/14, $a<1{,}93$ e o fator exponencial é menor que $7/6$, logo cabe 2,26. A [prova corrigida para a caixa](ERRATAS_E_LIMITES.md#velocidade) conserva o limite 28 para o módulo da segunda derivada do contraste em $z$. A prova principal local usa a velocidade exata.

### 5.2 O passado de Q faz parte do problema

Agora só há arredondamento ao inteiro mais próximo de $f_\theta(t)/H$, com $H=10^{-5}$ U e empate para o par. A célula do código $k$ tem extremos $(k\pm1/2)H$, incluídos para $k$ par, excluídos para ímpar. $V_Q$ reproduz os **nove códigos** de T, nesta ordem.

~~~text
108933  106574  103191  98900  93792  87969  81552  74687  67545
~~~

$V^+$ fecha as duas pontas de todas as células históricas, relaxando o teste. Só contam como novas consultas as de tempos estritamente crescentes em $4{,}50<t\le4{,}60$ s com relógio exato. São aquisições adicionais. O orçamento inicial de nove já foi gasto. Mesmo uma política adaptativa precisa respeitar a ordem temporal. Conhecer a resposta de uma consulta não permite voltar a um instante anterior.

* **Um par.** Para 11 e 14 qualquer nova consulta entre 4,55 e 4,60 s, inclusive, distingue os dois. No extremo final saem 66101 e 66099. A separação observada em 1,75 s é retrospectiva.
* **Uma lista.** A tripla 1, 10 e 14 tem amplitude menor que $H$ e todas as distâncias excedem 0,10. Uma consulta dá no máximo dois códigos e deixa dois membros juntos. Na lista de 16 propostas, 4,527 e 4,600 s bastam para erro pontual de 0,05, com maior raio livre de cerca de 0,04074828. Os três centros livres dos grupos com mais de um membro falham nos pulsos 2 a 11. É possível escolher os membros 9, 10, 4 e 11 nos quatro grupos. Dois grupos já violam o diâmetro BC02.
* **Fora da lista.** G é a própria R como testemunha retrospectiva de Q. G e 6 dão (67155, 66100) no calendário anterior, mas distam cerca de 0,11345985. Isso refuta a suficiência desse calendário para $V_Q$. Excluir **qualquer** política de duas consultas requer a prova seguinte.

### 5.3 Necessidade global e suficiência nas cinco

Os certificados 06B e 07D verificam 45 códigos históricos e a ordem dos sinais em **todo** o intervalo fechado de 4,50 a 4,60 s. Na ordem crescente $10,A_Q,B_Q,6,G$, a amplitude máxima é cerca de $9{,}4378468\times10^{-6}$ U em 4,60 s, estritamente menor que $H$. A primeira tentativa de provar que a amplitude decrescia falhou. Ela cresce. O exame refinado usou 1.024 células. Os nomes $A_Q,B_Q$ identificam os dois pontos adicionais de 06B.

As distâncias de parâmetros entre vizinhos são, na ordem, $d_1\approx0{,}13555734$, $d_2\approx0{,}12628921$, $d_3\approx0{,}12617037$ e $d_4\approx0{,}11345985$. Bastam vizinhos afastados. $A_Q$ e 6, por exemplo, distam menos de 0,001562. A largura **estrita** importa porque, com largura $H$, os sinais $H/2,H,3H/2$ podem gerar 0, 1 e 2.

Cada consulta corta no máximo uma vez a mesma ordem. Com $k$ fixas restam até $k+1$ blocos contíguos. Com profundidade adaptativa $k$, até $2^k$ folhas contíguas. Havendo no máximo $m<5$ blocos, no máximo $m-1$ fronteiras separam vizinhos. Sobrevive pelo menos uma das $m$ maiores distâncias e o pior erro é no mínimo $d_{(m)}/2$, onde $d_{(m)}$ é a m-ésima maior distância adjacente. Aqui $d_1>d_2>d_3>d_4$, como se confere pelos quadrados racionais dos dois pareamentos. Assim $d_{(m)}=d_m$ nesta instância.

**Em todo $V_Q$**, até duas fixas impõem erro superior a 0,06308518638. Até três fixas ou duas adaptativas impõem erro superior a 0,05672992575. Logo **são necessárias ao menos três consultas adaptativas ou quatro fixas**, mesmo com centro livre. O par adverso pode variar com a política. O limite inferior passa das cinco a $V_Q$ por inclusão.

**Nas cinco**, eis uma construção suficiente. Tome $t=4{,}50+j/640$ s.

| $j$ | $t$ em s | 10 | $A_Q$ | $B_Q$ | 6 | G |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4,55000 | 66822 | 66822 | 66823 | 66823 | 66823 |
| 40 | 4,56250 | 66641 | 66642 | 66642 | 66642 | 66642 |
| 44 | 4,56875 | 66551 | 66551 | 66551 | 66552 | 66552 |
| 60 | 4,59375 | 66190 | 66190 | 66190 | 66190 | 66191 |

Com as quatro fixas, cada coluna é única. Na árvore, comece em 32. Se receber 66822, use 40 para decidir entre 10 e $A_Q$. Se receber 66823, use 44. O código 66551 identifica $B_Q$. Só após 66823 e 66552 use 60, que distingue 6 de G. Devolva a própria testemunha na folha unitária. Há no máximo 12 leituras totais na árvore ou 13 nas fixas. Os espaçamentos mínimos de 12,5 e 6,25 ms, respectivamente, são requisitos do desenho. Não há medida de latência instrumental.

**Onde as duas estratégias falham.** Considere a hipótese 6 de `computacional/certificados/cinco.json` e a variante $G'$ de G com os pares $(1{,}23,0{,}63)$ e $(1{,}91,0{,}940001)$. Na conferência suplementar por intervalos a 160 e 224 bits, ambas deram os nove códigos da §5.2 e, nas quatro linhas da tabela, a mesma coluna $(66823,66642,66552,66190)$. A árvore as conduz pelo mesmo caminho 32, 44, 60. Como $d(6,G')>0{,}11345$, qualquer resposta comum erra mais de 0,05 em pelo menos uma delas. O ensaio Q desta edição confere também essa colisão em 128 e 256 bits. Para conferir a colisão, substitua as duas configurações no sinal da §1, aplique os controles e a regra de Q e compare os dois pareamentos.

A árvore foi construída retrospectivamente. **Permanece em aberto se outras estratégias com os mesmos orçamentos bastam para todo $V_Q$, quais são os ótimos globais e se há vantagem adaptativa estrita.** A exatidão global com profundidade finita é impedida pelo segmento contínuo viável em G e pelo alfabeto finito. Isso não decide a tolerância positiva.

### 5.4 A resposta precisa explicar os códigos?

| Orçamento extra | Melhor raio livre nas cinco | Como atingi-lo |
|---|---|---|
| Duas fixas, 32 e 40 | $d_3/2$ | O ponto médio alinhado de $B_Q$ e 6 também cobre G na tripla. |
| Três fixas, 32, 40 e 44, ou árvore truncada em duas | $d_4/2$ | Ponto médio alinhado de 6 e G no único par restante. |

Os dois pontos médios falham nos nove códigos históricos e nas novas leituras do ramo. Se a saída precisar ser **membro sobrevivente das cinco**, o ótimo nesses três orçamentos é $d_4$. Em todo bloco com mais de um membro, cada membro tem um vizinho no bloco. G cobre a tripla a esse raio e qualquer extremo cobre o par. O ensaio Q forma cada ponto médio após inverter a ordem dos canais de 6, compara o quadrado das distâncias e verifica os códigos. A [errata da RC2](ERRATAS_E_LIMITES.md#centros-rc2) distingue o centro usado no programa anterior.

Se a resposta tiver de pertencer a **$V^+$**, já se obtém piso estritamente maior que $\sqrt{d_i^2/4+10^{-12}}$, com $i=3$ para duas fixas e $i=4$ para três fixas ou duas adaptativas. O incremento é no quadrado. Em 07E, a composição dos pareamentos elimina um alinhamento e os sinais de Bernstein em quatro trechos fechados excluem a interseção simultânea das bolas com o histórico relaxado no restante. Compacidade e a menor das folgas das arestas tornam a diferença estrita uniforme. A restrição aos códigos exatos e à folha herda o piso. A comparação é com os ótimos livres **das cinco**. Exigir ainda o diâmetro de BC02 é uma decisão diferente. Os certificados de Bernstein pertencem ao acervo de 07E. O ensaio Q testa os pontos médios, sem refazer a exclusão de toda a interseção.

### 5.5 O que muda com ruído futuro ou muitas leituras

**Erro novo antes de arredondar, passado intacto.** Pela segunda cota contínua de 09A, com raio livre a partir de $1{,}063743\times10^{-6}$ U a média de 10 e $A_Q$ cabe nas duas bandas. O código comum força pior erro acima de 0,06777867 para qualquer orçamento, inclusive adaptativo. É uma condição suficiente de obstrução. No antigo $j=40$, até $5\times10^{-8}$ U já podem confundir esse par nesse teste.

Nas cinco, escolher os cruzamentos da média dos vizinhos com bordas do quantizador tolera até $6{,}85\times10^{-7}$ U na árvore ou $5{,}87\times10^{-7}$ U nas fixas. As janelas abertas em ms após a nona são (32, 33), (65, 66) conforme o ramo e (98, 99) se preciso na árvore. Nas fixas são (23, 24), (48, 49), (73, 74) e (98, 99). É preciso atingir o cruzamento específico em cada janela. Com intervalo mínimo de 30 ms desde a nona e entre disparos, a árvore ideal cabe e quatro fixas exigiriam pelo menos 120 ms. Esses cálculos herdam as inclusões nodais de 06B. As tolerâncias acima pertencem às novas agendas de cruzamentos. A cota para uma história comum de 10 e $A_Q$ responde a outra pergunta. Nenhuma delas é um limiar exato para as agendas originais.

**Como ler os limites de ruído.** A obstrução anterior usa um par que pode preservar a mesma história em toda a janela. Já as margens de 09A para as cinco testemunhas pressupõem instantes específicos, escolhidos em função das bordas do quantizador. Mudar o horário pode alterar a decisão mesmo que a largura do passo seja a mesma.

**Sem histórico, quantização pura.** Sob o ganho da v5, passo fixo, relógio ideal e malha refinável, na caixa inteira o melhor diâmetro uniforme e o risco pontual minimax têm ordem $\Theta(N^{-1/2})$ para $N$ consultas **fixas** na janela futura. Toda tolerância positiva admite uma agenda finita.

* Divida as leituras por seis intervalos de 10 ms separados, começando em 4,510 s e avançando 15 ms entre inícios. A queda em cada intervalo excede um passo. Um salto entre nós vizinhos, separados por até $h$, localiza o sinal à esquerda numa faixa de largura $0{,}4h$ U, com $h$ em s. Os seis nós escolhidos pertencem a $[0{,}4510\,;\,0{,}4595]$, dentro da subjanela tardia da §1.2. Como $|z_i-z_j|\ge |i-j|\,0{,}0005$, temos $P_6\ge\min_{1\le i\le6}(i-1)!(6-i)!(0{,}0005)^5=3{,}75\times10^{-16}$. Por V5-07, $\gamma(Z)\ge c_* P_6$ com $c_*>0$ independente da grade, sob as provas de sinais de S4. A constante é essencial. A separação entre faixas permanece fixa mesmo quando $h$ diminui. A estabilidade de raiz quadrada e $h=O(1/N)$ dão o teto. Paga-se a malha inteira.
* Para o piso, varie a capacidade comum de canais duplos de taxa 1 entre 0,65 e 0,85. Há até $100000N$ contatos com bordas. Num intervalo livre, a cisão quadrática da §1 preserva os códigos e dá distância pelo menos $\sqrt{0{,}005/(100000N+1)}$. Esse lado independe da prova de ganho. A meia distância fornece o piso pontual.

**Com o histórico Q**, o segmento obtido aumentando $e_1$ de G em até $10^{-6}$ dá $\Omega(1/N)$ e o teto anterior dá $O(1/\sqrt N)$. Com o ganho amostral, o afastamento uniforme da diagonal permite $\Theta(1/N)$. Uma coincidência estrita no interior das nove células daria $\Theta(1/\sqrt N)$. A distinção exige testar taxa **e** capacidade comuns, incluindo a paridade das bordas e o fecho da região. A edição apresenta essas cotas como consequências das condições indicadas. O argumento de contatos vale para agendas fixas.

**Afastamento em Q.** A conferência histórica usou 21 intervalos de taxa em cada teste. O ensaio Q verifica o mesmo afastamento em 64 faixas fechadas iguais que cobrem $[1,2]$. Na coincidência, $S=(1-eX(az))^2$ com fator positivo. Em uma faixa $[a_-,a_+]$ e para cada banda corrigida $[s_-,s_+]$, a monotonicidade de $X$ exige

$$
\frac{1-\sqrt{s_+}}{X(a_+z)}\le e\le\frac{1-\sqrt{s_-}}{X(a_-z)}.
$$

Ao intersectar as nove restrições com $[1/2,1]$, o maior piso supera o menor teto em cada faixa. A folga em capacidade excede 0,01322 nas células fechadas e 0,01295 mesmo com ampliação de $10^{-5}$ U em cada lado. O programa Q registra as 64 folgas de cada teste. Elas não medem a distância à diagonal. O teste ampliado torna a exclusão robusta ao alargamento indicado. A conferência histórica também relacionou essa ampliação à duplicação de um canal com separação de até $9\times10^{-6}$, passo externo à verificação local.

O relaxamento $V^+$ é compacto e não contém coincidência. A separação interna, contínua, tem mínimo positivo ali. Sob V5-01/02, a inversa tem uma constante Lipschitz uniforme nesse conjunto. De fato, uma cobertura finita por vizinhanças de estabilidade e um número de Lebesgue dão uma constante comum para pares próximos. Para os demais pares, a norma da diferença de sinais tem mínimo positivo por compacidade e identificabilidade. Com o ganho uniforme acima, a largura $O(h)$ dá teto $O(1/N)$. Junto ao piso pelo segmento de G, obtém-se condicionalmente $\Theta(1/N)$ para agendas fixas refináveis, relógio ideal e quantização pura. O programa testa os extremos do segmento, suficiente pela afinidade em $e_1$ e convexidade das células. A validação integral da v5 e as tabelas históricas de 21 faixas permanecem externas. O resultado não resolve o orçamento finito da §5.3.

<a id="previsao"></a>
## 6. Prever um alvo mesmo com os pares inconclusivos

O alvo de G01 é um único valor latente, $S(0{,}46)$ em **4,60 s**. A escolha do horizonte é retrospectiva. A fórmula só usa observações até **4,50 s**. Mantêm-se as nove aquisições de U, a caixa, o relógio e a calibração exatos, sem perdas ou deriva, sob a banda livre de raio $E+\eta$.

Para os últimos $k$ pulsos, use $\tilde S_i=(y_i-B_i)/A$ e pesos de Lagrange $w_i$ avaliados em 0,46. Se $P_k=\sum_i w_i\tilde S_i$ e o resto limpo $S_\theta(0{,}46)-\sum_iw_iS_\theta(z_i)$ pertence a $[l_k,h_k]$ em toda a caixa, então

$$
P_k+l_k-\|w\|_1\eta_S\le S_\theta(0{,}46)\le P_k+h_k+\|w\|_1\eta_S,
\qquad \eta_S=(E+\eta)/A .
$$

A conta soma o pior erro por leitura. Os nove dados restringem pelo menos tanto quanto os últimos $k$. Como o resto é afim em cada capacidade separadamente, bastam quatro cantos nas capacidades e uma cobertura das taxas. No desenvolvimento, o controle de Hermite–Bernstein empregou outra quadratura. As duas rotas compartilharam Arb/FLINT. No ensaio G01 distribuído, Taylor e Hermite–Bernstein compartilham também a quadratura e o inversor X. A rota Taylor do programa usa oito subdivisões por taxa. No controle de Hermite–Bernstein da cúbica, 16 subdivisões por taxa foram insuficientes. Com 32, conferiram-se 65.536 coeficientes por precisão para o resto cúbico.

**Garantia uniforme.** A cúbica dos últimos quatro valores corrigidos tem pesos $(-11,48,-88,176)/125$ em ordem temporal, norma 1 igual a 2,584 e erro absoluto **inferior a 0,000048684** para toda história admissível sob essas premissas. A fórmula dispensa o ajuste dos parâmetros. A garantia usa a cinética para limitar o resto. Só monotonia e continuidade permitiriam em U qualquer valor entre zero e a ponta superior da última banda corrigida.

**Garantia específica de U.** A cúbica dá 0,560995729044445608. A interseção com a faixa de grau quatro é válida sem independência. O limite inferior vem do grau quatro e o superior da cúbica. Arredondando para fora,

$$
\boxed{S(0{,}46)\in[0{,}56095416,\,0{,}56104085]},\qquad
\widehat S=0{,}560997505,\qquad |\widehat S-S(0{,}46)|\le0{,}000043345 .
$$

O ponto médio da faixa externa serve a todas as explicações de U. Sua otimalidade não foi demonstrada. A reta erra mais de 0,0001848079 na testemunha 14. Pela dupla 3/14, qualquer ponto erra mais de 0,000008597776685 em algum mundo. O intervalo não certifica a trajetória inteira, nem os pares, nem uma medição bruta futura, que requer fundo, ganho e nova incerteza.

| Instante | Dados e controles disponíveis | O que pode ser feito |
|---|---|---|
| 0 e 2,30 s | Primeiro e segundo brancos. Gatilho, escala e amplitude são premissas externas no ensaio sintético. | Verificar os controles já liberados. |
| 4,50 s | Nono pulso e os dois brancos anteriores. | Calcular a previsão condicional. Nenhuma observação do futuro entra no preditor. |
| 4,60 s | Instante do alvo e do terceiro branco. | Completar a triagem. Se a liberação exige esse branco, a antecedência de 100 ms já se esgotou. |

Para transformar a previsão em ação seria preciso verificar se o último dado ou controle necessário chega a tempo de calcular e transmitir o comando, respeitar o prazo de atuação sem contar a atuação duas vezes e comparar com esperar a leitura direta. Um limiar de decisão precisa ser resolvido pela faixa inteira, com regra de igualdade. Tempo de execução retrospectivo não mede essa latência. Por exemplo, para emitir um alerta antes de 4,60 s seria preciso fixar o limiar e o prazo de recepção do alerta e comparar a decisão com a que se tomaria aguardando o décimo pulso. Se o branco final for indispensável, o alerta antecipado não pode ser liberado com esse protocolo. O benefício exigiria mostrar, por exemplo, que aguardar o décimo pulso perderia uma oportunidade de atuação que o alerta antecipado preservaria.

Cada alvo requer unidades e tolerância próprias. O contraste da taxa média dos canais vale zero em A/C e 0,1482918340331795 em U 3/14. Contraste nulo num par não prova identificabilidade. O platô em toda a caixa é no máximo 0,25. A média das últimas três leituras corrigidas em U, cerca de 0,646, ainda está longe desse limite. O primeiro cruzamento de 0,90 e o máximo de $-dS/dt$ entre 0,50 e 4,50 s exigem provas próprias.

<a id="perspectivas"></a>
## 7. Perspectivas experimentais e precedentes

### 7.1 O que seria preciso antecipar?

O levantamento D1/D10 é parcial. Os dados externos são citados pelos registros de origem. O alcance abaixo é o da documentação examinada, sem nova extração, importação de planilhas ou redistribuição de figuras.

**Dois eventos no aço 3.** Em [Santajuana et al., *Metals* 9, 925 (2019), PDF v2, §3.4, Tabela 4 p. 11 e Fig. 7 p. 13](https://doi.org/10.3390/met9090925), o patamar durou 2.000 s a 400 °C. A difração simultânea situou a chegada a 70% de ferrita bainítica em **630 s**. A fração no patamar foi 72 ± 1%. A taxa de variação relativa do comprimento atingiu **4% do próprio pico**, na descida, em **653 s**. A diferença de 23 s compara critérios. O percentual de taxa não é fração de fase nem tolerância de previsão. No aço 1 a 300 °C, o critério de taxa deu 694 s contra 700 s da referência. Nas sete linhas a diferença varia de −6 a +4.458 s. Nem a direção da diferença é garantida.

Um alvo experimental possível seria o instante de cruzamento descendente. Faltam uma regra de reconhecimento do pico com os dados disponíveis naquele instante, filtro, tratamento de novos cruzamentos, calibração e prazo de comando. [Basso et al. (2021), §3.2, Fig. 6 e declaração de disponibilidade](https://doi.org/10.3390/met11020220) aplicam o critério de 4% e informam a indisponibilidade dos dados brutos e processados. [N. E. Tenaglia, D. O. Fernandino e A. D. Basso, *Fracture and Structural Integrity* 71, 80–90, publicação online em 2024, fascículo de 2025, Fig. 3 e Tabela 1](https://doi.org/10.3221/igf-esis.71.07) documentam transformação incompleta em 360 min a 230 °C. Essas observações permitem discutir duração do tratamento e programação de um ciclo posterior. O levantamento não demonstra benefício de antecipar uma ordem em 100 ms.

**Comparação entre técnicas.** [L. Guo, H. K. D. H. Bhadeshia, H. Roelofs e M. I. Lembke (2017), *Materials Science and Technology* 33, 2147–2156, §2 e Figs. 2–5](https://doi.org/10.1080/02670836.2017.1353669) confrontam dilatação e difração. No recorte do [arquivo dos autores](https://www.phase-trans.msm.cam.ac.uk/2017/kinetics.html), `Synchrotron_DESY.zip`, `8182_dilatometry.xlsx`, aba `400_1`, K3:M6001 contêm 5.999 registros de tempo, temperatura e dilatação. A coluna N mede o tempo desde o primeiro registro selecionado e O expressa a mudança relativa de comprimento em relação a esse registro. Há 5.958 pares em N:O e faltam 41 ao fim. Para usar esses dados no modelo seria preciso justificar a origem cinética do tempo, o comprimento de referência e a conversão de dilatação em sinal. Resolução temporal de 1 ms, intervalos de 48,034 a 50,781 ms e difração a cada 270 ms descrevem três coisas diferentes.

O manuscrito e o programa divergem em 5 e 10 °C/s na rampa. O coeficiente de expansão da austenita publicado, $2{,}27\times10^{-5}$ °C⁻¹, difere de $2{,}8236\times10^{-5}$ K⁻¹ na célula B3 de `bainite_vol_fraction_calculated_from_strain.xlsx`, Sheet1. A divergência de rampa afeta a reconstrução da história térmica. A escolha do coeficiente afeta a conversão de comprimento em fração de fase. Parte das conversões excede a fração por difração. Uma discrepância entre técnicas, sozinha, deixa indeterminadas as parcelas de viés e flutuação do erro. A leitura do arquivo foi parcial. A identidade com o [depósito Cambridge, Bhadeshia HKD, Guo L, Roelfs H e Lembke MI, 10.17863/CAM.17141](https://doi.org/10.17863/CAM.17141) permanece NÃO VERIFICADO. O registro dos dados traz Roelfs e o artigo, Roelofs. A indicação CC BY 4.0 do depósito, ressalvadas exceções, não foi estendida aos arquivos do grupo. Não se infere sincronismo quadro a quadro, banda de erro, repartição entre viés e variação nem fase no patamar a partir da medição após resfriamento.

**Três registros MAP** completam as cinco fontes do catálogo com Guo e Santajuana.

| Registro, descrição e versão documental | Séries | Restrição |
|---|---|---|
| [S. B. Singh e H. K. D. H. Bhadeshia, MAP_DATA_BAIN_MECH_MAT](https://www.phase-trans.msm.cam.ac.uk/map/data/materials/bainmechmat-b.html), dados de 1997 | 11 de deformação radial | Pré-deformação variável, sem registro em zero. |
| [C. Capdevila e C. García de Andrés, MAP_DATA_FORGING_ISO](https://www.phase-trans.msm.cam.ac.uk/map/data/materials/forging-b.html), 1999 | 6 de dilatação em mm | Grãos e temperaturas distintos. |
| [E. Girault, MAP_DATA_BAINITE_ISO](https://www.phase-trans.msm.cam.ac.uk/map/data/materials/bainiso-b.html), dados de 1997, descrição de 1999 | 3 de bainita em % | Fração inferida, sem série de comprimento e conversão correspondente. |

As datas são dos membros ou pacotes examinados. A permissão de redistribuição dos três conjuntos MAP permanece NÃO VERIFICADO. Os registros consultados de Santajuana, Basso e Tenaglia indicam [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Não foram incorporados dados, figuras ou tabelas desses artigos.

As 20 séries dos três conjuntos MAP são heterogêneas. As fichas instrumentais não estabelecem o erro da corrida. Não há correspondência validada entre $S$, comprimento, fração de fase e derivada, nem referência experimental dos quatro parâmetros. Uso industrial e transferência da certificação matemática continuam em aberto.

### 7.2 Como situar os resultados

A contribuição em exame é quantitativa para estas curvas, histórias e controles. Os registros bibliográficos seguintes localizam precedentes relevantes, sem reivindicação de prioridade.

* **Erro comum e inversão.** [Dechter, Meiri e Pearl (1991), Teorema 3.1](https://doi.org/10.1016/0004-3702%2891%2990006-6) tratam restrições de diferenças. [Althoff, Stursberg e Buss (2010), Teorema 7](https://doi.org/10.1016/j.nahs.2009.03.009) e [Althoff e Frehse (2016), Lema 1](https://doi.org/10.1109/CDC.2016.7799418) dão ferramentas geométricas para essas projeções. [Jaulin e Walter (1993), (1)–(4) e §5.1](https://doi.org/10.1016/0005-1098%2893%2990106-4) tratam inversão por intervalos. Em [Bento, Bonnifait e Nunes (2017), (3)](https://doi.org/10.1016/j.trc.2017.01.002) o deslocamento é comum entre satélites numa época. [Gottu Mukkula e Paulen (2017), (14) e (16)](https://doi.org/10.1016/j.compchemeng.2017.01.029) já vinculam candidatos extremos por uma realização geradora comum. Em A03 o cálculo decisivo é a separação estrita entre as garantias da §4.2.
* **Cobertura e pior erro.** [Drevelle e Bonnifait (2011), Figs. 2 e 8](https://doi.org/10.1007/s10291-010-0195-3) documentam perda da verdade sem vazio. [Y. Li et al. (2024), eq. 4 e nota 5 da v2](https://arxiv.org/abs/2309.14648v2) discutem o risco de adotar o menor limite compatível. Até a família afim $f_{xi}=0{,}5+Ex(i-1)/8$, $0\le x\le1$, exibe o fenômeno. Com $y=f_1$, o gerador $x=1/2$ cabe no erro livre e o ajuste constante exige $1-x\le2\eta/E$. A04 e A05 quantificam esse problema na curva de dois canais. Para os limites métricos ver [Gottschling et al., edição publicada, Teorema 3.1, (8)–(10)](https://doi.org/10.1017/S0956792526100527), correspondente ao [Teorema 3.4 na v2](https://arxiv.org/abs/2311.16898v2).
* **Aquisição e cronologia.** A contagem por blocos tem antecedente em [Snir (1985), §2, Teorema 2.2](https://doi.org/10.1137/0214051). [Console, Picardi e Theseider Dupré (2003), §5.1](https://m.aaai.org/Papers/JAIR/Vol19/JAIR-1914.pdf) tratam decisões com datas, e [Filtser e Filtser, v1, pp. 12 e 24](https://arxiv.org/abs/2007.10898v1), blocos consecutivos e raios. [Casini, Garulli e Vicino (2012), §5](https://doi.org/10.1016/j.automatica.2012.08.016) exploram respostas quantizadas no desenho escalar. [Niu, Shen e Yong (2026), *Automatica* 190, 113067, §§2.2–4.4](https://doi.org/10.1016/j.automatica.2026.113067) usam partições adaptativas para discriminar modelos afins discretos. A leitura posterior do artigo complementa o resumo inicial. Projetar uma excitação e escolher datas de leitura são ações distintas. Em Q é preciso verificar o contínuo, os empates, os pareamentos e a precedência dos cortes. Acesso integral a [Denis-Vidal et al. (2019)](https://doi.org/10.1109/CDC40024.2019.9030003) e [Walz et al.](https://doi.org/10.1016/j.compchemeng.2017.12.016) permanece NÃO VERIFICADO.

<a id="quadro"></a>
## 8. Quadro científico de evidências

Cada ID designa uma proposição com suas condições. A coluna **Prova** remete às seções desta nota, ao [guia](REPRODUCAO.md) ou às [erratas](ERRATAS_E_LIMITES.md). Em **Artefato**, os nomes localizam o registro de origem, sem afirmar que o arquivo acompanha a edição. As referências externas completas estão nas §§1 e 7.

* **D** indica demonstração sob as premissas enunciadas. **DC** indica demonstração condicionada a uma prova anterior, inclusões numéricas ou certificados.
* **R** indica reprodução registrada no desenvolvimento, limitada ao procedimento descrito. **L** identifica constatação documental ou dado de desenvolvimento. **H** identifica hipótese e **O** opção de protocolo ou interpretação. Em combinações, as marcas qualificam aspectos diferentes da mesma linha. R junto a um ID é uma classe de evidência. No texto matemático R designa a referência sintética.
* A base está na v5, com fontes TeX do manuscrito e do suplemento. **L/** designa a coleção `05/local05/` de L05.3, salvo a tentativa L05.2. A definição de R é herdada de L05.1. A memória 07B é `03_memoria_tecnica.md`. Os relatórios de instrumentação, decisão, erros A02 a A04B, aquisição, previsão e documentação bibliográfica usam os registros v1.0. Em A05, a prova é identificada pelas seções e o comparador pelo candidato v0.1. Para auxiliares sem versão própria usa-se o nome, o trecho e a associação ao resultado do recorte de 27/12/2026.
* O [guia §4](REPRODUCAO.md#ensaios) relaciona os ensaios com reprodução limpa local e identifica seus insumos e alcance. Linhas dependentes de arquivos ausentes têm leitura documental ou evidência herdada conforme a tabela. Falta de cobertura de uma árvore suspende o teto global dependente. Uma testemunha pontual conferida separadamente conserva seu alcance. Revisão humana especializada e validação física permanecem pendentes.

**Como ler a última coluna.** A natureza da evidência e a disponibilidade são independentes. D descreve uma demonstração sob premissas no trabalho de origem, sem atestar conferência independente. “Texto” significa que a nota ou as erratas trazem o argumento ou a regra. “Herdado” indica que a prova, o certificado ou a fonte completa está fora da edição e sua validação integral local é NÃO VERIFICADO. Os nomes dos ensaios identificam apenas a parte executável. “Registro” designa uma conferência do extrato. “Parcial” limita o ensaio ao aspecto especificado. Para V5-02 a cisão da §1.2 prova aqui a obstrução a expoente maior que 1/2. A estimativa superior e os postos quatro e cinco vêm da v5. A decisão por diâmetro em BC02-01 é uma consequência direta da definição, distinta do fundamento da triagem.

### 8.1 Base, protocolo e piloto

| ID e evidência | Premissa | Enunciado | Prova | Artefato | Resultado esperado | Alcance | v1.0.0 · fonte ou ensaio |
|---|---|---|---|---|---|---|---|
| **V5-01** · D | Base geral, igualdade num aberto | A curva identifica os dois pares | §1.2, reflexão e termo logarítmico | v5 §3, MS01.tex L54–101 | Igualdade módulo troca | Inclui multiplicidade, exclui capacidade zero | Herdado · v5 |
| **V5-02** · D | Base geral | Estabilidade uniforme e regularidade local | §1.2, postos 4 e 5, cisão | v5 §4, MS01.tex L103–183 | Expoente ótimo 1/2 | Lipschitz local só fora da coincidência | Texto · cisão. Herdado · teto e postos |
| **V5-03** · D | Nove tempos internos genéricos | Ganho positivo | §1.2, incidência e compacidade | v5 §5, MS01.tex L187–230 | Aberto denso de medida plena | Constante da grade | Herdado · v5 |
| **V5-04** · DC | Caixa, seis tempos distintos | Toda sêxtupla tem ganho, há aberto ambíguo de cinco | §1.2, determinante simples, Hermite e contagem de zeros | v5 sampling.tex L19–35, 209–377, suplemento S4 | Seis é o mínimo genérico | Requer sinais intervalares, inclusive 307 células e cinco grupos | V5 · registro. Herdado · S4 |
| **V5-05** · DC | Nove inteiros da v5 §6 divididos por 10⁹ | Limites de raios fixo e livre | §3.2, testemunhas e cobertura | v5 c1.tex L1–40 e 51–91, C1 | Tetos 0,039235890 e 0,019623693 | C1 herdado, raio difere de diâmetro | Herdado · C1. L05 registra a tentativa S6 |
| **V5-06** · L | Cada δ fixo em (0,1) | Extensão dos resultados de estabilidade e amostragem genérica | §1.2, postos e momentos logarítmicos | v5 ranks.tex L1–35, moments.tex L1–7 | Expoente 1/2 e nove tempos | Janela recalculada, sem uniformidade em δ | Herdado · v5 |
| **V5-07** · DC | Subjanelas precoce e tardia da §1.2 | Ganho comparável ao produto mínimo de lacunas | Diferenças divididas e núcleo realizável | v5 windows.tex L1–94, window_checks.tex | Limiares 5 e 6, risco da §1.2 | Condicional a S4, sem extrapolar a códigos | Herdado · v5 e S4 |
| **A01-01** · H+D | Relógio linear, fundo afim | Só aparecem os produtos Gq e caⱼ | §2, reescalas e pré-início | A01 L6–45, BC02 §3 | Necessidade de escala externa para separar fatores | Identificação conjunta com fundo livre em aberto | Texto |
| **BC02-01** · O+D | Controle válido, uma calibração por solução | Conclusão exige testemunha e teto | §2, definição de D e triangular | BC01 L7–35, BC02 §§3–4 | D ≤ 0,05 e erro ≤ D se coberto | Separação requer ainda piso interno positivo | Texto |
| **BC02-02** · D | A/B na banda 10⁻⁴ | Abstenção pelo diâmetro | §2, cisão e intermediário | BC02 §4 L125–134 com errata §1 | D ≥ 0,051, ponto a 0,0255 dos dois | Corrigir leitura de impossibilidade pontual | AC · prova racional e texto |
| **BC02-03** · D+O | 14 uniformes independentes ou perdas independentes de 20% | Planejamento de cobertura e passagem | Produto ou soma binomial, erratas §2 | BC02 L84–86, 169–184 | 95% conjuntos antes da seleção ou teto de 91,4358272% | Hipóteses diferentes das séries determinísticas | L05 · parcial, soma binomial |
| **BC02-04** · O | Eventual comparação pareada com nove aquisições | Manter critérios e denominador explícitos | Erratas §2, discordâncias por tentativa | BC01 L13–35, BC02 §5 | Metas provisórias de 80%, 93%, 5%, 1% | Sem estimativa de eficácia ou economia | Texto |
| **F-01** · DC+R | T, nove bandas digitais fechadas de 10⁻¹² | A proposta 2 explica F | §3, resíduos e duas permutações | L/r1/F/dados.json, ajuste.json, L/c2/F_256.json | Resíduo < 7,507 × 10⁻¹⁶, erro ≈ 2,51705 × 10⁻¹² | Pontuação posterior com R | F e PONTOS |
| **F-02** · DC+R | Mesmo F, domínio inteiro | Diâmetro e separação certificados | §3, menores e casco | 07B/nos_F.csv e exclusoes.csv, memória §E, L/c2/F_128.json | 223 nós, 172 descartes, D < 0,000684, s mínimo > 0,7470 | Inclui diagonal, depende das inclusões | F |
| **F-03** · R | Mesmos centros digitais | Segunda base fecha F e FT está contido em F | §3 e erratas §2, inclusão | L/METODO.md L27–38 e 89–95, 07B memória L95–101 | L05.2 deixa 272 vivas, FR repete F | FT com raio 10⁻¹⁵, sem ganho estrito provado | Texto e registro L05 parcial |
| **L05-01** · R | G, B e L isolados, raio 10⁻¹⁵ U | Tetos do registro | §3.1, teste de testemunhas | L/METODO.md L50–61, 07B/contraprovas.log L8–25 | D abaixo de 0,005633, 0,002827 e 0,02948 | Cobertura global alternativa pendente | L05 · registro parcial. Tetos herdados |
| **L05-02** · R | Propostas rápidas em FT, G, B, L | Oito falsos positivos locais | Erratas §2, limite inferior do resíduo | L/discrepancias.csv L2–9, 07B/contraprovas.log L4–22 | Oito exclusões nas duas precisões | Nenhuma dessas propostas foi escolhida | L05 · registro |
| **L05-03** · DC+R | AC, U e Q originais | Dois viáveis impedem conclusão | §3.1 e erratas §2, pares 4/8, 0/1 e 3/6 | 07B/contraprovas.log L26–33, L/c2 | D acima de 0,17854, 0,06016 e 0,06986 | Em U e Q esses pares não bastam para impedir ponto livre | Herdado · pares originais. L05 registra desfechos |
| **L05-04** · DC+R | S6, nove bandas da v5 | Falha local e teto condicional externo | §3.2, duas vezes o raio livre | 07B memória L108–112, v5 c1.tex L5–12 | 2.532 vivas, D ≤ 0,039247386 sob C1 | C1 integral não refeito por 07B | Herdado · C1. L05 registra a tentativa S6 |
| **L05-05** · L+R | Sete séries principais, R reutilizada | Preservar desfechos por cenário | §3.1, classificação após selagem | L/tabelas/contagens.csv L1–17, L/METODO.md L99–103 | Quatro corretas, duas inconclusivas, uma recusa | Uma série por cenário, sem taxa populacional | L05 · registro |
| **L05-06** · L+R | Diagnósticos e F anterior | Distinguir vazio, recusa e interrupção | Erratas §2, uniões sem duplicação | L/tabelas/contagens.csv L2–11, 07B/contraprovas.log L40–54 | X6 em ambas, INT, S6 e L05.2 só na ampliada | Interrupção sem decisão de mérito | L05 · registro |

### 8.2 Confiabilidade

| ID e evidência | Premissa | Enunciado | Prova | Artefato | Resultado esperado | Alcance | v1.0.0 · fonte ou ensaio |
|---|---|---|---|---|---|---|---|
| **A02-01** · DC | U histórico, ajuste constante | Nenhuma configuração passa | §4.1, contraste de soma zero | L/r1/U/dados.json, A02/PROVA.md L77–91 | 253 caixas, zero sobrevivente | U livre continua inconclusivo | A02 |
| **A02-02** · DC | Todas as histórias constantes de R | Contraste entre ajustes constante e livre | §4.1, intercepto e P± | A02/PROVA.md L93–124, HISTORIAS.md L28–52 | D < 0,002816 contra D > 0,12923985 | Gerador fixo, livre com continuação no mesmo desvio de R | A02 |
| **A03-01** · D | Viés comum não observado | Pico e oscilação equivalem à viabilidade | §4.1, interseção de intervalos | A03/PROVA.md L26–60, 07F, Modelo e derivação | Inclusão crescente e cobertura se μ ≤ λ | Com viés prescrito refazer o teste | Texto |
| **A03-02** · DC+R | R fixo, μ = 0, varia λ | Garantia uniforme e contraexemplo | §4.2, árvore R e f50/f51 | A03/R.json, PROVA.md L130, 07F/saida.txt L67–71 | 0,0265 garante, 0,027 refuta | Transição aberta entre os cortes | A03 e texto |
| **A03-03** · DC+R | R fixo, μ = λ, mesmo vetor gerado | Garantia mista estritamente menor | §4.2, corte conjunto e R/m5 | A03/P.json, conjunto.json, testemunhas.txt L77–84, 07F.1–2 | 0,0257 garante, 0,02618 refuta | P isolada insuficiente, transição aberta | A03 e texto |
| **A03-04** · DC | T, cada história constante de R | D > 0,05 desde 0,056 | §4.2, escolha por sinal | A03/PROVA.md L132, testemunhas.txt L85–86 | hi ou lo viável com R | Extensão própria, fora do contraexemplo de 07F | Herdado · A03 |
| **A03-05** · DC+R | Dados de U fixos | Vazio, região estreita e inconclusão | §4.3, exclusões e u0/u5 | A03/U.json, V.json, 07F/saida.txt L88–94 | Cortes 0,3527, 0,3529, 0,3571 e 0,3579 | Duas lacunas, R fora da região estreita | A05 · parcial, cortes usados em 0,355 |
| **A03-06** · DC | Centro livre, U viável ou famílias de R | Centros de caixas e obstrução | §4.3, meias diagonais, f100/f101 | A03/H.json, C.json, testemunhas.txt L69–76 | Garantias até 0,366, 0,0532 e 0,0266 | Viabilidade do centro em aberto, H/C fora de 07F | Herdado · A03 |
| **A03-07** · DC | U, 0,3679 ou entrada de R | Dois pisos de pior erro | §4.3, triangular nos pares u0/u10 e u0/R | 07F/saida.txt L95–101, A03/testemunhas.txt L4–7, A04/conferencia_inteira.txt L72–73 | > 0,051060885 e depois > 0,1622998 | Segunda dedução usa o par com R | Herdado · A03 |
| **A04-01** · DC+R | λ = 0,3529, geração livre | Coberturas opostas com entrada igual | §4.4, oscilação de u0 e R | A04/PROVA.md L76–86, L/r1/U/dados.json | Diagnóstico binário falha em um mundo | Abstenção sobre esta entrada | Texto e inclusões herdadas |
| **A04-02** · DC | U de 0,3529 a 0,3571 | Todos os viáveis erram contra R | §4.3, duas associações no casco | A03/PROVA.md L110, A04/conferencia_inteira.txt L72–75 | Distância > 0,278 pelo casco | Só triangular via u0 dá > 0,2767976 | A05 · casco e distância. Intervalo pela nota |
| **A05-01** · DC+R | λ = 0,355, R e controles fixos | Bola inteira estreita com verdade excluída | §4.5, viés único e transporte | A05, prova §§1–2, saida.txt L54–88 | Até 2,1 × 10⁻⁸ U, D < 0,047802 e d > 0,278 | Só variam as leituras | A05 |
| **A05-02** · DC | Evento vazio | Cercar o primeiro ínfimo | §4.5, u0 e 12 subcaixas de V | A05/saida.txt L54–88, 112–128, 169 | De 2,1022441196 a 2,145 em 10⁻⁸ U | Ínfimo exato e realização em aberto | A05 |
| **A05-03** · DC | V não vazio e D > 0,05 | Cercar o segundo ínfimo | §4.5, 109 exclusões e u0/u5 | A05/saida.txt L72–76, 129–142, 170 | De 2,149 a 2,89 em 10⁻⁸ U | Sem diâmetro para o vazio, ínfimo exato em aberto | A05 |
| **A05-04** · DC | Readmissão de R | Mínimo atingido e ordem estrita | §4.5, contato nos pulsos 7 e 8 | A05/saida.txt L156–171 | ≈ 2,810601167282894 × 10⁻⁶ U | Direções distintas permitidas | A05 |
| **A05-05** · L | Comparador histórico v0.1 | Sucesso aparente não garante identidade | Guia §5, inspeção do ramo final | A05/verificar.py histórico L217–234 | OK possível sem referência ou com divergência no legado | O fluxo integrado exige comparação estrita e foi testado com controles negativos | Legado herdado. Controles de A05 |
| **A04B-01** · D+DC | Par u0/R, λ = 0,3529 | Zero, leitura ordinária e branco falham | §4.6, média e viés gerador comum | A04B/PROVA.md L67–92 | Resposta comum possível em toda a janela | Decidir pertinência ao conjunto anterior | Texto e inclusões herdadas |
| **A04B-02** · DC+R | Referência independente de mesma amostra | Uma leitura basta com bandas disjuntas | §4.6, lacuna decrescente | A04B/PROVA.md L94–138, saida.txt L73–80 | Raio 10⁻⁶ U serve a 4,55 s e falha a 4,60 s | Necessidade exige respostas realizáveis | Texto e inclusões herdadas |

### 8.3 Informação e aquisição

| ID e evidência | Premissa | Enunciado | Prova | Artefato | Resultado esperado | Alcance | v1.0.0 · fonte ou ensaio |
|---|---|---|---|---|---|---|---|
| **II-07-01** · D | A/C, banda livre 10⁻⁴ | História comum em J | §5.1, parábola e vértice | Prova §5.1, 07/02_saida_verificacao.txt L4 | Máximo 4/83121, piso pontual 0,0554 | Vale até com adaptação | AC · prova racional e texto |
| **II-T06-01** · DC+R | U, propostas 3 e 14 | Continuações indistinguíveis | §5.1, velocidade exata e secantes | 06/PROVA.md L51–69 e 73, saida_192.txt | Pior erro > 0,219886 | Inclui 54 folhas e a folha final | A02 · contraste em J. Partição histórica externa |
| **II-07C-01** · D | Derivada em z | Retirar duas desigualdades auxiliares | §5.1 e erratas §3, x = 1/4 | 06/PROVA.md L71, 07C/revisao.txt L45 | Coeficiente 2,26 nas taxas selecionadas e curvatura < 28 | Na caixa inteira dividir em x = 0,01 | Texto |
| **II-T06-02** · DC | Q, par 11/14 | Uma consulta separa | §5.2, margens das células | 06/PROVA.md L75–92, L/r1/Q/dados.json | 66101 e 66099 em 4,60 s | Só para o par | Herdado · par 11/14 |
| **II-07C-02** · DC | Q, lista de 16 | Duas extras são mínimas na lista | §5.2, tripla e quatro grupos | 07C/finite.txt, complete.txt, revisao.txt | 4,527 e 4,600 s, raio livre máximo ≈ 0,04074828 | 6/G refutam a extensão | Lista herdada. Q · colisão 6/G |
| **II-06B-01** · DC+R | Q, cinco hipóteses | Ordem contínua, amplitude menor que H | §5.3, derivadas e extremos | 06B/pontos.json, 07D/independente_256.txt L18–24 | 10, A, B, 6, G nessa ordem | Vizinhos distantes, nem todo par | Q |
| **II-07D-01** · D+DC | Todo V_Q, centro livre | Necessidade de 3 adaptativas ou 4 fixas | §5.3, blocos contíguos | 07D prova §§1–2 e 06B/PROVA.md | Pisos > 0,06308518638 ou > 0,05672992575 | Com o passado e orçamento reduzido especificados | Q · dados geométricos e prova no texto |
| **II-07D-02** · DC+R | Só as cinco, relógio exato | Separação exata com 3 adaptativas ou 4 fixas | §5.3, árvore em ordem temporal | 07D/confronto.txt L7–41 | Cortes 32, 40, 44, 60 | Outras estratégias em aberto. Contraexemplo na §5.3 | Q · cinco e colisão 6/G′ |
| **II-07E-01** · DC+R | Centro em V⁺ ou mais restrito | Piso estrito acima do livre das cinco | §5.4, exclusões por Bernstein | 07E/independente_256.txt e prova §§1–3 | Excede a raiz de dᵢ²/4 + 10⁻¹² | Diferença entre ótimos globais em aberto | Q · parcial, pontos médios. Bernstein herdado |
| **II-07E-02** · D | Membro da folha nas cinco | Raio ótimo nos três orçamentos reduzidos | §5.4, vizinho e cobertura por G | 07E, prova L50–59, 07D/confronto.txt | d(6,G) ≈ 0,11345985 | Restrição de lista | Q · dados geométricos e prova no texto |
| **II-09A-01** · D | Folhas alcançáveis | Critério de diâmetro e limite do teste de pares | §5, triangular e triângulo | 09A/PARES_E_CORTES.md L35–58 | Para ponto livre exigir interseção comum | Exemplo abstrato | Texto |
| **II-09A-02** · DC | Q, erro livre futuro antes do código | 10 e A_Q podem persistir | §5.5, média admitida | 09A/PARES_E_CORTES.md L61–120, conferencia.txt L35 | Desde 1,063743 × 10⁻⁶ U, piso > 0,06777867 | Sem limiar exato | Herdado · 09A |
| **II-09A-03** · DC | Cinco, novos disparos ideais | Cruzar bordas com a média dos vizinhos | §5.5, meias lacunas | 09A/PARES_E_CORTES.md L121–171, conferencia.txt L35–47 | 6,85 e 5,87 em 10⁻⁷ U, árvore e fixas | Não em qualquer hora das faixas | Herdado · 09A |
| **II-09A-04** · DC | Caixa sem histórico, H fixo, N consultas fixas | Ordem de diâmetro e risco | §5.5, seis saltos e cisão | 09A/TRANSFERENCIA.md §§4–5, v5 S4 | Θ(1/√N) condicional ao ganho | Paga-se a malha, sem constante prática | Texto e ganho herdado |
| **II-09A-05** · DC+H | V_Q com passado, agenda fixa | Distinguir diagonal interior e afastamento uniforme | §5.5, segmento em G | 09A/TRANSFERENCIA.md L103–161 | Ω(1/N) e O(1/√N) em 09A. Θ(1/N) sob as hipóteses da §5.5 | Requer ganho e regularidade da v5 para o teto linear | Q · segmento e diagonal. Teto condicional à v5 |

### 8.4 Previsão, perspectivas e precedentes

| ID e evidência | Premissa | Enunciado | Prova | Artefato | Resultado esperado | Alcance | v1.0.0 · fonte ou ensaio |
|---|---|---|---|---|---|---|---|
| **III-G01-01** · DC+R | Banda de U, T e controles exatos | Erro uniforme da cúbica | §6, pesos e resto nos cantos | G01/PROVAS.md §§3–5, controle_02.txt | Erro < 0,000048684 | Só S em 4,60 s | G01 |
| **III-G01-02** · DC+R | U histórico | Interseção de duas faixas | §6, graus 3 e 4 | G01/execucao_01.txt L12–13 e 78–79, fecho.txt | 0,560997505 ± 0,000043345 | Toda explicação de U, sem ótimo alegado | FECHO com G01 |
| **III-G01-03** · L+O | Cronologia dos controles | Distinguir cálculo e liberação | §6, brancos disponíveis | L/r1/U/dados.json L51–95, G01/triagem.py | 100 ms nominais, último branco no alvo | Sem benefício operacional demonstrado | Texto e FECHO · liberação |
| **III-G01-04** · DC+O | Outros alvos, A/C e U 3/14 | Pisos dependem do alvo | §6, contrastes e produto final | G01/PROVAS.md L9–56 | Taxas médias com contrastes 0 e 0,1482918340331795 | Nenhuma precisão universal | Texto e registros herdados |
| **III-D1-01** · L | Cinco fontes condicionais | Distinguir grandezas e condições | §7.1, catálogo por registro | MAP, descrições dos três conjuntos citados | 11 + 6 + 3 séries MAP | Catálogo parcial, sem réplicas homogêneas | Documental · fontes externas |
| **III-D10-01** · L | Aço 3 a 400 °C | Fase e taxa marcam eventos distintos | §7.1, contraste com aço 1 | Santajuana et al., PDF v2, Tab. 4 e Fig. 7 | 630 s e 653 s, diferença +23 s | Não representa ganho de prazo | Documental · fontes externas |
| **III-D10-02** · L | Arquivo parcial dos autores | Delimitar sincronismo e conversão | §7.1, horários e campos | Guo et al., §2, Figs. 2–5, aba 400_1 | 5.999 linhas, 41 sem o par derivado | Equivalência com depósito não verificada | Documental · fontes externas |
| **III-D10-03** · L+O | Decisão experimental prospectiva | Cruzamento de taxa como hipótese | §7.1, contraste entre ciclos e prazos | Basso et al., Fig. 6, Tenaglia et al., Fig. 3 e Tab. 1 | Sem requisito causal de 100 ms documentado | Busca delimitada, sem impossibilidade física | Documental · fontes externas |
| **BIB08-01** · L+O | Problema de cortes ordenados | Distinguir antecedentes da instância Q | §7.2, confronto de hipóteses | Snir T. 2.2, Console §5.1, Filtser v1, Casini §5 | Contagem e raios com precedentes | Cronologia e curvas requerem prova própria | Documental · fontes externas |
| **BIB08-02** · L | Modelos afins discretos | Leitura posterior complementa a inicial | §7.2, tipo de ação | Niu, Shen e Yong §§2.2–4.4 | Partições adaptativas documentadas | Sem redução integral a Q | Documental · fontes externas |
| **BIB08B-01** · L+O | Erro limitado e realização comum | Delimitar o que A03 especializa | §§4.1–4.2 e 7.2 | Jaulin e Walter (1)–(4), Gottu Mukkula e Paulen (14), (16) | Projeção e inversão com antecedentes | Prioridade não verificada | Documental · fontes externas |
| **BIB08B-02** · L+D | Ajuste estreito e cobertura | Fenômeno também em modelo afim | §7.2, subtração dos extremos | Drevelle e Bonnifait Fig. 8, Li et al. (4), Gottschling T. 3.1 | Verdade excluída com conjunto não vazio | A comparação afim não certifica U | Documental · fontes externas |

[Voltar ao início](README.md) · [Exemplos e dependências](REPRODUCAO.md) · [O que as erratas alteram](ERRATAS_E_LIMITES.md)
