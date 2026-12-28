# Recuperação de dois canais · MS01-local-1.2.0

**MS01 v1.0.0 · Verificação local.** Com nove pulsos, o teste F limita o erro de recuperação dos pares. Trocar o modelo dos erros pode tornar a mesma série incompatível ou excluir a verdade. Os testes de aquisição e previsão distinguem o que uma nova leitura separa do que ainda se consegue prever. Os dados são sintéticos.

## Executar

Use **uma cópia de execução** desta pasta, com os 43 arquivos, inclusive o manifesto. Preserve os bytes e as terminações LF. Confira o SHA-256 de `SHA256SUMS` com o valor fornecido separadamente. O diretório pai da cópia precisa permitir gravação. Na montagem integrada, apenas a consulta `INTEGRIDADE` do supervisor é permitida. Os ensaios e a bateria de controles recusam a escrita nessa raiz. Siga primeiro o guia da edição para separar as pastas.

A referência é Windows 11 x64 com CPython 3.12.10. Os oito ensaios intervalares requerem python-flint 0.9.0 e FLINT 3.6.0. A dependência direta consta de [requirements.txt](requirements.txt). O pacote não inclui o wheel. Consulte [Ambientes](AMBIENTES.md) para a instalação offline e os limites dos testes.

Em PowerShell, defina `$python` como caminho absoluto do executável do ambiente preparado. Na cópia, execute cada linha separadamente e confira `$LASTEXITCODE` logo depois. Exija retorno zero em cada etapa da passagem completa. A versão 1.2.0 preserva as onze projeções e o motor científico da RC3.

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\SHA256SUMS
& $python -I -B -X utf8 .\verificar.py INTEGRIDADE
& $python -I -B -X utf8 .\verificar.py TODOS
& $python -I -B -X utf8 .\controles.py
& $python -I -B -X utf8 .\verificar.py INTEGRIDADE
~~~

Para executar só um teste substitua `TODOS` pelo nome da primeira coluna, por exemplo `& $python -I -B -X utf8 .\verificar.py Q`. Os caminhos são resolvidos pelo supervisor, inclusive se chamado de outro diretório. Use sempre [verificar.py](verificar.py) como entrada. [calcular.py](calcular.py) é o processo de cálculo, recebe dados por stdin e desconhece o gabarito. Evite `-O` e `-OO`, que desativam asserções. Cada filho tem limite de 180 s. A caixa de trabalho é pequena, mas a duração depende da máquina.

## O que conferir

Os nomes curtos na coluna de insumos são JSON em `certificados/`. Use também o arquivo de mesmo nome do ensaio em `referencias/`. Os controles finais ficam em `controles/`. A montagem conferiu as premissas instrumentais descritas em [Método](METODO.md). O pacote usa a redução já feita dos controles sintéticos.

| Ensaio | Dados mínimos além dos programas, manifesto e alvo | Nível, resultado obrigatório e teste contrário |
|---|---|---|
| V5 | sinais | Registro de 24 blocos, 307 células, 20 sistemas mistos e 709 móveis, 3.163 margens. Rejeita margem nula e buraco. Não recalcula os determinantes. |
| AC | constantes racionais do programa | Prova aritmética do máximo 4/83121, meia banda 2/83121 e piso 277/5000. Falha abaixo do contato. O par A/B permite ponto médio. |
| L05 | piloto | Registro de 16 linhas de cenário e versão, 176 candidatos, oito rejeições rápidas. Confere as duas uniões de falha e confronta os oito índices, os sete desfechos e as coberturas registradas. |
| F | entradas/F, controles/F, propostas, arvore_F | Certificado. Recalcula exclusões, duas ordens, cobertura e pertinência. Índices 2, 7, 10, 15. Primeira válida 2. 223 nós, 172 rejeições, uma viva no nível 11. Rejeita omissão e duplicação. |
| PONTOS | F automático, entradas/F e pontuacao/F | Pontua só depois de aprovar e salvar F. Erro observado < 2,518 × 10⁻¹². Confere a pertinência da referência e os dois pareamentos. |
| A02 | entradas/U, controles/U, R, par_U, centros, laterais | Regenera duas coberturas com propostas fixas. U constante vazio em 253 caixas. Para as histórias constantes de R, 274 caixas, duas vivas. D < 0,002816 no constante e D > 0,12923985 no livre. Verifica as laterais e o contraste 3/14 em J. Trocar o sinal de cada alternativa falha. |
| A03 | R, centros, misto, corte_R, corte_P, corte_conjunto | Certificado de erros mistos. Conjunta com 7.611 nós, 2.945 exclusões e 862 folhas curtas. Recusa árvore incompleta e verifica a fração mínima no vetor misto. Duas garantias e dois contraexemplos em [Método](METODO.md). |
| A05 | entradas/U, controles/U, R, u, corte_U, corte_V | Certificado da ordem de três raios a λ = 0,355. Verifica 109 exclusões exteriores, 12 partes refinadas e 27 resíduos por precisão. [controles.py](controles.py) exige 16 resultados previstos. |
| Q | entradas/Q, controles/Q, cinco | Certificado da ordem contínua e dos quatro cortes. Mínimo de três adaptativas ou quatro fixas no sentido de necessidade. Suficiência nas cinco hipóteses. Código adulterado e ramo faltante falham. Rejeita as agendas indicadas por 6/G e 6/G′, testa os pontos médios e exclui a diagonal em 64 faixas por teste. |
| G01 | só o modelo | Recalcula o resto usando Taylor e controla a cúbica por 65.536 coeficientes de Hermite–Bernstein. Erro uniforme da cúbica < 0,000048684. |
| FECHO | G01 automático, entradas/U, controles/U, par_U | Usa os limites que G01 acabou de validar, exige 32 divisões e extremos ordenados. S em 4,60 s dentro de 0,560997505 ± 0,000043345. As duas testemunhas só conferem o piso depois da previsão. |

