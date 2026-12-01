# ⚖️ Auditoria Forense de Exequibilidade B2G (Agent Skill)

> **Skill open-source para Agentes de Contratação, Pregoeiros, Equipes de Apoio, Procuradorias e Auditores de Licitações Públicas** — desmontagem técnica, matemática e juridicamente blindada de propostas com indícios de inexequibilidade sob a **Lei nº 14.133/2021**.

[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)
[![Lei 14.133/2021](https://img.shields.io/badge/Base%20Legal-Lei%2014.133%2F2021-blue.svg)](references/fundamentacao-juridica-14133.md)
[![TCU Súmula 262](https://img.shields.io/badge/Jurisprud%C3%AAncia-S%C3%BAmula%20262%20TCU-orange.svg)](references/fundamentacao-juridica-14133.md)

---

## 🎯 O Problema que Esta Skill Resolve

Em pregões e concorrências eletrônicas, a Administração Pública enfrenta com frequência crescente **lances predatórios ou manifestamente inexequíveis** (descontos de 70%, 85%, até >90% sobre o valor orçado) — causados por erro operacional, ausência de precificação real ou comportamento aventureiro.

Para desclassificar com segurança jurídica (sem risco de anulação por Tribunais de Contas ou mandados de segurança), o Agente de Contratação precisa:
1. Abrir **diligência formal com contraditório** (Súmula 262 do TCU e art. 59, § 2º, da Lei nº 14.133/2021);
2. Cruzar o **Edital**, o **Termo de Referência** e a **Planilha/Documentos do Fornecedor**;
3. **Provar matematicamente** por que o preço não cobre os custos incompressíveis (tributos, encargos, equipe, insumos, prazo físico);
4. Lavrar um **Relatório Técnico de Decisão Administrativa** motivado e, quando cabível, encaminhar para **Processo Administrativo Sancionatório** (arts. 155 e 156).

Esta skill automatiza toda essa esteira de forma transparente, determinística e auditável.

---

## 📦 O Que a Skill Entrega

A partir do **Edital + Termo de Referência + Proposta/Documentos do Fornecedor**, a skill gera:

1. **💬 Termo de Diligência Cirúrgica (`templates/termo-diligencia-sumula-262.md`)** — despacho pronto para chat do portal eletrônico ou ofício, respeitando integralmente o contraditório prévio.
2. **📊 Planilha Forense de Exequibilidade (`scripts/gerar_planilha_exequibilidade.py`)** — arquivo `.xlsx` profissional com **fórmulas nativas do Excel** em 3 abas:
   - `Resumo_Executivo` (indicadores globais, gatilho de 50%/75%, déficit real e veredito);
   - `Auditoria_Item_a_Item` (Orçado × Ofertado × Custo Mínimo Incompressível × Tributos × Resultado Líquido);
   - `Matriz_Legal_Edital` (vinculação direta entre cada inconsistência, a cláusula do Edital e a Lei nº 14.133/2021).
3. **⚖️ Relatório Técnico de Decisão Administrativa (`scripts/gerar_decisao_docx.py`)** — minuta completa em `.docx` (e `.md`), pronta para revisão e assinatura do Agente de Contratação, incluindo bloco opcional de encaminhamento para Processo Administrativo Sancionatório (arts. 155 e 156).

---

## 🚀 Instalação Rápida

### Antigravity / Gemini CLI
Clone diretamente na sua pasta de skills:

```bash
git clone https://github.com/danielrochams/auditoria-exequibilidade-b2g.git ~/.gemini/config/skills/auditoria-exequibilidade-b2g
```

*(No Windows PowerShell:)*
```powershell
git clone https://github.com/danielrochams/auditoria-exequibilidade-b2g.git "$env:USERPROFILE\.gemini\config\skills\auditoria-exequibilidade-b2g"
```

### Claude Code / Outros Agentes compatíveis com Agent Skills
```bash
git clone https://github.com/danielrochams/auditoria-exequibilidade-b2g.git ~/.claude/skills/auditoria-exequibilidade-b2g
```

### Dependências Python (para os scripts geradores `.xlsx` e `.docx`)
```bash
pip install openpyxl python-docx
```

---

## 🧪 Teste Rápido dos Scripts (Exemplo Incluso)

Execute os geradores usando o caso fictício de exemplo (`scripts/exemplo_entrada.json`):

```bash
# 1. Gerar Planilha Forense (.xlsx com fórmulas reais)
python scripts/gerar_planilha_exequibilidade.py \
  --input scripts/exemplo_entrada.json \
  --output examples/PLANILHA_EXEMPLO_EXEQUIBILIDADE.xlsx

# 2. Gerar Relatório de Decisão Administrativa (.docx)
python scripts/gerar_decisao_docx.py \
  --input scripts/exemplo_entrada.json \
  --output examples/DECISAO_EXEMPLO_EXEQUIBILIDADE.docx
```

---

## 💬 Como Usar com seu Agente de IA

Coloque os arquivos do certame em uma pasta (`Edital.pdf`, `Termo_de_Referencia.pdf`, `Proposta_Readequada_Fornecedor.pdf`, `Planilha_Custos.xlsx`) e peça ao agente:

> *"Use a skill `auditoria-exequibilidade-b2g` na pasta `./processo-012-2026`. Extraia as cláusulas de exequibilidade do edital e as exigências do TR, audite a proposta readequada do 1º colocado, gere a planilha forense `.xlsx` e redija o Relatório de Decisão fundamentado em `.docx`."*

---

## 🗂️ Estrutura do Repositório

```text
auditoria-exequibilidade-b2g/
├── SKILL.md                                  # Protocolo principal da Agent Skill
├── README.md                                 # Documentação pública
├── LICENSE                                   # Licença MIT
├── references/
│   ├── fundamentacao-juridica-14133.md       # Lei 14.133/21, IN 73/2022, Súmula 262 e jurisprudência do TCU
│   └── matriz-custos-incompressiveis.md      # Metodologia de custos mínimos por segmento
├── templates/
│   ├── termo-diligencia-sumula-262.md        # Modelo de diligência formal (chat/ofício)
│   └── relatorio-decisao-inexequibilidade.md # Modelo de decisão administrativa completa
├── scripts/
│   ├── gerar_planilha_exequibilidade.py      # Gerador de planilha forense .xlsx com fórmulas
│   ├── gerar_decisao_docx.py                 # Gerador de relatório de decisão .docx
│   └── exemplo_entrada.json                  # Caso fictício pronto para teste
└── examples/
    └── exemplo_relatorio_saida.md            # Exemplo de relatório gerado
```

---

## ⚖️ Aviso Institucional

Esta ferramenta é um **recurso aberto de apoio técnico e metodológico** para aprimoramento da instrução processual em contratações públicas. Os relatórios e planilhas gerados têm natureza de **minuta técnica auxiliar**, cabendo exclusivamente ao Agente de Contratação, à Equipe de Apoio, à área técnica demandante e à assessoria jurídica do órgão a conferência integral dos dados, o juízo de mérito e a assinatura do ato administrativo.

---

## 🤝 Contribuições e Autoria

Idealizada por **Daniel Rocha** ([Daniel Rocha Licitações](https://danielrochalicitacoes.com.br) · [@danielrochams](https://github.com/danielrochams)) para fortalecer a integridade, a celeridade e a segurança jurídica das contratações públicas brasileiras.

* 📖 **Leia o Guia Completo no Portal:** [Como Comprovar Inexequibilidade em Licitações (Lei nº 14.133/2021)](https://danielrochalicitacoes.com.br/2026/12/01/como-comprovar-inexequibilidade-em-licitacoes-lei-no-14-133-2021-guia-completo-ferramenta-gratuita-para-pregoeiros/)
* 🎓 **Baixe a Aula Prática em PDF (10 slides):** [`docs/AULA_AUDITORIA_EXEQUIBILIDADE_B2G.pdf`](docs/AULA_AUDITORIA_EXEQUIBILIDADE_B2G.pdf)

Pull Requests com novos modelos setoriais, acórdãos recentes do TCU e melhorias nos scripts são muito bem-vindos!
