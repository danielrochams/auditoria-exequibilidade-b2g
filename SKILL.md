---
name: auditoria-exequibilidade-b2g
description: Auditoria forense e desmontagem técnica de propostas potencialmente inexequíveis em licitações públicas (Lei nº 14.133/2021). Use sempre que um Agente de Contratação, Pregoeiro, Equipe de Apoio ou Analista B2G precisar cruzar Edital, Termo de Referência e documentos do fornecedor para verificar exequibilidade, gerar planilha comparativa de custos incompressíveis (.xlsx), redigir termo de diligência (Súmula 262 do TCU) e emitir Relatório Técnico de Decisão Administrativa fundamentado (.docx/.md) com eventual encaminhamento sancionatório (arts. 155 e 156).
---

# ⚖️ Auditoria Forense de Exequibilidade B2G (Lei nº 14.133/2021)

Skill aberta para **Agentes de Contratação, Pregoeiros, Equipes de Apoio, Procuradorias e Auditores B2G** conduzirem a análise objetiva, matemática e juridicamente blindada de propostas com indícios de inexequibilidade em pregões e concorrências eletrônicas.

> **Princípio Inegociável (Súmula 262 do TCU + Art. 59, § 2º, Lei nº 14.133/2021):**
> A inexequibilidade **nunca** deve ser declarada de forma sumária ou por mera presunção aritmética. Esta skill garante a sequência legal completa: **(1) Detecção Objetiva → (2) Diligência Formal com Contraditório → (3) Prova Matemática do Déficit → (4) Decisão Administrativa Motivada**.

---

## 📂 1. Documentos de Entrada (Pasta do Processo)

Antes de iniciar qualquer cálculo ou decisão, solicite ou localize na pasta do processo:

1. **Edital da Licitação** (`.pdf` / `.docx`): cláusulas de julgamento, aceitabilidade, percentuais de inexequibilidade (50% / 75%), prazo de proposta readequada, exigências de habilitação e sanções.
2. **Termo de Referência (TR) / ETP / Planilha Orçamentária Estimada**: quantitativos exatos, unidades de medida, prazo físico de execução, obrigações de equipe/conselhos/insumos/deslocamento e valores unitários/globais de referência.
3. **Documentos Juntados pelo Fornecedor**: proposta readequada, planilha de custos e formação de preços, notas fiscais/contratos de insumos, regime tributário (Simples/Presumido/Real), declarações e respostas à diligência.

**Regra Zero-Alucinação:** Nunca invente números de cláusulas do edital, valores unitários ou alíquotas não verificadas nos documentos. Toda citação de item do edital deve corresponder ao texto literal extraído do processo.

---

## 🔄 2. Esteira de Auditoria em 5 Fases

### Fase 1 — Extração das Travas do Edital e do TR
Extraia e estruture em tabela de controle:
- Número do processo, modalidade, órgão, objeto, regime de execução e valor global estimado;
- **Natureza jurídica do objeto** (determina o gatilho legal — consulte `references/fundamentacao-juridica-14133.md`):
  - **Bens e Serviços em Geral:** indício relativo de inexequibilidade para ofertas **< 50%** do valor orçado (IN SEGES/ME nº 73/2022, art. 34).
  - **Obras e Serviços de Engenharia:** presunção relativa de inexequibilidade para ofertas **< 75%** do valor orçado (Lei nº 14.133/2021, art. 59, § 4º) + garantia adicional entre 75% e 85% (art. 59, § 5º).
- Cláusulas literais do Edital sobre desclassificação, diligência, planilha de custos e prazos;
- Obrigações físicas críticas do TR (prazo corrido de entrega, visitas presenciais, laudos/ART/RRT, fornecimento de materiais, equipamentos calibrados, garantia pós-entrega).

### Fase 2 — Enquadramento dos Indícios e Termo de Diligência (Súmula 262/TCU)
Se a oferta estiver abaixo do gatilho legal (50% ou 75%) ou apresentar sinais claros de erro material/aviltamento (ex.: valor mensal lançado como global, desconto > 70% em serviços intensivos em mão de obra):
- **NÃO desclassifique antes da diligência.**
- Gere o **Termo de Diligência Cirúrgica** usando `templates/termo-diligencia-sumula-262.md`, exigindo em prazo definido pelo edital (tipicamente 2 horas úteis):
  1. Planilha aberta de composição de custos unitários (mão de obra, encargos, insumos, deslocamento, tributos e BDI);
  2. Comprovação do regime tributário efetivo (alíquota real de DAS/ISS/PIS/COFINS/IRPJ/CSLL);
  3. Evidência objetiva de custos de oportunidade ou posse prévia de insumos/estrutura que justifiquem o preço;
  4. Demonstração de capacidade operacional (horas-homem × prazo físico de execução do TR).

### Fase 3 — Auditoria Matemática de Custos Incompressíveis
Consulte `references/matriz-custos-incompressiveis.md` e audite a planilha do fornecedor em **5 pilares objetivos**:

