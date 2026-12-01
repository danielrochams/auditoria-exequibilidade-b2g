#!/usr/bin/env python3
"""
Gerador de Relatório Técnico e Decisão Administrativa de Exequibilidade (.docx)
Base Legal: Lei nº 14.133/2021 (Arts. 11, 59, 155 e 156) | Súmula nº 262 do TCU
"""

import argparse
import json
import sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

NAVY_HEX = "1B365D"
LIGHT_HEX = "EEF3F8"
RED_HEX = "9B1C1C"
NAVY_RGB = RGBColor(0x1B, 0x36, 0x5D)
DARK_RGB = RGBColor(0x1E, 0x29, 0x3B)
RED_RGB = RGBColor(0x9B, 0x1C, 0x1C)


def fmt_brl(val: float) -> str:
    s = f"{abs(val):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"-R$ {s}" if val < 0 else f"R$ {s}"


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)


def add_heading_sec(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.color.rgb = NAVY_RGB
    return p


def add_body(doc, text, bold_prefix=None, space_after=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = DARK_RGB
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = DARK_RGB
    return p


def main():
    parser = argparse.ArgumentParser(description="Gera Relatório Técnico e Decisão Administrativa de Exequibilidade (.docx).")
    parser.add_argument("--input", required=True, help="Caminho do arquivo JSON de entrada")
    parser.add_argument("--output", required=True, help="Caminho do arquivo .docx de saída")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    proc = data["processo"]
    forn = data["fornecedor"]
    dilig = data.get("diligencia", {})
    itens = data["itens"]
    inconsistencias = data.get("inconsistencias_legais", [])
    sanc = data.get("encaminhamento_sancionatorio", {})

    aliquota = float(forn.get("aliquota_tributaria_efetiva", 0.0))
    total_orcado = sum(float(i["quantidade"]) * float(i["valor_unit_orcado"]) for i in itens)
    total_ofertado = sum(float(i["quantidade"]) * float(i["valor_unit_ofertado"]) for i in itens)
    total_custo_dir = sum(float(i["quantidade"]) * float(i["custo_min_unit_incompressivel"]) for i in itens)
    total_trib = total_ofertado * aliquota
    total_incompressivel = total_custo_dir + total_trib
    saldo_global = total_ofertado - total_incompressivel
    desconto_pct = (1 - (total_ofertado / total_orcado)) * 100 if total_orcado > 0 else 0.0
    prop_orcado = (total_ofertado / total_orcado) * 100 if total_orcado > 0 else 0.0
    natureza = proc.get("natureza_objeto", "servicos_gerais")
    gatilho = "75%" if natureza == "obras_engenharia" else "50%"

    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Cm(2.0)
        sec.bottom_margin = Cm(2.0)
        sec.left_margin = Cm(2.2)
        sec.right_margin = Cm(2.2)

    # Cabeçalho Institucional
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    t.paragraph_format.space_after = Pt(2)
    rt = t.add_run(proc["orgao"].upper())
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(13)
    rt.font.color.rgb = NAVY_RGB

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.paragraph_format.space_after = Pt(10)
    rsub = sub.add_run("RELATÓRIO TÉCNICO DE AUDITORIA DE EXEQUIBILIDADE E DECISÃO ADMINISTRATIVA")
    rsub.bold = True
    rsub.font.name = "Calibri"
    rsub.font.size = Pt(11)
    rsub.font.color.rgb = DARK_RGB

    # Tabela Resumo de Identificação
    meta_tbl = doc.add_table(rows=5, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta_tbl)
    meta_rows = [
        ("Modalidade / Processo", f"{proc['modalidade']} — Processo nº {proc['numero_processo']}"),
        ("Objeto", proc["objeto"]),
        ("Licitante Auditada", f"{forn['razao_social']} — CNPJ {forn['cnpj']} ({forn['regime_tributario']})"),
        ("Valor Estimado x Ofertado", f"Orçado: {fmt_brl(total_orcado)} | Ofertado: {fmt_brl(total_ofertado)} (Desconto de {desconto_pct:.2f}%)"),
        ("Resultado Matemático", f"Custo Incompressível: {fmt_brl(total_incompressivel)} | Saldo Líquido: {fmt_brl(saldo_global)}"),
    ]
    for r_idx, (k, v) in enumerate(meta_rows):
        c0, c1 = meta_tbl.rows[r_idx].cells
        set_cell_bg(c0, LIGHT_HEX)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.name = "Calibri"
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = NAVY_RGB

        p1 = c1.paragraphs[0]
        r1 = p1.add_run(v)
        r1.bold = (r_idx == 4)
        r1.font.name = "Calibri"
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RED_RGB if (r_idx == 4 and saldo_global < 0) else DARK_RGB

    # 1. Relatório Fático
    add_heading_sec(doc, "1. RELATÓRIO FÁTICO E CRONOLOGIA DA SESSÃO PÚBLICA")
    add_body(
        doc,
        f"Trata-se de análise técnica e jurídica acerca da exequibilidade da proposta apresentada pela licitante "
        f"{forn['razao_social']} (CNPJ {forn['cnpj']}) no âmbito da {proc['modalidade']} (Processo nº {proc['numero_processo']}), "
        f"cujo objeto consiste em: {proc['objeto']}. Encerrada a fase competitiva para o {proc.get('lote_analisado', 'Lote Único')}, "
        f"a referida licitante ofertou o lance final de {fmt_brl(total_ofertado)}, correspondente a apenas {prop_orcado:.2f}% "
        f"do valor global estimado pela Administração ({fmt_brl(total_orcado)}), perfazendo deságio de {desconto_pct:.2f}%.",
    )
    add_body(
        doc,
        f"Considerando que a oferta situou-se abaixo do patamar objetivo de {gatilho} previsto no instrumento convocatório e na "
        f"legislação de regência, configurou-se indício objetivo de inexequibilidade, impondo-se a abertura de diligência formal "
        f"com garantia plena de contraditório, nos termos do art. 59, § 2º, da Lei nº 14.133/2021 e da Súmula nº 262 do TCU.",
    )

    # 2. Diligência
    add_heading_sec(doc, "2. DA DILIGÊNCIA FORMAL E GARANTIA DO CONTRADITÓRIO (SÚMULA 262/TCU)")
    add_body(
        doc,
        f"Em {dilig.get('data_convocacao', 'sessão pública')}, a licitante foi formalmente intimada via sistema eletrônico para, "
        f"no prazo de {dilig.get('prazo_concedido', '02 (duas) horas úteis')}, encaminhar proposta readequada, planilha analítica "
        f"de custos e documentos comprobatórios de exequibilidade (notas fiscais, enquadramento tributário, composição de equipe e logística).",
    )
    add_body(
        doc,
        dilig.get("resumo_resposta", "A licitante não logrou comprovar objetivamente a viabilidade econômico-financeira de sua oferta."),
        bold_prefix="Síntese da Manifestação da Licitante: ",
    )

    # 3. Demonstração Matemática
    add_heading_sec(doc, "3. DEMONSTRAÇÃO TÉCNICA E MATEMÁTICA DA INEXEQUIBILIDADE")
    add_body(
        doc,
        "Abaixo apresenta-se o consolidado comparativo entre os valores estimados pela Administração, os preços ofertados pela "
        "licitante e os custos mínimos legais incompressíveis (custos diretos mínimos do Termo de Referência acrescidos dos "
        f"tributos obrigatórios estimados em {aliquota*100:.2f}% sobre a receita bruta):",
    )

    tbl = doc.add_table(rows=len(itens) + 2, cols=7)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)
    hdrs = ["Item", "Descrição", "Qtd.", "Orçado (R$)", "Ofertado (R$)", "Custo Mín.+Trib.", "Saldo/Déficit"]
    for j, h in enumerate(hdrs):
        cell = tbl.rows[0].cells[j]
        set_cell_bg(cell, NAVY_HEX)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for idx, it in enumerate(itens, start=1):
        q = float(it["quantidade"])
        orc = q * float(it["valor_unit_orcado"])
        ofe = q * float(it["valor_unit_ofertado"])
        cmin = q * float(it["custo_min_unit_incompressivel"]) + ofe * aliquota
        sal = ofe - cmin
        row_vals = [str(it["item"]), it["descricao"], f"{q:g}", fmt_brl(orc), fmt_brl(ofe), fmt_brl(cmin), fmt_brl(sal)]
        for j, v in enumerate(row_vals):
            cell = tbl.rows[idx].cells[j]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 1 else WD_ALIGN_PARAGRAPH.RIGHT if j >= 3 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(v)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.bold = (j == 6 and sal < 0)
            r.font.color.rgb = RED_RGB if (j == 6 and sal < 0) else DARK_RGB

    tot_vals = ["TOTAL", "Consolidado Global", "—", fmt_brl(total_orcado), fmt_brl(total_ofertado), fmt_brl(total_incompressivel), fmt_brl(saldo_global)]
    for j, v in enumerate(tot_vals):
        cell = tbl.rows[-1].cells[j]
        set_cell_bg(cell, LIGHT_HEX)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 1 else WD_ALIGN_PARAGRAPH.RIGHT if j >= 3 else WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(v)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RED_RGB if (j == 6 and saldo_global < 0) else NAVY_RGB

    # Viabilidade Física
    fis = data.get("viabilidade_fisica", {})
    if fis:
        add_body(
            doc,
            f"Volume exigido: {fis.get('volume_entregas', '-')}; Prazo de execução: {fis.get('prazo_dias', '-')}; "
            f"Horas técnicas mínimas: {fis.get('horas_tecnicas_minimas', '-')}. {fis.get('diagnostico', '')}",
            bold_prefix="Análise de Viabilidade Física (Prazo × Volume): ",
        )

    # 4. Enquadramento Editalício e Legal
    add_heading_sec(doc, "4. FUNDAMENTAÇÃO NO EDITAL E NA LEI Nº 14.133/2021")
    for idx, inc in enumerate(inconsistencias, start=1):
        add_body(
            doc,
            f"{inc.get('descricao', '')} [Edital/TR: {inc.get('clausula_edital', '-')} | Base Legal: {inc.get('base_legal', '-')}]",
            bold_prefix=f"4.{idx}. {inc.get('pilar', 'Achado Técnico')}: ",
            space_after=4,
        )

    # 5. Dispositivo Decisório
    add_heading_sec(doc, "5. DECISÃO ADMINISTRATIVA")
    veredito_desclass = saldo_global < 0 or data.get("decisao_forcar_desclassificacao", False)
    if veredito_desclass:
        add_body(
            doc,
            f"Diante da demonstração objetiva de que os custos mínimos incompressíveis ({fmt_brl(total_incompressivel)}) "
            f"ultrapassam substancialmente o valor ofertado ({fmt_brl(total_ofertado)}), resultando em déficit operacional de "
            f"{fmt_brl(saldo_global)}, bem como da ausência de comprovação documental idônea após regular diligência, "
            f"com fundamento no art. 11, incisos I e III, e no art. 59, incisos III e IV e § 2º, da Lei Federal nº 14.133/2021, "
            f"em estrita observância à Súmula nº 262 do TCU e às cláusulas vinculantes do Edital, DECIDO:",
        )
        add_body(doc, f"DESCLASSIFICAR a proposta da licitante {forn['razao_social']} (CNPJ {forn['cnpj']}) para o {proc.get('lote_analisado', 'Lote Único')}, por manifesta inexequibilidade e ausência de comprovação econômico-financeira;", bold_prefix="1) ")
        add_body(doc, "DETERMINAR a convocação da licitante subsequente na ordem de classificação para exame de aceitabilidade, negociação e habilitação, na forma do Edital;", bold_prefix="2) ")
        if sanc.get("aplicavel", False):
            add_body(
                doc,
                f"ENCAMINHAR cópia integral da ata da sessão, dos registros de diligência e desta decisão à Autoridade Competente "
                f"para avaliação quanto à instauração de Processo Administrativo Sancionatório ({sanc.get('base_legal', 'arts. 155 e 156 da Lei nº 14.133/2021')}), "
                f"em razão de {sanc.get('motivo', 'conduta irregular/não manutenção de proposta')}, assegurados o contraditório e a ampla defesa.",
                bold_prefix="3) ",
            )
    else:
        add_body(
            doc,
            f"Considerando a demonstração objetiva de viabilidade econômica ({fmt_brl(saldo_global)} de saldo positivo após custos incompressíveis e tributos), "
            f"DECIDO ACEITAR a proposta da licitante {forn['razao_social']} quanto ao critério de exequibilidade, prosseguindo-se à fase de habilitação.",
        )

    # Assinatura
    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(18)
    p_loc.add_run(f"{proc.get('municipio_uf', 'Município/UF')}, {proc.get('data_auditoria', 'Data')}.")

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sig.paragraph_format.space_before = Pt(24)
    rs1 = p_sig.add_run("_________________________________________________\n")
    rs2 = p_sig.add_run(f"{proc.get('agente_contratacao', 'AGENTE DE CONTRATAÇÃO / PREGOEIRO')}\n")
    rs2.bold = True
    rs3 = p_sig.add_run(proc.get("cargo_portaria", "Agente de Contratação / Pregoeiro(a)"))
    for rr in (rs1, rs2, rs3):
        rr.font.name = "Calibri"
        rr.font.size = Pt(10)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out_path)
    print(f"[OK] Relatório de decisão (.docx) gerado com sucesso: {out_path}")


if __name__ == "__main__":
    main()