V5, AC e L05 usam a biblioteca padrão. As demais etapas usam processos separados de 128 e 256 bits, uma thread FLINT. Veja [ambientes e custos](AMBIENTES.md) para as diferenças históricas. Os dados de ajuste vêm de propostas arquivadas. Nenhum comando refaz a busca, o sorteio, a produção integral do suplemento ou a validação de um instrumento.

## Ler um resultado

A saída padrão informa a pasta irmã exclusiva `resultados_*`. Cada `CASO.json` registra versão, ambiente, entradas, hashes antes e depois, dependências, tempo em segundos, evidência de cada precisão, erros, primeira diferença, veredito e retorno. `CASO.resultado.json` é a última saída comparada, quando disponível. O resultado numérico de cada precisão é conferido contra a mesma referência antes de gravar. O campo `bits=0` indica aritmética racional ou registro. Um erro em F ou G01 impede a etapa que depende dele. Uma falha em outra cadeia mantém os demais diagnósticos e reprova o conjunto. `nivel` separa registro, prova racional e certificado intervalar. O controle positivo e os 15 adversos são uma bateria separada.

Exija `IDENTICO` e retorno 0. O cálculo precisa terminar, o certificado deve satisfazer as desigualdades e os bytes da projeção JSON precisam coincidir. As evidências detalhadas, incluindo bolas, cronômetros e versões, ficam no diagnóstico. A identidade binária se refere à projeção, não ao log histórico. A05 compara inclusive frações canônicas, sinal, ordem, controles, contagens, contato e folga. Nenhum epsilon genérico. O supervisor valida uma âncora própria sobre o cálculo e os 34 JSON, além do manifesto. A âncora externa do manifesto continua necessária para autenticar o supervisor.

`REFERENCIA_AUSENTE`, `ENTRADA_AUSENTE`, `INTEGRIDADE_FALHOU`, `DIFERENCA_TEXTUAL`, `DIVERGENCIA_CIENTIFICA` e `ERRO_EXECUCAO` reprovam o ensaio. Erro de asserção ou cálculo interrompido fica em execução. Divergência científica é uma saída comparada que viola o contrato, inclusive campo obrigatório ausente. Um JSON semanticamente igual em CRLF falha por apresentação. A opção de sobrescrever a referência é proibida. Uma substituição exige nova edição. Em `controles_*/resumo.json` só a igualdade é um sucesso do verificador. O programa de testes retorna zero quando todas as aceitações e recusas coincidem com a especificação. Falhas de processo, importação, timeout e ausência de JSON são simuladas no limite do subprocesso.

Se faltar FLINT, o teste positivo de A05 falha. A bateria usa a referência conferida para os testes do comparador e prossegue com os 15 adversos. Mesmo que todos estes passem, o conjunto retorna 1. O veredito `FALHA_CONTROLE` indica uma falha no próprio teste, que também reprova a bateria. Uma montagem protegida, uma referência corrompida ou um manifesto incompatível impedem o início da bateria. Em qualquer caso, verifique a mensagem e o retorno.

## Limites de acesso

Esta edição contém código novo de verificação e extratos matemáticos, sem os manuscritos, scripts, dados de máquina ou relatórios integrais de desenvolvimento. As fontes de coordenação usadas nos controles antigos de identidade ficam fora. O extrato permite recontar os desfechos, sem regenerar a origem do piloto ou todas as contas assintóticas. Não se oferecem os centros globalmente ótimos, as generalizações de aquisição, a revisão bibliográfica integral, os dados experimentais ou um parecer humano independente. Para autoria, declarações e licenças, consulte a [raiz da edição](../README.md#termos).
