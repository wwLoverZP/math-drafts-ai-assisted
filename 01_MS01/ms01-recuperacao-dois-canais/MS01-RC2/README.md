# Recuperação certificada, confiabilidade e limites de informação em modelos de transformação de dois canais

**MS01 · Candidata RC2 para avaliação · 27 de dezembro de 2026**  

Edição de pesquisa com dados sintéticos. Circulação restrita à avaliação autorizada. O título é provisório. Comece por esta página. Para conferir o pacote, siga o [roteiro na raiz](REPRODUCAO.md) e mantenha a execução fora da árvore recebida.

Uma única curva combina o efeito de duas transformações. Cada uma tem uma taxa e uma capacidade. Se recebemos nove leituras imperfeitas, conseguimos recuperar **as duas associações entre taxa e capacidade**? Como decidir quando suspender a resposta? E o que uma leitura adicional permitiria distinguir?

## O que se quer recuperar

Na base MS01 v5, §3, (1)–(5), o sinal normalizado é

$$
S_\theta(z)=m_\theta(z)/q=(1-e_1 X(a_1z))(1-e_2 X(a_2z)).
$$

A função conhecida $X$ mede progresso e vale 1 após a saturação. Conhecemos o relógio $z$, a amplitude $q>0$ e o expoente comum. O parâmetro é o multiconjunto de dois pares $(a_j,e_j)$. Trocar os canais inteiros preserva o sinal. É permitido repetir um par. Para medir o erro $d$, tentamos os dois pareamentos, calculamos em cada um a maior distância euclidiana entre pares e escolhemos a menor das duas máximas.

No piloto, nove pulsos vão de 0,50 a 4,50 s em passos de 0,50 s. A escala temporal, o gatilho, a amplitude e os brancos são controles externos. Cada explicação tem de satisfazer todas as leituras retidas com uma calibração comum admissível. Chamamos de $V$ o conjunto dessas explicações e de $D$ seu diâmetro em $d$. A regra provisória BC02 pede triagem válida, pelo menos seis tempos úteis distintos, uma solução certificada e prova de $D\le0{,}05$ para concluir.

## Um exemplo que dá certo

Em **F**, as nove leituras normalizadas têm raio digital $10^{-12}$ e nenhum ruído analógico. A busca fornece uma solução. O certificado numérico cobre também as alternativas e dá **$D<0{,}000684$**. Os dois canais estão separados por mais de 0,7470 em toda solução. A primeira tentativa de certificação esgotou a profundidade disponível. Uma segunda combinação dos pulsos permitiu fechar a prova.

Só depois da escolha se compara a solução com a referência sintética R, cujos pares são (1,23 e 0,63) e (1,91 e 0,94), na ordem taxa e capacidade. O erro observado é cerca de $2{,}52\times10^{-12}$. Esse número descreve uma estimativa. O teto de $D$ vale para todas as soluções desses dados. A garantia sobre a verdade depende de ela pertencer a $V$.

## Três perguntas para acompanhar a leitura

