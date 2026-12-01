# Matriz de Custos Incompressíveis por Segmento

Use esta matriz na **Fase 3** da auditoria para verificar se a planilha de custos do fornecedor omite ou subestima custos mínimos legalmente irredutíveis.

---

## 1. Fórmula-Base da Auditoria Matemática

Para cada item (e para o valor global do lote):

$$\text{Receita Líquida Pós-Tributos} = \text{Preço Ofertado} \times (1 - \text{Alíquota Tributária Efetiva})$$

$$\text{Custo Mínimo Incompressível} = \text{Mão de Obra + Encargos} + \text{Insumos/Materiais} + \text{Logística/Deslocamento} + \text{Taxas/ART/RRT/Certificações}$$

$$\text{Saldo Operacional Real} = \text{Receita Líquida Pós-Tributos} - \text{Custo Mínimo Incompressível}$$

- **Saldo < 0 (Negativo):** há **déficit operacional comprovado**. Sem comprovação documental legítima de subsídio permitido (ex.: renúncia de materiais/instalações de propriedade do próprio licitante — art. 59) ou custo de oportunidade auditável, a proposta é **materialmente inexequível**.
- **Saldo ≥ 0, porém baseado em premissas ilegais** (omissão de ISS/Simples, salário abaixo da CCT, ausência de profissional habilitado exigido em lei): a proposta é **juridicamente inexequível / irregular**.

---

## 2. Parâmetros Mínimos por Tipo de Objeto

### A) Serviços Técnicos Especializados (SST, Engenharia Consultiva, Laudos, TI, Projetos)
1. **Tributos sobre Faturamento:**
   - Simples Nacional (Anexo III: a partir de ~6% na 1ª faixa até ~19,5%; Anexo V: a partir de 15,5% sem Fator R);
   - Lucro Presumido (serviços): PIS (0,65%) + COFINS (3,00%) + ISS (2% a 5%) + IRPJ/CSLL efetivo (~4,8% + 2,88%) = **~13,33% a 16,33%**.
2. **Responsabilidade Técnica e Taxas de Conselho:** ART (CREA), RRT (CAU), TRT (CFT) ou registros exigidos (CRM/CREA/CRA). Verificar se há custo unitário de recolhimento obrigatório por laudo/projeto/unidade.
3. **Teste Físico de Horas-Homem (Prazo × Volume):**
   - Calcular: $\text{Horas Totais Mínimas} = \text{Qtd. de Entregas} \times \text{Horas Técnicas Mínimas por Entrega}$.
   - Confrontar com o **prazo corrido do TR** (ex.: 30 dias corridos = ~22 dias úteis = 176h por profissional). Se o volume exige 4 profissionais em tempo integral, o custo mínimo deve refletir a equipe inteira + encargos/honorários.
4. **Visitas Técnicas in loco / Avaliações Quantitativas:** deslocamento (km/passagens), diárias/hospedagem, locação ou depreciação + calibração de equipamentos de medição (dosímetro, decibelímetro, luxímetro, IBUTG, bombas gravimétricas, análises laboratoriais).

### B) Serviços com Dedicação Exclusiva de Mão de Obra (DEMO — Limpeza, Vigilância, Apoio)
1. **Salário-base + Adicionais (insalubridade/periculosidade/noturno):** estritamente vinculados à **Convenção Coletiva de Trabalho (CCT)** vigente na base territorial.
2. **Encargos Sociais e Trabalhistas (Módulo 2 da IN 05/2017):** INSS, FGTS, 13º, férias + 1/3, provisão rescisória (conta vinculada).
3. **Benefícios Obrigatórios da CCT:** vale-alimentação, vale-transporte (deduzidos até 6% do salário), plano de saúde/odontológico, seguro de vida, uniformes e EPIs.
4. **Tributos:** PIS, COFINS e ISS (conforme regime tributário comprovado por balanço/DAS).

### C) Obras e Serviços de Engenharia
1. **Referenciais Oficiais:** SINAPI, SICRO, ORSE ou tabelas oficiais adotadas no orçamento-base.
2. **Gatilho Legal:** Art. 59, § 4º (abaixo de **75%** do valor orçado) e § 5º (garantia adicional abaixo de **85%**).
3. **BDI e Encargos Sociais:** verificar se não há subestimação de administração local, mobilização/desmobilização, canteiro e tributos (ISS, PIS/COFINS, CPRB quando aplicável).

### D) Fornecimento de Bens / Materiais Mercantis
1. **Custo de Aquisição Comprovado:** exigir nota fiscal recente, tabela oficial de fabricante ou orçamento vinculante de distribuidor autorizado para a **marca/modelo exata ofertada**.
2. **Tributos Incidentes:** ICMS (alíquota interna/interestadual + DIFAL quando aplicável), PIS/COFINS ou faixa real do Simples Nacional (Anexo I).
3. **Frete CIF e Logística:** custo de entrega no endereço do órgão (especialmente cargas fracionadas, perecíveis/refrigeradas ou entregas parceladas).

---

## 3. Sinais Clássicos de Erro Material ou Inexequibilidade (Red Flags)

| Red Flag | Como Identificar | Ação Recomendada na Diligência |
| :--- | :--- | :--- |
| **Valor mensal lançado como global** | Lance equivale a ~1/12 (ou ~8,3%) do valor estimado | Questionar expressamente se o valor ofertado contempla a totalidade do quantitativo/vigência do TR |
| **Omissão de tributos** | Planilha sem linha de ISS/Simples/PIS/COFINS ou com alíquota 0% sem isenção legal | Exigir comprovante do regime tributário (PGDAS-D / ECF / Certidão) e recálculo |
| **Custo unitário simbólico** | Valor unitário inferior ao custo de insumo básico ou taxa oficial (ex.: ART/exame/frete) | Exigir nota fiscal/contrato vigente que sustente o custo declarado |
| **Impossibilidade temporal** | Volume de entregas impossível de executar no prazo com a equipe precificada | Exigir cronograma físico-financeiro e dimensionamento nominal da equipe técnica |
| **Declaração genérica sem números** | Fornecedor responde *"garanto que executo"* sem juntar planilha analítica | Enquadrar diretamente no **art. 59, inciso IV, da Lei nº 14.133/2021** |
