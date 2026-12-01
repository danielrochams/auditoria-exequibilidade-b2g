#!/usr/bin/env python3
"""
Gerador Determinístico de Planilha Forense de Exequibilidade (.xlsx)
Base Legal: Lei nº 14.133/2021 (Art. 59) | IN SEGES/ME nº 73/2022 (Art. 34) | Súmula 262/TCU
"""

import argparse
import json
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


# Paleta institucional sobria (GovTech / Controle Externo)
NAVY = "1B365D"
SLATE = "2C4D75"
LIGHT_BG = "EEF3F8"
ZEBRA = "F9FAFC"
RED_BG = "FDE8E8"
RED_TXT = "9B1C1C"
GREEN_BG = "DEF7EC"
GREEN_TXT = "03543F"
AMBER_BG = "FEF3C7"
AMBER_TXT = "92400E"
BORDER_COLOR = "CBD5E1"

thin_side = Side(style="thin", color=BORDER_COLOR)
med_navy = Side(style="medium", color=NAVY)
CELL_BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
TOTAL_BORDER = Border(left=thin_side, right=thin_side, top=med_navy, bottom=med_navy)

FONT_TITLE = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
FONT_SUBTITLE = Font(name="Calibri", size=10, italic=True, color="E2E8F0")
FONT_SEC = Font(name="Calibri", size=11, bold=True, color=NAVY)
FONT_HDR = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
FONT_DATA = Font(name="Calibri", size=10, color="1E293B")
FONT_BOLD = Font(name="Calibri", size=10, bold=True, color="1E293B")
FONT_RED = Font(name="Calibri", size=10, bold=True, color=RED_TXT)
FONT_GREEN = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
FONT_AMBER = Font(name="Calibri", size=10, bold=True, color=AMBER_TXT)

FMT_BRL = 'R$ #,##0.00;[Red]-R$ #,##0.00;"-"'
FMT_PCT = "0.00%"
FMT_INT = "#,##0"


def style_banner(ws, max_col, title, subtitle):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c1 = ws.cell(1, 1, title)
    c2 = ws.cell(2, 1, subtitle)
    c1.font = FONT_TITLE
    c2.font = FONT_SUBTITLE
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    fill_navy = PatternFill("solid", fgColor=NAVY)
    fill_slate = PatternFill("solid", fgColor=SLATE)
    for col in range(1, max_col + 1):
        ws.cell(1, col).fill = fill_navy
        ws.cell(2, col).fill = fill_slate
    ws.row_dimensions[1].height = 28
    ws.row_dimensions[2].height = 20


