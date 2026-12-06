# Situação do projeto

Documento vivo. A cada sessão de trabalho, atualize o quadro **Agora** e acrescente uma entrada no **Diário**, a mais recente primeiro. Decisões vão para [decisoes.md](decisoes.md).

## Agora (06/12/2026)

| Frente | Situação | Próximo passo |
|---|---|---|
| Código | Organizado em pacote (`src/pec_bpa_raas/`), 375 testes passando, inclusive os 32 de banco no banco simulado; cobertura de 85% | Mudanças novas por ramo e pull request, com a CI passando |
| Documentação | `docs/` como fonte da verdade; wiki em `wiki/`, com 72 páginas, publicada pela CI na aba Wiki do GitHub (D73); nome Hermes (D74) | Manter a wiki em dia a cada mudança (`tools/gera_navegacao_wiki.py` quando o índice mudar); nunca editar direto na aba Wiki |
| PEC real | Sem acesso: as consultas só rodaram no banco simulado | Pedir à TI da FMS um usuário somente leitura e seguir [verificar_banco_real.md](operacao/verificar_banco_real.md); o primeiro item é `co_dim_procedimento_avaliado` |
| BPA-Mag | O BPA de teste de 11/2026 entra na base, mas a exportação sai só com o cabeçalho | Importar o kit do SIA 202611a no BPA-Mag, rodar a consistência e trazer o relatório |
| RAAS3 | Formato aceito em 16/11; o arquivo atual (admissões corrigidas em 27/11) ainda não foi importado | Atualizar o RAAS3 desta máquina, que está na 03.00, para a 03.01 e importar o AA de 10/2026. **Antes de exportar para a FMS, tirar da base do RAAS3 os pacientes fictícios (nomes começando com TESTE)** |
| GitHub | Repositório **público** `hermes-producao-ambulatorial`, criado em 03/12/2026 num commit só, sob a GPL-3.0 ou posterior (D75); o histórico anterior fica em `pec-bpa-raas`, privado desde 06/12/2026; `main` protegida desde 06/12/2026 (mudança só por pull request, com a CI verde) | Mudanças novas por ramo e pull request |

### Ambiente desta máquina

