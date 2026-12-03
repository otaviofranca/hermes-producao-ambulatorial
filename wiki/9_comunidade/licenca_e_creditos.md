# Licença e créditos

## Licença

O Hermes é software livre, sob a **GNU General Public License, versão 3 ou posterior** (GPL-3.0-or-later). Copyright (C) 2026 Otávio da Conceição França. O texto que vale é o do arquivo [LICENSE](../../LICENSE), em inglês ([D75](../../docs/decisoes.md#d75-licença-gpl-30-ou-posterior)).

Escolhi a GPL para que o sistema continue aberto para o SUS:

| Pode | Precisa |
|---|---|
| Usar o Hermes em qualquer unidade, prefeitura ou órgão, sem pagar | Manter o aviso de direitos autorais e a licença |
| Estudar o código e adaptá-lo à sua realidade | Ao distribuir uma versão modificada, entregar também o código-fonte, sob a mesma licença |
| Redistribuir, inclusive cobrando por serviço de instalação ou suporte | Indicar o que foi mudado |

Usar uma versão modificada só internamente, sem distribuí-la, não obriga a publicar nada. O sistema vem **sem garantia**: quem o usa confere a produção antes de enviar, como manda o processo ([Guia do usuário](../4_uso/guia_do_usuario.md)).

### O que não está na licença

A GPL vale para o que eu escrevi: código, configuração, testes e documentação. Não cobre o que pertence a outros:

- o logotipo da Fundação Municipal de Saúde (`src/pec_bpa_raas/interface/web/logo_fms.png`), marca da FMS de Teresina;
- os documentos oficiais do DATASUS e do Ministério da Saúde em `docs/oficiais/`;
- os dados públicos do DATASUS em `dados/` (SIGTAP e versões do BDSIA).

## Dados e documentos de terceiros

| Material | Origem | Como o projeto usa |
|---|---|---|
| Layouts de exportação do BPA e da RAAS, notas do RAAS3 | DATASUS / Ministério da Saúde | Fonte da verdade dos formatos, guardados em `docs/oficiais/` |
| Tabela SIGTAP | DATASUS | Dado público, baixado a cada competência e guardado em `dados/sigtap/` |
| Versões do BDSIA | DATASUS | Dado público, em `dados/bdsia.json` |
| Base do CNES | DATASUS | Dado público com CNS de profissionais, guardado fora do Git |
| Formulários oficiais (RAAS, BPA-I, BPA-C) | Ministério da Saúde | Modelo das fichas da área Glosas |
| Portarias SAS 719/2007 e 384/2010 | Ministério da Saúde | Códigos de motivo de saída da RAAS |
| Logotipo da Fundação Municipal de Saúde | FMS de Teresina | Identificação na tela do sistema |

## Créditos

- **PEC e-SUS APS**, do Ministério da Saúde: o prontuário cujos dados o sistema lê.
- **`esus-mapeamento-sql`**: o mapa do esquema do banco do PEC que serviu de ponto de partida para as consultas e para o banco simulado ([inventário](../../docs/historico/inventario_esus_mapeamento.md)).
- **Guia de saúde mental da SMS de Porto Alegre (2024)**: fonte da regra de contagem do BPA-C ([D54](../../docs/decisoes.md#d54-contagem-no-bpa-c)).
- **Programas oficiais BPA-Mag e RAAS3**, do DATASUS: os arquivos exportados por eles, analisados só na estrutura, mostraram o formato que os programas realmente gravam.

### Software livre

| Projeto | Uso |
|---|---|
| Python | Linguagem do sistema |
| PostgreSQL | Banco do PEC e banco simulado |
| psycopg | Conexão com o PostgreSQL |
| PyYAML | Configuração e especificações |
| pytest, pytest-cov e coverage | Testes e cobertura |
| ruff | Lint |
| pgserver | PostgreSQL embutido para o banco simulado |
| Mermaid | Diagramas desta wiki, desenhados pelo GitHub |

Cada um tem a sua própria licença, que deve ser respeitada.

### Autoria

Criei e mantenho o Hermes ([Equipe e mantenedores](equipe.md)). Usei assistentes de IA como ferramenta para escrever código e documentação, com revisão e aprovação minhas.

## Leia também

- [Equipe e mantenedores](equipe.md)
- [Código de conduta](codigo_de_conduta.md)
- [Stack tecnológica](../5_tecnico/stack_tecnologica.md)

<!-- navegação: gerada por tools/gera_navegacao_wiki.py a partir de _Sidebar.md; não edite à mão -->

---

[← Código de conduta](codigo_de_conduta.md) · [Início](../README.md) · [Índice](../_Sidebar.md)

<sub>Wiki do Hermes · sem dados de pacientes (LGPD) · em caso de divergência, valem os documentos de docs/</sub>
<!-- fim da navegação -->
