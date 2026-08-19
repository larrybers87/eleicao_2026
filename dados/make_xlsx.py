# -*- coding: utf-8 -*-
exec(open('build_data.py').read())

import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Análise de Propostas"

headers = ["Candidato", "Eixo/Tema", "Subtítulo/Localização", "Proposta (resumo)",
           "Cor", "Opinião/Análise", "Comparação Internacional"]

FONT_NAME = "Arial"
header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
header_font = Font(name=FONT_NAME, bold=True, color="FFFFFF", size=10)
thin = Side(style="thin", color="D1D5DB")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

color_fill = {
    "🟢": PatternFill(start_color="D1F2D1", end_color="D1F2D1", fill_type="solid"),
    "🟡": PatternFill(start_color="FFF3C4", end_color="FFF3C4", fill_type="solid"),
    "🔴": PatternFill(start_color="FBD2D2", end_color="FBD2D2", fill_type="solid"),
    "🟣": PatternFill(start_color="E3D5F7", end_color="E3D5F7", fill_type="solid"),
}

for c, h in enumerate(headers, start=1):
    cell = ws.cell(row=1, column=c, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = border
ws.row_dimensions[1].height = 24

widths = [26, 18, 42, 40, 8, 60, 55]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

r = 2
for row in ROWS:
    vals = [row["Candidato"], row["Eixo"], row["Localizacao"], row["Proposta"],
            row["Cor"], row["Analise"], row["Comparacao"]]
    for c, v in enumerate(vals, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.font = Font(name=FONT_NAME, size=9)
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = border
    cor_cell = ws.cell(row=r, column=5)
    cor_cell.alignment = Alignment(horizontal="center", vertical="top")
    fill = color_fill.get(row["Cor"])
    if fill:
        cor_cell.fill = fill
    r += 1

ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:G{r-1}"

# ---- Aba de resumo por eixo x candidato x cor ----
ws2 = wb.create_sheet("Resumo por Eixo")
from collections import defaultdict
summary = defaultdict(lambda: defaultdict(int))
cand_set = set()
eixo_set = set()
for row in ROWS:
    summary[(row["Eixo"], row["Candidato"])][row["Cor"]] += 1
    cand_set.add(row["Candidato"])
    eixo_set.add(row["Eixo"])

cores = ["🟢", "🟡", "🔴", "🟣"]
ws2.cell(row=1, column=1, value="Eixo/Tema").font = header_font
ws2.cell(row=1, column=1).fill = header_fill
ws2.cell(row=1, column=2, value="Candidato").font = header_font
ws2.cell(row=1, column=2).fill = header_fill
for i, c in enumerate(cores):
    cell = ws2.cell(row=1, column=3+i, value=c)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")
cell = ws2.cell(row=1, column=7, value="Total")
cell.font = header_font
cell.fill = header_fill

rr = 2
for eixo in sorted(eixo_set):
    for cand in sorted(cand_set):
        counts = summary.get((eixo, cand))
        if not counts:
            continue
        ws2.cell(row=rr, column=1, value=eixo).font = Font(name=FONT_NAME, size=9)
        ws2.cell(row=rr, column=2, value=cand).font = Font(name=FONT_NAME, size=9)
        total = 0
        for i, c in enumerate(cores):
            v = counts.get(c, 0)
            total += v
            cc = ws2.cell(row=rr, column=3+i, value=v if v else None)
            cc.alignment = Alignment(horizontal="center")
            cc.font = Font(name=FONT_NAME, size=9)
        tc = ws2.cell(row=rr, column=7, value=total)
        tc.font = Font(name=FONT_NAME, size=9, bold=True)
        tc.alignment = Alignment(horizontal="center")
        rr += 1

for i, w in enumerate([24, 30, 6, 6, 6, 6, 8]):
    ws2.column_dimensions[get_column_letter(i+1)].width = w
ws2.freeze_panes = "A2"

wb.save("/mnt/user-data/outputs/analise_planos_governo.xlsx")
print("Salvo. Linhas dados:", r-2)
