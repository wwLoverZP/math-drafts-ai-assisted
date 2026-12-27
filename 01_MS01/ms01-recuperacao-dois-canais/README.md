# MS01 · Recuperação de dois canais a partir de leituras finitas

**RC2 · 27 de dezembro de 2026 · Avaliação autorizada.** A distribuição externa depende da aprovação dos responsáveis. O conjunto científico original está em [MS01-RC2](MS01-RC2/README.md), preservado com os seus dois manifestos. Os arquivos desta raiz permitem conferir a cópia em Git sem acrescentar arquivos ao diretório original.

Nove leituras imperfeitas podem ser compatíveis com explicações diferentes para a mesma curva. Esta edição explora quando é possível recuperar os pares de taxa e capacidade, quando suspender a resposta e como o modelo de erro afeta a garantia.

| Para examinar | Consulte |
| --- | --- |
| Modelo, provas, evidências, bibliografia e hipóteses dos 66 enunciados | [Nota científica](MS01-RC2/NOTA_CIENTIFICA.md) |
| Erros corrigidos, resultados inconclusivos e perguntas abertas | [Erratas e limites](MS01-RC2/ERRATAS_E_LIMITES.md) |
| Entradas sintéticas, certificados e referências | [Componente computacional](MS01-RC2/computacional/README.md) |
| Instalação, comandos, comparação e critérios de rejeição | [Roteiro completo](MS01-RC2/REPRODUCAO.md) |

## Como reproduzir

1. Execute o verificador desta raiz antes de instalar dependências. Ele também testa os 48 e 42 arquivos listados pelos manifestos internos.
2. Abra [o guia](MS01-RC2/REPRODUCAO.md) e entre em `MS01-RC2`. No lugar da extração do ZIP, comece pela verificação do diretório já presente. O ZIP histórico fica fora do repositório. O SHA-256 de [MS01-RC2/SHA256SUMS](MS01-RC2/SHA256SUMS) é `946b52ec455feff8c62075b8fb0ce35365d065cd20f1edaa30120743d655a186`.
3. Na seção sobre a cópia descartável, crie `$area` fora de **todo** o repositório. Para o exemplo em PowerShell, use `$area = Join-Path $env:TEMP ('ms01-' + [guid]::NewGuid().ToString('N'))`. Copie apenas `computacional` para essa área. Use CPython 3.12.10, [python-flint 0.9.0](MS01-RC2/computacional/requirements.txt) e FLINT 3.6.0.
4. No ambiente da cópia, siga a ordem abaixo. Exija código zero em cada comando e volte a conferir o repositório ao final.

~~~powershell
python -I -B -X utf8 verificar.py INTEGRIDADE
python -I -B -X utf8 verificar.py TODOS
python -I -B -X utf8 controles.py
python -I -B -X utf8 verificar.py INTEGRIDADE
~~~

Espera-se `IDENTICO` em 11 ensaios e 16 controles com o comportamento previsto, inclusive recusas. A reprodução interna usa a mesma biblioteca intervalar. A regeneração de todos os insumos, a validação independente da v5, S4, C1 e das coberturas globais de G, B e L continuam em aberto. Não há validação de aplicação física.

## Autoria e escopo

A [declaração original](MS01-RC2/README.md) distingue a autoria confirmada da v5 das responsabilidades pela expansão. A assistência de IA e as limitações foram mantidas. Codex auxiliou também na montagem e nos testes desta cópia. O manuscrito e o suplemento restritos da v5 e as bases experimentais de terceiros não integram a RC2.

## Integridade e correções

Antes dos testes, use `python -I -B -X utf8 verificar_integridade.py` na raiz com CPython 3.12. Compare o hash de [SHA256SUMS](SHA256SUMS) com o fornecido por canal confiável. Execute em cópia separada, fora da árvore conferida. [Histórico](CHANGELOG.md) · [Como relatar um problema](CONTRIBUTING.md).
