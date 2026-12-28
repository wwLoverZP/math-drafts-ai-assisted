# Recuperação certificada, confiabilidade e limites de informação em modelos de transformação de dois canais

**Willy Winicius · MS01 · v1.0.0**  

Pesquisa com dados sintéticos, apoiada na conferência de registros e no recálculo de resultados selecionados. Para testar a edição, siga o [guia](REPRODUCAO.md) em uma cópia separada. Consulte também [as condições de uso](#termos).

Uma única curva combina o efeito de duas transformações. Cada uma tem uma taxa e uma capacidade. Se recebemos nove leituras imperfeitas, conseguimos recuperar **as duas associações entre taxa e capacidade**? Como decidir quando suspender a resposta? E o que uma leitura adicional permitiria distinguir?

## O que se quer recuperar

Na base MS01 v5, §3, (1)–(5), o sinal normalizado é

$$
S_\theta(z)=m_\theta(z)/q=(1-e_1 X(a_1z))(1-e_2 X(a_2z)).
$$

A função conhecida $X$ mede progresso e vale 1 após a saturação. Conhecemos o relógio $z$, a amplitude $q>0$ e o expoente comum. O parâmetro é o multiconjunto de dois pares $(a_j,e_j)$. Trocar os canais inteiros preserva o sinal. É permitido repetir um par. Para medir o erro $d$, tentamos os dois pareamentos, calculamos em cada um a maior distância euclidiana entre pares e escolhemos a menor das duas máximas.

No piloto, nove pulsos vão de 0,50 a 4,50 s em passos de 0,50 s. A escala temporal, o gatilho, a amplitude e os brancos são controles externos. Cada explicação tem de satisfazer todas as leituras retidas com uma calibração comum admissível. Chamamos de $V$ o conjunto dessas explicações e de $D$ seu diâmetro em $d$. A regra provisória BC02 pede triagem válida, pelo menos seis tempos úteis distintos, uma solução certificada e prova de $D\le0{,}05$ para concluir. Na caixa de referência, a justificativa teórica para seis tempos depende dos certificados de sinais da v5. Mesmo quando há identificação exata, tempos muito próximos podem amplificar o efeito de pequenos erros.

## Um exemplo que dá certo

Em **F**, as nove leituras normalizadas têm raio digital $10^{-12}$ e nenhum ruído analógico. A busca fornece uma solução. O certificado numérico cobre também as alternativas e dá **$D<0{,}000684$**. Os dois canais estão separados por mais de 0,7470 em toda solução. A primeira tentativa de certificação esgotou a profundidade disponível. Uma segunda combinação dos pulsos permitiu fechar a prova.

Só depois da escolha se compara a solução com a referência sintética R, cujos pares são (1,23 e 0,63) e (1,91 e 0,94), na ordem taxa e capacidade. O erro observado é cerca de $2{,}52\times10^{-12}$. Esse número descreve uma estimativa. O teto de $D$ vale para todas as soluções desses dados. A garantia sobre a verdade depende de ela pertencer a $V$.

## Três perguntas para acompanhar a leitura

| Pergunta | O que os exemplos permitem afirmar | Onde conferir |
|---|---|---|
| Um conjunto estreito é confiável? | Em U com erro livre, a recuperação ficou **inconclusiva**. Reajustar com uma restrição de erro pode produzir um conjunto estreito que exclui R. | [Estrutura dos erros, cobertura e perturbações](NOTA_CIENTIFICA.md#confiabilidade) |
| Vale a pena medir outra vez? | Em Q, dados os nove códigos observados, garantir erro de até 0,05 mesmo com um centro que possa ficar fora do conjunto compatível exige ao menos três novas consultas adaptativas ou quatro fixas em tempos após 4,50 s e até 4,60 s inclusive. As duas estratégias exibidas bastam nas cinco testemunhas e falham no conjunto completo. A suficiência de outras estratégias com esses orçamentos segue aberta. | [Informação e aquisição](NOTA_CIENTIFICA.md#aquisicao) |
| Ainda se pode prever o sinal? | Em U, os dados até 4,50 s dão $0{,}560997505\pm0{,}000043345$ para o sinal latente em 4,60 s sob controles exatos. Se a liberação exigir o branco de 4,60 s, a antecedência operacional se esgota. | [Previsão e cronologia](NOTA_CIENTIFICA.md#previsao) |

**Como interpretar a precisão.** As garantias de 2,65% e 2,57% da banda variável foram calculadas para histórias geradas por R, com controles e grade fixos. A primeira admite apenas desvios constantes na geração. A segunda admite variação tanto na geração como no ajuste. Generalizar a outros pares de canais requer outra demonstração. Os percentuais indicam a parcela variável da banda de erro. Eles não medem a probabilidade de recuperar os canais.

O piloto usou **uma série por cenário principal**, repetindo R. F, G, B e L tiveram recuperação correta no registro, U e Q ficaram inconclusivos e E foi recusado após quatro perdas. A conferência global alternativa de G, B e L continua pendente. Esses sete resultados de desenvolvimento não estimam frequências de acerto.

**Duas correções importam para interpretar os exemplos.** Em BC02, diâmetro acima de 0,05 impede concluir pela regra. Um ponto ainda pode cobrir as duas alternativas. Uma etapa auxiliar de T06 para U e uma desigualdade da derivação preliminar de 07C subestimavam a velocidade de transformação. A [errata](ERRATAS_E_LIMITES.md#velocidade) localiza os dois passos e explica por que a prova principal de U permanece válida.

## Como examinar esta edição

1. A [nota científica](NOTA_CIENTIFICA.md) distingue teoremas da v5, certificados numéricos condicionais e observações de desenvolvimento. O [quadro de evidências](NOTA_CIENTIFICA.md#quadro) indexa 66 enunciados por hipótese, prova, artefato, limite e alcance da verificação local.
2. O [guia de reprodução](REPRODUCAO.md) permite comparar os campos históricos de F, U e Q e seguir as contas impressas. A tabela de ensaios identifica as contas refeitas, os registros aceitos como entrada e os limites de cada verificação.
3. O [registro de erratas e limites](ERRATAS_E_LIMITES.md) explica a correção sobre diâmetro no BC02, a correção de velocidade em 07C e os resultados que dependem de cada verificação.

**Origem da edição.** A [revisão da RC4](ERRATAS_E_LIMITES.md#edicao-rc4) atualiza o supervisor, os controles e os textos. O motor de cálculo e os 34 arquivos JSON permanecem idênticos aos da RC3. Consulte o [guia](REPRODUCAO.md) para conferir os dois inventários, separar a cópia de execução e distinguir um teste parcial de uma reprodução completa.

**O que mudou na RC2.** O [registro de mudanças](ERRATAS_E_LIMITES.md#centros-rc2) descreve os centros de Q, a justificativa do ganho uniforme no texto e a coluna de cobertura do piloto. Mantêm-se os 11 resultados de referência da RC1. O componente `MS01-local-1.1.0` verifica condições adicionais em L05, A02, A03 e Q e registra o nível de cada ensaio. Confira os diagnósticos além das referências.

**Alcance.** A regeneração integral, a avaliação externa específica da RC4 e desta edição, a revisão humana especializada e a validação experimental permanecem não verificadas. Os estudos de materiais são [perspectivas documentais](NOTA_CIENTIFICA.md#perspectivas).

## Autoria, assistência e acesso

Willy Winicius é o único autor humano do MS01, de seu suplemento matemático e da expansão. O projeto é pessoal, sem vínculo institucional. A partir das limitações do caso de amostragem estudado inicialmente, o autor formulou as questões sobre engenharia de produção, resfriamento e tratamento térmico, definiu as prioridades e os requisitos dos programas e construiu a infraestrutura de auditoria. Conduziu a revisão, conferiu a maior parte do material com apoio de IA em sessões distintas, confrontou as respostas com os arquivos e decidiu quais correções adotar. A v5 e o suplemento completos ficam fora desta distribuição.

A preparação da v5 teve assistência intensiva de ChatGPT / OpenAI Codex, Claude, Gemini e Google Antigravity na exploração matemática, nas verificações computacionais, na organização bibliográfica e na redação de rascunhos. Codex também apoiou a revisão algébrica, as buscas, a edição e o desenvolvimento e teste de verificadores intervalares. Na declaração daquela data, o autor informou que ainda não tinha verificado independentemente todas as demonstrações e que não havia revisão por especialista humano. Os resultados foram apresentados como não confirmados.

Na expansão, houve assistência de IA, incluindo Codex e modelos da família GPT, em cenários sintéticos, argumentos, programas, conferência de certificados, análise de fontes e redação. Codex auxiliou na preparação e revisão dos quatro textos, na conferência dos exemplos, na crítica científica e na montagem e verificação deste pacote. A identificação por trecho é incompleta. Nenhuma ferramenta figura como autora. A [nota](NOTA_CIENTIFICA.md#quadro) registra a natureza da evidência e o [guia](REPRODUCAO.md) delimita o que os programas de trabalho testam. Na passagem da RC1 para a RC2, o Antigravity forneceu pareceres por IA. Codex confrontou as críticas com os registros, revisou as demonstrações selecionadas e adaptou os programas. O controle numérico da RC2 compartilha o inversor e a biblioteca da RC1. Na RC3, Codex confrontou duas leituras por IA da RC1 com as alterações já incorporadas e revisou a documentação. A primeira tentativa de reprodução externa da RC1 parou na preparação do ambiente.

Na transição para a RC4, o Antigravity avaliou a reprodução e as premissas da RC3. A crítica usou também outra implementação numérica, com cobertura parcial. Codex confrontou os pareceres com os arquivos, reviu cálculos selecionados e adaptou a documentação, o supervisor e os testes. A montagem exclui conversas, pareceres privados e os programas auxiliares dessas avaliações.

Em A04, as vias com Arb e com aritmética inteira permitem contrastar cálculos. A concordância de testes que compartilham dados, premissas, inversor ou biblioteca tem alcance limitado. A identificação da ferramenta por trecho é incompleta.

Na RC1, duas leituras assistidas por IA mostraram compreensão parcial. Na RC3, a avaliação B no Windows PowerShell 5.1 reproduziu 11 resultados em 19 rodadas e os 16 controles, e C examinou as premissas e sete objeções com cobertura numérica parcial. Na RC4, a coordenação com Codex repetiu os 11 resultados, as 19 rodadas e os 16 controles em PowerShell 7 e 5.1, além de oito ensaios suplementares com mpmath e uma releitura das 55 folhas de U em 128 e 256 bits. Veja as [ressalvas técnicas](ERRATAS_E_LIMITES.md#edicao-rc4).

**Referência conhecida.** R é uma referência sintética pública. Os certificados e os registros de pontuação permitem confrontar resultados com a verdade conhecida. O [guia](REPRODUCAO.md) separa o cálculo de F da pontuação posterior em PONTOS. O uso de R no desenvolvimento e nas famílias A02, A03 e A05 impede interpretar o exercício como teste cego em dados novos.

**Agradecimentos.** O autor agradece aos pesquisadores que tornaram seus trabalhos e materiais científicos públicos e permitiram aprofundar esta pesquisa. A [nota](NOTA_CIENTIFICA.md) preserva as atribuições específicas.

**Financiamento.** O projeto MS01, incluindo a pesquisa, a expansão e a preparação da edição consolidada, não recebeu financiamento, patrocínio nem apoio externo.

**Conflitos de interesse.** O autor declara não ter conflitos de interesse relacionados à pesquisa ou à publicação desta edição.

<a id="termos"></a>
## Licenças

© 2026 Willy Winicius. As licenças abaixo abrangem os materiais próprios desta edição no diretório `MS01-v1.0.0/`. As duas permitem uso comercial. Obras citadas, bibliotecas e outros materiais de terceiros mantêm os termos de seus titulares. Os demais diretórios do repositório e a RC2 ficam fora do escopo destas licenças.

### Textos e dados · CC BY 4.0

Willy Winicius licencia os textos científicos, a documentação e os 34 arquivos JSON de entradas sintéticas, controles, certificados, pontuação e referências sob a [Creative Commons Atribuição 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/) ([texto legal](https://creativecommons.org/licenses/by/4.0/legalcode.pt)). A licença se aplica aos direitos que o autor pode conceder. Ao compartilhar, dê crédito ao autor, identifique a obra e a versão, conserve os avisos aplicáveis, inclua o endereço da fonte e a licença e indique eventuais alterações. A citação abaixo identifica a fonte.

### Código e configurações · MIT

A [licença MIT](https://opensource.org/license/mit) aplica-se aos três programas Python, aos trechos executáveis dos guias, aos dois arquivos `.gitattributes` e a `computacional/requirements.txt`. As dependências são instaladas separadamente. Os manifestos SHA-256 servem à conferência da integridade.

~~~text
MIT License

Copyright (c) 2026 Willy Winicius

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS
FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
~~~

## Citação e manutenção

Willy Winicius. *Recuperação certificada, confiabilidade e limites de informação em modelos de transformação de dois canais*. MS01, versão 1.0.0. GitHub, 28 de dezembro de 2026. [MS01-v1.0.0](https://github.com/wwLoverZP/math-drafts-ai-assisted/tree/MS01-v1.0.0/01_MS01/ms01-recuperacao-dois-canais/MS01-v1.0.0).

Tag **MS01-v1.0.0** no [repositório](https://github.com/wwLoverZP/math-drafts-ai-assisted). Manutenção por Willy Winicius com auxílio de IA. Relate problemas pelo [GitHub Issues](https://github.com/wwLoverZP/math-drafts-ai-assisted/issues), informando versão, ID ou arquivo, premissas, resultado esperado e observado, ambiente e comando. Remova dados pessoais e caminhos locais. As correções científicas serão registradas em [Erratas e limites](ERRATAS_E_LIMITES.md).