| Pergunta | O que os exemplos permitem afirmar | Onde conferir |
|---|---|---|
| Um conjunto estreito é confiável? | Em U com erro livre, a recuperação ficou **inconclusiva**. Reajustar com uma restrição de erro pode produzir um conjunto estreito que exclui R. | [Estrutura dos erros, cobertura e perturbações](NOTA_CIENTIFICA.md#confiabilidade) |
| Vale a pena medir outra vez? | Em Q, dados os nove códigos observados, garantir erro de até 0,05 mesmo com um centro que possa ficar fora do conjunto compatível exige ao menos três novas consultas adaptativas ou quatro fixas em tempos após 4,50 s e até 4,60 s inclusive. As duas estratégias exibidas bastam nas cinco testemunhas e falham no conjunto completo. A suficiência de outras estratégias com esses orçamentos segue aberta. | [Informação e aquisição](NOTA_CIENTIFICA.md#aquisicao) |
| Ainda se pode prever o sinal? | Em U, os dados até 4,50 s dão $0{,}560997505\pm0{,}000043345$ para o sinal latente em 4,60 s sob controles exatos. O último branco só chega no instante-alvo. | [Previsão e cronologia](NOTA_CIENTIFICA.md#previsao) |

O piloto usou **uma série por cenário principal**, repetindo R. F, G, B e L tiveram recuperação correta no registro, U e Q ficaram inconclusivos e E foi recusado após quatro perdas. A conferência global alternativa de G, B e L continua pendente. Esses sete resultados de desenvolvimento não estimam frequências de acerto.

**Duas correções importam para interpretar os exemplos.** Em BC02, diâmetro acima de 0,05 impede concluir pela regra. Um ponto ainda pode cobrir as duas alternativas. Uma etapa auxiliar de T06 para U e uma desigualdade da derivação preliminar de 07C subestimavam a velocidade de transformação. A [errata](ERRATAS_E_LIMITES.md#velocidade) localiza os dois passos e explica por que a prova principal de U permanece válida.

## Como examinar esta edição

1. A [nota científica](NOTA_CIENTIFICA.md) distingue teoremas da v5, certificados numéricos condicionais e observações de desenvolvimento. O [quadro de evidências](NOTA_CIENTIFICA.md#quadro) indexa 66 enunciados por hipótese, prova, artefato, limite e alcance da verificação local.
2. O [guia de reprodução](REPRODUCAO.md) permite comparar os campos históricos de F, U e Q e seguir as contas impressas. A tabela de ensaios identifica as contas refeitas, os registros aceitos como entrada e os limites de cada verificação.
3. O [registro de erratas e limites](ERRATAS_E_LIMITES.md) explica a correção sobre diâmetro no BC02, a correção de velocidade em 07C e os resultados que dependem de cada verificação.

**O que mudou na RC2.** O [registro de mudanças](ERRATAS_E_LIMITES.md#centros-rc2) descreve os centros de Q, a justificativa do ganho uniforme no texto e a coluna de cobertura do piloto. Mantêm-se os 11 resultados de referência da RC1. O componente `MS01-local-1.1.0` verifica condições adicionais em L05, A02, A03 e Q e registra o nível de cada ensaio. Confira os diagnósticos além das referências.

**Estado da edição.** Instalação local em ambiente novo no Windows 11 x64 com dependência offline. A reprodução externa em ambiente novo, a regeneração integral, a revisão humana especializada, a prioridade científica, a aplicação industrial e a liberação pública permanecem pendentes. Os exemplos são sintéticos. Os estudos de materiais entram como [perspectivas documentais](NOTA_CIENTIFICA.md#perspectivas).

## Autoria, assistência e acesso

A confirmação de 25 de dezembro de 2026 registra autoria individual para o manuscrito MS01 v5 e seu suplemento matemático. O acesso a essa base é restrito nesta etapa. A autoria e as responsabilidades pela expansão, os termos por componente, a citação definitiva e o canal de correções aguardam confirmação dos responsáveis. A edição não inclui licença de distribuição, revisão por pares ou declaração de ausência de conflitos.

A preparação da v5 teve assistência intensiva de ChatGPT / OpenAI Codex, Claude, Gemini e Google Antigravity na exploração matemática, nas verificações computacionais, na organização bibliográfica e na redação de rascunhos. Codex também apoiou a revisão algébrica, as buscas, a edição e o desenvolvimento e teste de verificadores intervalares. Na declaração daquela data, o autor informou que ainda não tinha verificado independentemente todas as demonstrações e que não havia revisão por especialista humano. Os resultados foram apresentados como não confirmados.

Na expansão, houve assistência de IA, incluindo Codex e modelos da família GPT, em cenários sintéticos, argumentos, programas, conferência de certificados, análise de fontes e redação. Codex auxiliou na preparação e revisão dos quatro textos, na conferência dos exemplos, na crítica científica e na montagem e verificação deste pacote. A identificação por trecho é incompleta. Nenhuma ferramenta figura como autora. A [nota](NOTA_CIENTIFICA.md#quadro) registra a natureza da evidência e o [guia](REPRODUCAO.md) delimita o que os programas de trabalho testam. Na passagem da RC1 para a RC2, o Antigravity forneceu pareceres por IA. Codex confrontou as críticas com os registros, revisou as demonstrações selecionadas e adaptou os programas. O controle numérico da RC2 compartilha o inversor e a biblioteca da RC1.

## Como identificar a cópia e relatar um problema

Em pareceres, use **MS01 · RC2**, o título acima, a data desta cópia e o SHA-256 do arquivo `SHA256SUMS` da raiz. Indique o ID da [nota](NOTA_CIENTIFICA.md#quadro), a seção ou o caminho, os dados e as premissas, o resultado observado, o esperado e o impacto. Para falhas de execução, anexe o comando, a versão do ambiente e o primeiro erro, removendo caminhos e dados pessoais. Entregue o relato pelo mesmo canal autorizado da avaliação. A referência pública e o canal permanente de erratas dependem da edição publicada.