- Projeto em `D:\hermes-producao-ambulatorial` desde 03/12/2026 (antes `D:\SISTEMA_arquivo`). Remotos: `origin` (Hermes) e `anterior` (`pec-bpa-raas`, só leitura).
- `.venv` com Python 3.12, recriado em 03/12/2026 por `Instalar sistema.bat`, na renomeação da pasta. O instalador não traz as ferramentas de desenvolvimento: `python -m pip install -r requirements-dev.txt` e `python -m pip install --no-deps -e .` ([CONTRIBUTING.md](../CONTRIBUTING.md#ambiente)).
- Gancho de commit ativo (`git config core.hooksPath .githooks`).
- O Controle Inteligente de Aplicativos do Windows bloqueou o `psycopg` uma vez, em 09/11, e liberou ao repetir.
- O banco simulado roda num PostgreSQL de pasta temporária (pacote `pgserver`, porta 55432), que some entre sessões. Como recriar: [banco_simulado.md](operacao/banco_simulado.md#sem-docker-postgresql-embutido-pgserver).

## Diário

### 06/12/2026: revisão da documentação e do GitHub

- Revisei o projeto e o GitHub atrás de inconsistências. Corrigi o número de códigos do relatório na wiki (54 desde a D64), as notas de versão, que estavam atrás do CHANGELOG, as marcas de versão (a `v0.4.0` ficou no repositório anterior; o Hermes ainda não tem marca), o resultado da CI e a situação do GitHub na wiki.
- O RAAS3 desta máquina é o 03.00, em que o formato foi aceito em 16/11; o critério CA01 pede o 03.01. A base dele ainda tem os nomes dos 10 pacientes fictícios, e não só dos 7 da exportação de 27/11. O banco em uso é o certo: o antigo, de 10/11, não está mais na pasta.
- Sem a chave `raas.destino_pelas_condutas`, o destino passa a seguir a D38 (permanência para todos). O CAPS AD já tinha a chave; a unidade fictícia passou a declará-la para continuar testando as condutas.
- A D72 foi para a seção de arquitetura e processo, e a página de regras da wiki ganhou as decisões D72 a D75.
- `main` protegida no GitHub: mudança só por pull request, com a CI verde. O repositório ganhou tópicos. O repositório anterior, `pec-bpa-raas`, passou a ser privado, e as referências a ele deixaram de ter link.
- 375 testes: 343 passaram nesta sessão; os 32 de banco foram pulados porque o banco simulado não estava no ar.

### 06/12/2026: revisão das decisões

- A D21 passou a descrever a fórmula do campo de controle da RAAS, também com várias ações por paciente.
- A lista de pendências deixou de existir; os links apontam para as decisões.
- 375 testes: 343 passaram nesta sessão; os 32 de banco foram pulados porque o banco simulado não estava no ar.

### 06/12/2026: teste e ferramenta sem uso

- Retirei um teste e uma ferramenta de análise que não tinham mais uso e revisei a documentação.
- 375 testes: 343 passaram nesta sessão; os 32 de banco foram pulados porque o banco simulado não estava no ar.

### 04/12/2026: correções na geração do BPA-I e na leitura de números

- Revisei o código. Corrigi um erro na geração do BPA-I: com uma correção de glosa no CPF ou no cartão SUS feita em um só atendimento, os outros atendimentos do mesmo paciente podiam ir para o arquivo com o documento antigo, sem erro no relatório, conforme a ordem das linhas na folha. Agora o documento corrigido vale para todos os atendimentos do paciente no mês (D64), e documentos diferentes para o mesmo paciente bloqueiam a geração (`CORRECAO_DIVERGENTE`).
- Números passam a aceitar só os dígitos de 0 a 9 nos validadores, nos campos numéricos do arquivo e na ficha da glosa. Antes, dígitos de outros alfabetos, como os de largura dupla, passavam pela validação e interrompiam a gravação do arquivo, em vez de virar erro no relatório.
- A cobertura de ESF da RAAS usa o vínculo mais recente mesmo quando ele terminou por mudança de território ou óbito; as colunas já são lidas em `sql/vinculo_equipe.sql`, mas a regra não as usa. Mantive a regra.
- 393 testes: 361 passaram nesta sessão; os 32 de banco foram pulados porque o banco simulado não estava no ar.

### 03/12/2026: nome Hermes e revisão da documentação

- Renomeei a pasta do projeto para `D:\hermes-producao-ambulatorial`, com o `.venv` recriado. Testes, lint e verificação de segurança conferidos na pasta nova.
- O sistema passou a se chamar **Hermes - Produção Ambulatorial** no README, na wiki, na ajuda dos comandos e no título da aba da tela. O pacote (`pec_bpa_raas`) e os comandos continuam iguais (D74).
- Documentação revista: nos manuais, quem mantém o sistema passa a ser "o mantenedor" (D74), e a wiki passou a dizer quem sou: estudante de Ciência da Computação, que desenvolveu o sistema para a coordenação do CAPS AD II como projeto pessoal, além do projeto de extensão.
- Licença: escolhi a GPL-3.0 ou posterior, com o meu nome no aviso de direitos autorais (D75). `LICENSE` com o texto oficial, `pyproject.toml`, README e wiki atualizados; logotipo da FMS, documentos oficiais e dados públicos ficam fora da licença.
- Títulos das decisões D06 e D52 ajustados, com os links atualizados. Contagens de testes (385), tabelas de arquivos e exemplos de caminho revistos.
- README: o aviso de situação passou a mostrar o que falta no BPA-Mag e no RAAS3, o link da wiki aponta para a aba Wiki publicada, uma captura da tela (banco simulado) entrou em "Pela tela" e uma frase explica por que os comandos usam `pec_bpa_raas`.

### 03/12/2026: repositório novo, Hermes - Produção Ambulatorial

- A pasta local passou a apontar para o Hermes (`origin`). O repositório anterior ficou como o remoto `anterior`, com o envio desativado, e o histórico antigo no ramo local `anterior-main`.
- Wiki: a CI passa a publicar a pasta `wiki/` na aba Wiki do GitHub (D73), com `tools/publica_wiki.py`. Criei a primeira página na aba, substituída na primeira publicação.
- Publiquei o projeto em https://github.com/otaviofranca/hermes-producao-ambulatorial (público), num commit só, sem linha de coautoria (D06), com o estado do repositório anterior mais a documentação de 02/12.
- O histórico anterior (commits, pull requests #1 a #4 e a marca `v0.4.0`) fica no repositório de origem, `pec-bpa-raas`, hoje privado. Códigos de commit e números de pull request citados abaixo e na wiki são de lá.

### 02/12/2026: repositório público e histórico sem coautoria

- Tornei o repositório público. Antes de mexer no GitHub, todo o histórico (380 versões de arquivo, 283 caminhos, inclusive os ramos já juntados) foi conferido com as regras de `tools/verifica_seguranca.py`: nenhum CPF, CNS, arquivo de produção ou segredo; o `.env.example` só tem valores de exemplo e a senha do banco simulado, que já está na CI.
- Pedi que o histórico fosse reescrito para tirar a linha `Co-Authored-By` dos três commits de 09/11 e 11/11 (D06). Só as mensagens mudaram: cada commit manteve a árvore de arquivos, o autor e a data. A `main` foi enviada com push forçado, e os códigos dos commits citados em `docs/` e na wiki foram atualizados. Os pull requests #1 a #3 continuam mostrando os commits antigos, que o GitHub guarda nas referências dos pull requests.
- Ramos já juntados apagados (`refatoracao/organizacao-do-projeto`, `docs/melhora-readme`, `docs/wiki`) e ligada a opção do GitHub que apaga o ramo ao juntar o pull request.
- Marca `v0.4.0` criada no merge do pull request #1, que é o estado da versão 0.4.0 do CHANGELOG.
- Backups da reorganização apagados (`antes-da-organizacao-27-11-2026/`, `sobras/` e `git-antigo/`), depois de conferir pelo conteúdo, arquivo a arquivo, que tudo já estava no Git ou no projeto: os textos diferiam só no fim de linha (CRLF), o `tests/test_glosas.py` só nas marcas `lgpd: ficticio`, e os dados de `sobras/saida/` eram idênticos aos de `saida/`.
- Textos que diziam que o repositório é privado foram corrigidos. Em `SECURITY.md`, problema de segurança passa a ser relatado só direto ao mantenedor, nunca em issue, que agora é pública.

### 01/12/2026: projeto reorganizado

- O projeto voltou para a raiz de `D:\SISTEMA_arquivo`, com o histórico do Git, e foi organizado: pacote `src/pec_bpa_raas/`, ponto de entrada único `python -m pec_bpa_raas <comando>`, `pyproject.toml`, dependências com versões fixas, `Instalar sistema.bat`, lint (ruff) e CI no GitHub (Linux com banco simulado e Windows).
- Segurança: `tools/verifica_seguranca.py` bloqueia, no commit e na CI, caminhos proibidos, arquivos de produção e números com dígito verificador válido de CPF ou CNS, sem mostrar o valor; [SECURITY.md](../SECURITY.md) reúne as regras de LGPD. O histórico do Git foi conferido: nenhum arquivo sensível versionado.
- Correção: geração bloqueada tira da pasta do mês o arquivo da geração anterior (D09). A RAAS deixou de alterar a configuração recebida para devolver a versão do BDSIA.
- Removidas sobras da janela tkinter (`interface/acoes.py` e o arquivo `pendencias_documento_*.txt`, que nada lia), e o protótipo `gerar_raas.py`.
- Documentação revista: o `CLAUDE.md` virou só as regras de trabalho; decisões, situação, requisitos e arquitetura ganharam documentos próprios em `docs/`.
- Os arquivos de teste de `saida/caps_ad/` (o `AA378803.OUT` de 10/2026 e o `PA378803.NOV` de 11/2026) não estavam no backup de 27/11. Para gerar de novo, use o cenário de importação de [banco_simulado.md](operacao/banco_simulado.md#cenário-para-testar-a-importação-no-bpa-mag-e-no-raas3).
- Commit e envio a meu pedido, no ramo `refatoracao/organizacao-do-projeto`, com pull request para a `main` ([fluxo](../CONTRIBUTING.md#fluxo-de-trabalho)). Primeiro commit: o estado de 27/11, tirado do backup, com os protótipos de tela; a única mudança foi a marca `lgpd: ficticio` nas 4 linhas com o CPF de exemplo de `tests/test_glosas.py`. Esse estado passa nos próprios testes (282 aprovados, 49 pulados por falta de banco e de arquivos reais). Segundo commit: a reorganização. Os dois passaram pelo gancho de segurança, e um cruzamento de uso único dos nomes dos arquivos reais com tudo o que foi enviado só achou rótulos de relatório e nomes de instituição, nenhum nome de pessoa. Commits sem linha de coautoria (D06).
- Juntei o pull request #1 à `main` com commit de merge, que preserva os dois commits; a CI passou no Linux (358 testes com banco) e no Windows (326 sem banco). Depois, README reescrito no ramo `docs/melhora-readme`: o que o sistema confere antes de gerar, diagrama do fluxo, comandos do terminal numa tabela e documentação por público; juntado pelo pull request #2, com a CI verde.
- **Wiki do projeto**, a meu pedido, na pasta `wiki/` do repositório (escolha minha: a aba Wiki do GitHub exigiria plano pago num repositório privado). São 72 páginas em 9 seções, com a história completa, a visão do prontuário único e o roadmap (outras unidades, APAC e RAAS-AD no SIA, AIH no SIH), todas as páginas que sugeri e outras. As capturas de tela e os exemplos de comandos e da API são reais, feitos com o banco simulado e a unidade fictícia `caps_teste`; a glosa de teste registrada ao abrir uma ficha foi removida em seguida. Novos: `tools/gera_navegacao_wiki.py` (rodapé de navegação) e `tests/test_documentacao.py` (links, âncoras, índice e navegação). Corrigida a contagem de testes do CA03 em `requisitos.md`.

### 27/11/2026

- **BPA-Mag:** importei o BPA fictício de 11/2026 e exportei. Saiu só o cabeçalho, sem produção; os nomes fictícios aparecem na `BPAMAG.GDB`, e o relatório veio com "Versao banco" em branco, possível falta do BDSIA 202611a no BPA-Mag. O `PA378803.NOV` foi gerado de novo, idêntico ao de 25/11 (14 linhas BPA-C, 12 BPA-I, 5 folhas, controle 1171), agora com o `RELEXP.PRN`. Nova importação e exportação (em `D:\`) saíram iguais. Pelo manual do BPA-Mag: importar o kit pelo menu Operação > Importar Tabelas Nacionais do KIT SIA (pasta de nome curto); o rodapé deve mostrar a versão (`202611a`); a consistência é obrigatória antes de exportar, e registro com crítica não é exportado. Aguardando o relatório de consistência. O `docs/oficiais/Layout_Exportacao_BPA.pdf` é idêntico ao que vem instalado no BPA-Mag 05.00.
- **RAAS3, exportação em `D:\raas`** (competência 10/2026, dados reais, analisada só na estrutura): 188 pacientes, sendo 7 dos 10 fictícios **misturados na base do RAAS3 com 181 que não são de teste**; não enviar à FMS sem removê-los. Os 29 atendimentos dos 7 voltaram idênticos. Faltam os 3 fictícios do cenário com alta, encaminhamento e óbito: confirmei que os dados são de uma importação antiga, sem erro na tela, e o arquivo atual ainda não foi testado no RAAS3. A admissão de 2 pacientes voltou como a data do 1º atendimento porque o arquivo tinha ação anterior à admissão; corrigido no mesmo dia (D35), com a RAAS fictícia de 10/2026 gerada de novo, com protocolo. O RAAS3 marcou "sem CPF" = S no paciente só com CNS (o nosso: N).
- Tela nova aprovada (D04): Produção e Glosas, no navegador, substituindo a janela tkinter. Glosas definidas (D60 a D63). Decisões revistas: admissão (D35), origem confirmada (D34), destino permanência para todos (D38), documento digitado vale em todos os meses (D30).
- Mapa `esus-mapeamento-sql` atualizado para o PEC 5.6.1 (commit `a0a6fb0`; a 5.5.28 está na marca `v1.0.0`): as colunas usadas em `sql/` são iguais nas duas. Perguntar à TI a versão do PEC do CAPS.
- Uma reorganização de pastas foi iniciada e interrompida; o estado anterior ficou em `antes-da-organizacao-27-11-2026/` (concluída em 01/12).

### 25/11/2026

- A limpeza da pasta temporária apagou as DLLs do ambiente do PostgreSQL e os dados do banco simulado: ambiente recriado com `pip install pgserver`, `initdb` e o banco refeito.
- `PA378803.NOV` de teste gerado: 14 linhas BPA-C, 12 BPA-I, 5 folhas, controle 1171.

### 16/11/2026

- **Confirmei que os arquivos gerados no formato novo são compatíveis com o RAAS3 e o BPA-Mag** (RAAS de teste 10/2026 e BPA de teste 11/2026, com dados fictícios). Isso encerrou as dúvidas de formato: cabeçalhos, município, caráter e controle com CPF (D10, D19).
- **Referências oficiais** em `%USERPROFILE%\Downloads\arquivos produção\` (dados reais, só estrutura; nunca copiar para o projeto): pasta `0235`, com RAAS 02.35 (`AACAPSAD.OUT` e protocolo) e BPA-Mag 05.00 (`PACAPSAD.OUT` e `RELEXP.PRN`, produção real de 10/2026); pasta `300`, com RAAS3 03.00 (`AATESTE0` e protocolo).
  - RAAS 02.35: cabeçalho de 146 posições (não 159) e `cbc_lin` = pacientes + 1; linha 15 com 408 posições; município com 6 dígitos + espaço; caráter `01`; prontuário preenchido; todos os pacientes por CPF com CNS zerado; `RAS` na linha 15 e brancos na linha 16 como origem; sem acentos. As 4 posições reservadas depois do CPF trazem um código interno do RAAS, fora do layout público: **não reproduzir**. O controle do cabeçalho não fecha com nenhuma soma das colunas públicas. `AACAPSAD_ERRO.OUT` parece ser a lista do RAAS3 com 2 atendimentos que não importaram (tem documentos de pacientes: não exibir).
  - RAAS3 03.00 (os mesmos dados reais reimportados e exportados com gestor de teste): cabeçalho de **146** posições com `cbc_lin` = pacientes; linha 15 com **409** (com `ras_pct_sem_cpf_rgc`); linha 16 com 112 e `RAS` como origem; município 6 dígitos + espaço; caráter `01`; código interno nas posições reservadas. Comparado com o 02.35, com os mesmos 181 pacientes, muda só: "sem CPF" (`N`) na linha 15, origem da linha 16 (brancos para `RAS`), `cbc_lin` (pacientes + 1 para pacientes) e BDSIA em maiúscula (`202610A`). Os 2 atendimentos recusados pelo RAAS3 eram o mesmo CPF em duas linhas 15.
  - BPA-Mag 05.00: cabeçalho de **128** posições com versão `D05.00` (os BPA de 2020/2021 também têm 128 e `D02.9x`); `cbc_lin` = linhas + 1; `cbc_flh` conta folhas por profissional no BPA-I (corrigido no nosso); controle público confere; confirma BPA-C para 0301080259, 0301080267 e 0301080305, BPA-I para 0301080232, idade `000`, caráter `01`, CPF com CNS em branco, INE em branco, 115/002, nacionalidade `010`, origem `BPA`.
  - Destino nos dois sistemas reais: FUNDACAO MUNICIPAL DE SAUDE, `M`; órgão "CENTRO DE ATENCAO PSICOSSOCIAL".
- Mudanças aplicadas (D10, D11). Dados fictícios do cenário de importação passaram a ter nomes completos ("TESTE MARIA SILVA") e todos os campos de cadastro preenchidos com TESTE. Nova RAAS de teste (BDSIA 202610B; o RAAS3 de teste tem o KitSIA 202610A) e novo BPA de teste. As variações A a G de diagnóstico ficaram obsoletas.
- Guia de códigos que eu trouxe conferido no SIGTAP (D52). Regras de preenchimento revistas (D33, D36, D37, D38).

### 10/11 a 15/11/2026: primeiros testes de importação

- **BPA-Mag:** o `PA378803.NOV` de teste passou da leitura do cabeçalho e da competência, mas a importação parou com erro do próprio BPA-Mag, `Column unknown PRD_SEM_CPF` na tabela `S_PRD_TEMP`. O campo entrou na versão 05.00 (07/07/2026, obrigatória): programa e base local em versões diferentes. Superado: em 16/11 confirmei a compatibilidade do BPA de teste. Regra mantida: não alterar o arquivo para contornar nem mexer na base do BPA-Mag (D07).
- **RAAS3:** o `AA378803.OUT` de teste (10 pacientes fictícios, 39 ações, BDSIA 202610a), importado no RAAS3 03.00 em 10/11, teve o cabeçalho lido e depois "ERRO AO LER A LINHA: 2" (primeira linha 15). Suspeitas testadas em variações (A: linha 15 com 408; B: caráter `01`; C: as duas; D: município com 6 dígitos + espaço; E: D + caráter; F: formato 02.35; G: formato 03.00). Os textos do `RAAS3.exe` mostram que a importação grava `ST_PACIENTE_SEM_CPF_REGCIVIL` e `CO_CARATER_ATENDIMENTO`, e que há um menu LAYOUT. O RAAS antigo 02.35 não funciona nesta máquina. Superado em 16/11, com o formato dos programas oficiais (D10).
- **Incidente no RAAS3 (10/11):** o backup antigo `.GBK` foi renomeado para `.FBK` e restaurado, e o RAAS3 passou a falhar no login (`Table unknown TB_USUARIO`/`TB_GESTOR`). Em `C:\Datasus\RAAS3\BANCO`, `BDRAAS.FDB` (185 MB) virou o banco antigo, com dados reais, e o banco do RAAS3 ficou em `BDRAAS20261110.FDB` (2,6 MB); há backup em `C:\Datasus\RAAS3\BACKUP`. Correção indicada, com o RAAS3 fechado: renomear `BDRAAS.FDB` para `BDRAAS_ANTIGO_NAO_USAR.FDB` (sem apagar) e `BDRAAS20261110.FDB` para `BDRAAS.FDB`. **Não confirmado se foi feito.** Risco a observar: o RAAS3 procura paciente por `NU_CNS = ... OR NU_CPF = ...`; com CNS zerado, pacientes identificados por CPF podem ser confundidos entre si.
- Novembro bloqueado até o DATASUS publicar o BDSIA de 11/2026 (D17).

### 11/11/2026

- Primeiro envio ao GitHub, em repositório privado, `pec-bpa-raas` (branch `main`, commits `5e8e38b`, `cf19650` e `f48b665`).
- CID do histórico, CPF primeiro, digitação de CNS/CPF e cenário de importação para testar o BPA-Mag e o RAAS3 sem o PEC.

### 09/11/2026

- Início do projeto: Etapas 0 a 6 feitas, exceto a importação manual no BPA-Mag e no RAAS3, que depende do PEC real.
- Análise estrutural dos arquivos reais de 2020/2021 ([analise_referencia_real.md](historico/analise_referencia_real.md)) e inventário do mapa do PEC ([inventario_esus_mapeamento.md](historico/inventario_esus_mapeamento.md)).
- `.venv` criado (Python 3.12) e banco simulado montado.