def build_auditoria_itens(wb, data):
    ws = wb.create_sheet("Auditoria_Item_a_Item")
    ws.views.sheetView[0].showGridLines = True

    proc = data["processo"]
    forn = data["fornecedor"]
    itens = data["itens"]
    aliquota_trib = float(forn.get("aliquota_tributaria_efetiva", 0.0))

    headers = [
        "Item",
        "Descrição do Objeto / Serviço",
        "Unid.",
        "Qtd.",
        "Unit. Orçado (R$)",
        "Total Orçado (R$)",
        "Unit. Ofertado (R$)",
        "Total Ofertado (R$)",
        "Desconto (%)",
        "Custo Direto Mín. Unit. (R$)",
        "Custo Direto Mín. Total (R$)",
        "Tributos Obrigatórios (R$)",
        "Custo Total Incompressível (R$)",
        "Saldo / Déficit Líquido (R$)",
        "Margem Real (%)",
        "Diagnóstico",
    ]

    style_banner(
        ws,
        len(headers),
        f"AUDITORIA FORENSE ITEM A ITEM — {proc['modalidade']} ({proc['orgao']})",
        f"Fornecedor: {forn['razao_social']} (CNPJ {forn['cnpj']}) | Regime Tributário: {forn['regime_tributario']} ({aliquota_trib*100:.2f}%)",
    )

    # Linha de parâmetro tributário referenciável por fórmula
    ws.cell(4, 1, "Alíquota Tributária Efetiva Aplicada:").font = FONT_BOLD
    ws.merge_cells("A4:C4")
    c_aliq = ws.cell(4, 4, aliquota_trib)
    c_aliq.font = FONT_BOLD
    c_aliq.number_format = FMT_PCT
    c_aliq.fill = PatternFill("solid", fgColor=AMBER_BG)
    c_aliq.border = CELL_BORDER
    ws.cell(4, 5, "Base: Receita Bruta Ofertada (impostos irredutíveis)").font = Font(name="Calibri", size=9, italic=True, color="475569")
    ws.merge_cells("E4:J4")

    hdr_row = 6
    fill_hdr = PatternFill("solid", fgColor=SLATE)
    for idx, h in enumerate(headers, start=1):
        c = ws.cell(hdr_row, idx, h)
        c.font = FONT_HDR
        c.fill = fill_hdr
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = CELL_BORDER
    ws.row_dimensions[hdr_row].height = 30

    start_row = hdr_row + 1
    for i, item in enumerate(itens):
        r = start_row + i
        fill_row = PatternFill("solid", fgColor=ZEBRA if i % 2 == 1 else "FFFFFF")

        ws.cell(r, 1, item["item"]).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(r, 2, item["descricao"]).alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        ws.cell(r, 3, item["unidade"]).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(r, 4, float(item["quantidade"])).number_format = FMT_INT
        ws.cell(r, 5, float(item["valor_unit_orcado"])).number_format = FMT_BRL
        ws.cell(r, 6, f"=D{r}*E{r}").number_format = FMT_BRL
        ws.cell(r, 7, float(item["valor_unit_ofertado"])).number_format = FMT_BRL
        ws.cell(r, 8, f"=D{r}*G{r}").number_format = FMT_BRL
        ws.cell(r, 9, f"=IF(F{r}>0,1-(H{r}/F{r}),0)").number_format = FMT_PCT
        ws.cell(r, 10, float(item["custo_min_unit_incompressivel"])).number_format = FMT_BRL
        ws.cell(r, 11, f"=D{r}*J{r}").number_format = FMT_BRL
        ws.cell(r, 12, f"=H{r}*$D$4").number_format = FMT_BRL
        ws.cell(r, 13, f"=K{r}+L{r}").number_format = FMT_BRL
        ws.cell(r, 14, f"=H{r}-M{r}").number_format = FMT_BRL
        ws.cell(r, 15, f"=IF(H{r}>0,N{r}/H{r},0)").number_format = FMT_PCT
        ws.cell(r, 16, f'=IF(N{r}<0,"INEXEQUÍVEL (DÉFICIT)",IF(O{r}<0.05,"ATENÇÃO (MARGEM CRÍTICA)","EXEQUÍVEL"))')

        # Estilização condicional estática baseada no cálculo esperado (Excel também recalcula)
        tot_of = float(item["quantidade"]) * float(item["valor_unit_ofertado"])
        custo_tot = float(item["quantidade"]) * float(item["custo_min_unit_incompressivel"]) + tot_of * aliquota_trib
        saldo = tot_of - custo_tot

        for col in range(1, len(headers) + 1):
            c = ws.cell(r, col)
            c.font = FONT_DATA
            c.fill = fill_row
            c.border = CELL_BORDER

        c_saldo = ws.cell(r, 14)
        c_diag = ws.cell(r, 16)
        c_diag.alignment = Alignment(horizontal="center", vertical="center")
        if saldo < 0:
            c_saldo.font = FONT_RED
            c_saldo.fill = PatternFill("solid", fgColor=RED_BG)
            c_diag.font = FONT_RED
            c_diag.fill = PatternFill("solid", fgColor=RED_BG)
        elif tot_of > 0 and (saldo / tot_of) < 0.05:
            c_saldo.font = FONT_AMBER
            c_saldo.fill = PatternFill("solid", fgColor=AMBER_BG)
            c_diag.font = FONT_AMBER
            c_diag.fill = PatternFill("solid", fgColor=AMBER_BG)
        else:
            c_saldo.font = FONT_GREEN
            c_saldo.fill = PatternFill("solid", fgColor=GREEN_BG)
            c_diag.font = FONT_GREEN
            c_diag.fill = PatternFill("solid", fgColor=GREEN_BG)

        ws.row_dimensions[r].height = 28

    end_row = start_row + len(itens) - 1
    tot_row = end_row + 1
    fill_tot = PatternFill("solid", fgColor=LIGHT_BG)

    ws.cell(tot_row, 1, "TOTAL").alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(tot_row, 2, "CONSOLIDADO DO LOTE / PROCESSO")
    ws.cell(tot_row, 4, f"=SUM(D{start_row}:D{end_row})").number_format = FMT_INT
    ws.cell(tot_row, 6, f"=SUM(F{start_row}:F{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 8, f"=SUM(H{start_row}:H{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 9, f"=IF(F{tot_row}>0,1-(H{tot_row}/F{tot_row}),0)").number_format = FMT_PCT
    ws.cell(tot_row, 11, f"=SUM(K{start_row}:K{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 12, f"=SUM(L{start_row}:L{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 13, f"=SUM(M{start_row}:M{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 14, f"=SUM(N{start_row}:N{end_row})").number_format = FMT_BRL
    ws.cell(tot_row, 15, f"=IF(H{tot_row}>0,N{tot_row}/H{tot_row},0)").number_format = FMT_PCT
    ws.cell(tot_row, 16, f'=IF(N{tot_row}<0,"INEXEQUÍVEL (DÉFICIT GLOBAL)","EXEQUÍVEL")')

    for col in range(1, len(headers) + 1):
        c = ws.cell(tot_row, col)
        c.font = FONT_BOLD
        c.fill = fill_tot
        c.border = TOTAL_BORDER
    ws.cell(tot_row, 16).alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[tot_row].height = 24

    # Larguras
    widths = [8, 42, 8, 8, 16, 17, 16, 17, 13, 18, 19, 17, 20, 19, 13, 24]
    for idx, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w

    ws.freeze_panes = "C7"
    return tot_row


def build_resumo_executivo(wb, data, tot_row):
    ws = wb.active
    ws.title = "Resumo_Executivo"
    ws.views.sheetView[0].showGridLines = True

    proc = data["processo"]
    forn = data["fornecedor"]
    natureza = proc.get("natureza_objeto", "servicos_gerais")
    gatilho_pct = 0.75 if natureza == "obras_engenharia" else 0.50
    gatilho_label = "75% (Obras/Engenharia — Art. 59, § 4º, Lei 14.133/21)" if gatilho_pct == 0.75 else "50% (Bens/Serviços Gerais — Art. 34, IN 73/2022)"

    style_banner(
        ws,
        6,
        "PAINEL FORENSE DE EXEQUIBILIDADE — LEI Nº 14.133/2021",
        f"{proc['orgao']} | {proc['modalidade']} | Processo nº {proc['numero_processo']}",
    )

    # Bloco 1: Identificação
    ws.cell(4, 1, "1. IDENTIFICAÇÃO DO CERTAME E DA LICITANTE ANALISADA").font = FONT_SEC
    info_rows = [
        ("Órgão Licitante", proc["orgao"], "Modalidade / Edital", proc["modalidade"]),
        ("Processo Administrativo", proc["numero_processo"], "Lote / Item Analisado", proc.get("lote_analisado", "Lote Único")),
        ("Prazo de Execução (TR)", proc.get("prazo_execucao", "Conforme TR"), "Gatilho Legal Aplicável", gatilho_label),
        ("Licitante Auditada", forn["razao_social"], "CNPJ", forn["cnpj"]),
        ("Regime Tributário", forn["regime_tributario"], "Data da Auditoria", proc.get("data_auditoria", "")),
    ]
    for idx, (k1, v1, k2, v2) in enumerate(info_rows, start=5):
        ws.cell(idx, 1, k1).font = FONT_BOLD
        ws.cell(idx, 1).fill = PatternFill("solid", fgColor=LIGHT_BG)
        ws.cell(idx, 2, v1).font = FONT_DATA
        ws.merge_cells(start_row=idx, start_column=2, end_row=idx, end_column=3)
        ws.cell(idx, 4, k2).font = FONT_BOLD
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=LIGHT_BG)
        ws.cell(idx, 5, v2).font = FONT_DATA
        ws.merge_cells(start_row=idx, start_column=5, end_row=idx, end_column=6)
        for col in range(1, 7):
            ws.cell(idx, col).border = CELL_BORDER
        ws.row_dimensions[idx].height = 22

    # Bloco 2: Indicadores Financeiros (Fórmulas referenciando Auditoria_Item_a_Item)
    ws.cell(11, 1, "2. DEMONSTRATIVO FINANCEIRO CONSOLIDADO (FÓRMULAS DINÂMICAS)").font = FONT_SEC
    kpis = [
        ("Valor Global Estimado pela Administração (Teto)", f"=Auditoria_Item_a_Item!F{tot_row}", FMT_BRL, "Referência orçamentária oficial do Edital"),
        ("Parâmetro Legal de Indício de Inexequibilidade", gatilho_pct, FMT_PCT, gatilho_label),
        ("Valor-Limite do Parâmetro Legal (R$)", "=B12*B13", FMT_BRL, "Ofertas abaixo deste valor exigem diligência obrigatória (Súmula 262/TCU)"),
        ("Valor Global Ofertado pela Licitante", f"=Auditoria_Item_a_Item!H{tot_row}", FMT_BRL, "Lance final / proposta readequada em análise"),
        ("Percentual da Oferta sobre o Orçamento (%)", "=IF(B12>0,B15/B12,0)", FMT_PCT, "Proporção do valor ofertado frente ao orçamento estimado"),
        ("Desconto Global Ofertado (%)", "=IF(B12>0,1-(B15/B12),0)", FMT_PCT, "Deságio nominal frente ao teto do Edital"),
        ("Custo Direto Mínimo Incompressível (sem tributos)", f"=Auditoria_Item_a_Item!K{tot_row}", FMT_BRL, "Mão de obra, encargos, insumos, taxas e logística mínimos do TR"),
        ("Tributos Obrigatórios sobre o Faturamento", f"=Auditoria_Item_a_Item!L{tot_row}", FMT_BRL, "Incidência tributária legal irredutível sobre a oferta"),
        ("Custo Total Incompressível (Direto + Tributos)", f"=Auditoria_Item_a_Item!M{tot_row}", FMT_BRL, "Piso mínimo matemático de sobrevivência operacional"),
        ("SALDO / DÉFICIT LÍQUIDO APURADO (R$)", f"=Auditoria_Item_a_Item!N{tot_row}", FMT_BRL, "Resultado = Oferta - Custo Total Incompressível (negativo = prejuízo certo)"),
        ("VEREDITO TÉCNICO PRELIMINAR", '=IF(B21<0,"INEXEQUÍVEL — PROPOSTA DEFICITÁRIA (DESCLASSIFICAÇÃO APÓS DILIGÊNCIA)",IF(B15<B14,"INDÍCIO DE INEXEQUIBILIDADE — MANTER DILIGÊNCIA","EXEQUÍVEL"))', "@", "Conclusão vinculada ao Art. 59 da Lei nº 14.133/2021 e Súmula 262/TCU"),
    ]

    for offset, (label, formula, fmt, obs) in enumerate(kpis):
        r = 12 + offset
        ws.cell(r, 1, label).font = FONT_BOLD if r in (21, 22) else FONT_DATA
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=1)
        val_cell = ws.cell(r, 2, formula)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
        val_cell.number_format = fmt
        val_cell.font = FONT_BOLD if r in (12, 15, 20, 21, 22) else FONT_DATA
        val_cell.alignment = Alignment(horizontal="right" if fmt != "@" else "center", vertical="center", wrap_text=True)

        obs_cell = ws.cell(r, 4, obs)
        ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=6)
        obs_cell.font = Font(name="Calibri", size=9, italic=True, color="475569")
        obs_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

        fill_r = PatternFill("solid", fgColor=ZEBRA if offset % 2 == 1 else "FFFFFF")
        if r in (21, 22):
            fill_r = PatternFill("solid", fgColor=RED_BG)
            val_cell.font = FONT_RED
            ws.cell(r, 1).font = FONT_RED

        for col in range(1, 7):
            ws.cell(r, col).fill = fill_r
            ws.cell(r, col).border = TOTAL_BORDER if r in (21, 22) else CELL_BORDER
        ws.row_dimensions[r].height = 26 if r == 22 else 22

    # Bloco 3: Checklist de Viabilidade Física
    fis = data.get("viabilidade_fisica", {})
    if fis:
        ws.cell(24, 1, "3. TESTE DE VIABILIDADE FÍSICA (PRAZO × VOLUME DO TERMO DE REFERÊNCIA)").font = FONT_SEC
        fis_rows = [
            ("Volume Total de Entregas Exigidas", fis.get("volume_entregas", "-")),
            ("Prazo Físico de Execução (TR)", fis.get("prazo_dias", "-")),
            ("Horas Técnicas Mínimas Estimadas", fis.get("horas_tecnicas_minimas", "-")),
            ("Valor Médio Ofertado por Entrega", f"=IF({fis.get('qtd_entregas_numerico', 1)}>0,B15/{fis.get('qtd_entregas_numerico', 1)},0)"),
            ("Diagnóstico Operacional", fis.get("diagnostico", "-")),
        ]
        for idx, (k, v) in enumerate(fis_rows, start=25):
            ws.cell(idx, 1, k).font = FONT_BOLD
            ws.cell(idx, 1).fill = PatternFill("solid", fgColor=LIGHT_BG)
            cv = ws.cell(idx, 2, v)
            ws.merge_cells(start_row=idx, start_column=2, end_row=idx, end_column=6)
            cv.font = FONT_BOLD if idx == 28 else FONT_DATA
            if idx == 28:
                cv.number_format = FMT_BRL
                cv.alignment = Alignment(horizontal="left", vertical="center")
            else:
                cv.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            for col in range(1, 7):
                ws.cell(idx, col).border = CELL_BORDER
            ws.row_dimensions[idx].height = 26 if idx == 29 else 22

    col_widths = [46, 18, 16, 24, 24, 24]
    for idx, w in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w


def build_matriz_legal(wb, data):
    ws = wb.create_sheet("Matriz_Legal_Edital")
    ws.views.sheetView[0].showGridLines = True

    proc = data["processo"]
    inconsistencias = data.get("inconsistencias_legais", [])

    headers = [
        "#",
        "Pilar Auditado",
        "Inconsistência Objetiva Apurada",
        "Cláusula do Edital / TR Violada",
        "Dispositivo Legal (Lei 14.133/21 e TCU)",
        "Impacto na Aceitabilidade",
    ]
    style_banner(
        ws,
        len(headers),
        f"MATRIZ DE ENQUADRAMENTO EDITALÍCIO E LEGAL — {proc['modalidade']}",
        "Vinculação direta entre os achados técnicos da auditoria, as cláusulas do Edital/TR e a Lei nº 14.133/2021",
    )

    hdr_row = 4
    fill_hdr = PatternFill("solid", fgColor=SLATE)
    for idx, h in enumerate(headers, start=1):
        c = ws.cell(hdr_row, idx, h)
        c.font = FONT_HDR
        c.fill = fill_hdr
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = CELL_BORDER
    ws.row_dimensions[hdr_row].height = 28

    for i, inc in enumerate(inconsistencias, start=1):
        r = hdr_row + i
        fill_r = PatternFill("solid", fgColor=ZEBRA if i % 2 == 0 else "FFFFFF")
        vals = [
            i,
            inc.get("pilar", ""),
            inc.get("descricao", ""),
            inc.get("clausula_edital", ""),
            inc.get("base_legal", ""),
            inc.get("impacto", "Desclassificação (Art. 59, III e IV)"),
        ]
        for col, v in enumerate(vals, start=1):
            c = ws.cell(r, col, v)
            c.font = FONT_RED if col == 6 and "Desclassifica" in str(v) else FONT_DATA
            c.fill = PatternFill("solid", fgColor=RED_BG) if col == 6 and "Desclassifica" in str(v) else fill_r
            c.alignment = Alignment(horizontal="center" if col in (1, 2) else "left", vertical="center", wrap_text=True)
            c.border = CELL_BORDER
        ws.row_dimensions[r].height = 42

    widths = [6, 22, 46, 28, 32, 26]
    for idx, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A5"


def main():
    parser = argparse.ArgumentParser(description="Gera Planilha Forense de Exequibilidade (.xlsx) com fórmulas dinâmicas.")
    parser.add_argument("--input", required=True, help="Caminho do arquivo JSON de entrada")
    parser.add_argument("--output", required=True, help="Caminho do arquivo .xlsx de saída")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    data = json.loads(in_path.read_text(encoding="utf-8"))
    wb = Workbook()
    tot_row = build_auditoria_itens(wb, data)
    build_resumo_executivo(wb, data, tot_row)
    build_matriz_legal(wb, data)

    wb.save(out_path)
    print(f"[OK] Planilha forense gerada com sucesso: {out_path}")


if __name__ == "__main__":
    main()