1. **Pilar Tributário (Custo Legal Irredutível):** tributos sobre o faturamento incidem sobre a receita bruta (Simples Nacional, Lucro Presumido ou Real + ISS/ICMS). Qualquer proposta que omita tributos obrigatórios ou use alíquota incompatível com o enquadramento fiscal é materialmente irregular.
2. **Pilar Trabalhista / Técnico (Pisos, CCT e Encargos):** salários abaixo do piso da categoria/CCT, ausência de encargos sociais/previdenciários ou omissão de profissionais legalmente obrigatórios (engenheiro, médico, técnico, responsável com conselho de classe + ART/RRT/TRT).
3. **Pilar de Insumos, Equipamentos e Logística:** materiais de consumo, calibração de instrumentos, frete/deslocamento presencial até o órgão, hospedagem/alimentação quando exigida atuação in loco.
4. **Pilar de Viabilidade Física (Prazo × Volume):** compare o volume exigido no TR com o prazo de execução. Calcule o custo mínimo de horas técnicas necessárias para entregar o objeto sem violação de normas técnicas.
5. **Pilar de Coerência Matemática (Receita Líquida vs. Custo Direto):**
   $$\text{Resultado Líquido} = \text{Preço Ofertado} - (\text{Tributos} + \text{Custo Direto Mínimo} + \text{Logística/Taxas})$$
   Se o resultado líquido for **negativo** (déficit operacional não justificado por renúncia legítima de bens próprios — art. 59, § 2º e incisos), a inexequibilidade está objetivamente comprovada.

### Fase 4 — Geração Determinística da Planilha Forense (`.xlsx`)
Nunca faça contas de cabeça nem gere tabelas estáticas sem fórmulas. Monte o JSON estruturado do caso (seguindo `scripts/exemplo_entrada.json`) e execute:

```bash
python scripts/gerar_planilha_exequibilidade.py --input caso.json --output PLANILHA_FORENSE_EXEQUIBILIDADE.xlsx
```

O script gera automaticamente uma pasta de trabalho Excel profissional com **fórmulas nativas dinâmicas** contendo:
- **Aba 1 (`Resumo_Executivo`):** KPIs do certame, desconto ofertado, gatilho legal (50%/75%), déficit financeiro real e veredito técnico;
- **Aba 2 (`Auditoria_Item_a_Item`):** comparação *Orçado × Ofertado × Custo Mínimo Incompressível × Tributos × Saldo Líquido* com alertas visuais condicionais;
- **Aba 3 (`Matriz_Legal_Edital`):** cruzamento cláusula a cláusula entre as falhas encontradas, os itens do Edital e os dispositivos da Lei nº 14.133/2021.

### Fase 5 — Emissão do Relatório de Decisão Administrativa (`.md` e `.docx`)
Use `templates/relatorio-decisao-inexequibilidade.md` ou gere o documento oficial em Word pronto para assinatura e juntada aos autos:

```bash
python scripts/gerar_decisao_docx.py --input caso.json --output RELATORIO_DECISAO_EXEQUIBILIDADE.docx
```

O relatório inclui:
1. Identificação do certame e síntese cronológica da sessão pública;
2. Resumo das diligências realizadas (prova de contraditório — Súmula 262/TCU);
3. Análise técnica e matemática item a item (com tabela extraída da planilha forense);
4. Enquadramento jurídico preciso nos **itens do Edital** e na **Lei nº 14.133/2021** (art. 59, III, IV e §§ 2º/4º);
5. **Dispositivo Decisório** (Classificação/Aceitação ou Desclassificação Motivada + convocação do licitante subsequente na ordem de classificação);
6. **Análise de Encaminhamento Sancionatório (Arts. 155 e 156 da Lei nº 14.133/2021):** bloco opcional aplicável quando houver desistência imotivada, recusa em responder à diligência ou conduta temerária que tumultue o certame.

---

## ⚠️ 3. Travas de Segurança Jurídica (Anti-Nulidade)

- **Nunca desclassifique sem diligência prévia:** violar a Súmula 262 do TCU anula o ato no Tribunal de Contas ou no Judiciário.
- **Distinga inexequibilidade de item isolado vs. preço global:** conforme o edital e a jurisprudência do TCU, itens isolados abaixo do custo não bastam se o preço global for exequível e não houver jogo de planilha.
- **Imparcialidade absoluta:** a linguagem do relatório deve ser estritamente técnica, impessoal, proporcional e vinculada aos princípios da legalidade, motivação, economicidade e seleção da proposta apta a gerar o resultado mais vantajoso (art. 11 da Lei nº 14.133/2021).
- **Revisão humana obrigatória:** os documentos gerados são minutas técnicas de apoio à decisão e devem ser conferidos, validados e assinados pela autoridade competente (Agente de Contratação / Pregoeiro / Equipe Técnica).
