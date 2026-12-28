from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
from datetime import date

ARQUIVO_SAIDA = "relatorio_bugs.xlsx"
QUANTIDADE_LINHAS = 500

def gerar_relatorio():
    wb = Workbook()
    ws = wb.active
    ws.title = "Bugs"
    resumo = wb.create_sheet("Resumo")
    listas = wb.create_sheet("Listas")

    colunas = [
        "ID", "Data de identificação", "Aplicação/Sistema", "Módulo/Tela",
        "Ambiente", "Título do bug", "Descrição", "Passos para reproduzir",
        "Resultado esperado", "Resultado obtido", "Severidade", "Prioridade",
        "Status", "Responsável", "Versão/Build", "Link da evidência",
        "Data da correção", "Observações"
    ]

    # Aba principal
    ws.append(colunas)
    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = False
    ws.auto_filter.ref = f"A1:{get_column_letter(len(colunas))}{QUANTIDADE_LINHAS + 1}"

    larguras = [12, 18, 22, 20, 16, 34, 42, 42, 35, 35, 16, 15, 18, 22, 16, 35, 18, 35]
    for i, largura in enumerate(larguras, start=1):
        ws.column_dimensions[get_column_letter(i)].width = largura

    header_fill = PatternFill("solid", fgColor="145A42")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 32

    # Estilo e formatos para as linhas de preenchimento
    for row in range(2, QUANTIDADE_LINHAS + 2):
        ws.cell(row, 1, f'=IF(F{row}="","","BUG-"&TEXT(ROW()-1,"0000"))')
        for col in range(1, len(colunas) + 1):
            cell = ws.cell(row, col)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = Border(bottom=Side(style="hair", color="DCE5E0"))
        ws.cell(row, 2).number_format = "dd/mm/yyyy"
        ws.cell(row, 17).number_format = "dd/mm/yyyy"
        ws.row_dimensions[row].height = 34

    # Tabela com filtros e estilo
    tabela = Table(displayName="TabelaBugs", ref=f"A1:R{QUANTIDADE_LINHAS + 1}")
    tabela.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium4", showFirstColumn=False,
        showLastColumn=False, showRowStripes=True, showColumnStripes=False
    )
    ws.add_table(tabela)

    # Listas para os campos de seleção
    opcoes = {
        "A": ("Ambiente", ["Desenvolvimento", "Homologação", "Produção", "QA", "Staging"]),
        "B": ("Severidade", ["Crítica", "Alta", "Média", "Baixa"]),
        "C": ("Prioridade", ["Urgente", "Alta", "Média", "Baixa"]),
        "D": ("Status", ["Aberto", "Em análise", "Em correção", "Aguardando reteste",
                         "Reaberto", "Resolvido", "Fechado", "Não reproduzido"])
    }
    for col, (titulo, valores) in opcoes.items():
        listas[f"{col}1"] = titulo
        for idx, valor in enumerate(valores, start=2):
            listas[f"{col}{idx}"] = valor
    listas.sheet_state = "hidden"

    # Validação dos campos de seleção
    validacoes = [
        ("E", f"'Listas'!$A$2:$A${len(opcoes['A'][1])+1}"),
        ("K", f"'Listas'!$B$2:$B${len(opcoes['B'][1])+1}"),
        ("L", f"'Listas'!$C$2:$C${len(opcoes['C'][1])+1}"),
        ("M", f"'Listas'!$D$2:$D${len(opcoes['D'][1])+1}")
    ]
    for coluna, origem in validacoes:
        dv = DataValidation(type="list", formula1=origem, allow_blank=True)
        dv.error = "Selecione um valor da lista."
        dv.errorTitle = "Valor inválido"
        dv.prompt = "Escolha uma opção da lista."
        dv.promptTitle = "Campo com opções"
        ws.add_data_validation(dv)
        dv.add(f"{coluna}2:{coluna}{QUANTIDADE_LINHAS+1}")

    # Destaque visual conforme severidade e status
    cores_severidade = {
        "Crítica": "F4CCCC", "Alta": "FCE4D6",
        "Média": "FFF2CC", "Baixa": "D9EAD3"
    }
    for valor, cor in cores_severidade.items():
        ws.conditional_formatting.add(
            f"K2:K{QUANTIDADE_LINHAS+1}",
            FormulaRule(formula=[f'$K2="{valor}"'],
                        fill=PatternFill("solid", fgColor=cor))
        )
    ws.conditional_formatting.add(
        f"M2:M{QUANTIDADE_LINHAS+1}",
        FormulaRule(formula=['OR($M2="Resolvido",$M2="Fechado")'],
                    fill=PatternFill("solid", fgColor="D9EAD3"))
    )
    ws.conditional_formatting.add(
        f"M2:M{QUANTIDADE_LINHAS+1}",
        FormulaRule(formula=['OR($M2="Aberto",$M2="Reaberto")'],
                    fill=PatternFill("solid", fgColor="F4CCCC"))
    )

    # Aba de resumo
    resumo.sheet_view.showGridLines = False
    resumo["A1"] = "RELATÓRIO DE BUGS"
    resumo["A1"].font = Font(size=18, bold=True, color="145A42")
    resumo.merge_cells("A1:D1")
    resumo["A3"] = "Indicador"
    resumo["B3"] = "Quantidade"
    for c in resumo[3][:2]:
        c.fill = header_fill
        c.font = Font(color="FFFFFF", bold=True)
    indicadores = [
        ("Total de bugs", '=COUNTIF(Bugs!F2:F501,"<>")'),
        ("Abertos", '=COUNTIF(Bugs!M2:M501,"Aberto")'),
        ("Em análise", '=COUNTIF(Bugs!M2:M501,"Em análise")'),
        ("Em correção", '=COUNTIF(Bugs!M2:M501,"Em correção")'),
        ("Aguardando reteste", '=COUNTIF(Bugs!M2:M501,"Aguardando reteste")'),
        ("Reabertos", '=COUNTIF(Bugs!M2:M501,"Reaberto")'),
        ("Resolvidos", '=COUNTIF(Bugs!M2:M501,"Resolvido")'),
        ("Fechados", '=COUNTIF(Bugs!M2:M501,"Fechado")'),
        ("Não reproduzidos", '=COUNTIF(Bugs!M2:M501,"Não reproduzido")'),
    ]
    for linha, (nome, formula) in enumerate(indicadores, start=4):
        resumo.cell(linha, 1, nome)
        resumo.cell(linha, 2, formula)

    resumo["D3"] = "Severidade"
    resumo["E3"] = "Quantidade"
    for c in (resumo["D3"], resumo["E3"]):
        c.fill = header_fill
        c.font = Font(color="FFFFFF", bold=True)
    for linha, sev in enumerate(["Crítica", "Alta", "Média", "Baixa"], start=4):
        resumo.cell(linha, 4, sev)
        resumo.cell(linha, 5, f'=COUNTIF(Bugs!K2:K501,D{linha})')

    for col, width in {"A": 28, "B": 18, "D": 18, "E": 18}.items():
        resumo.column_dimensions[col].width = width
    for row in resumo.iter_rows(min_row=3, max_row=12, min_col=1, max_col=5):
        for cell in row:
            cell.alignment = Alignment(vertical="center")
            cell.border = Border(bottom=Side(style="thin", color="DCE5E0"))

    grafico = BarChart()
    grafico.type = "bar"
    grafico.style = 10
    grafico.title = "Bugs por status"
    grafico.y_axis.title = "Status"
    grafico.x_axis.title = "Quantidade"
    dados = Reference(resumo, min_col=2, min_row=3, max_row=12)
    categorias = Reference(resumo, min_col=1, min_row=4, max_row=12)
    grafico.add_data(dados, titles_from_data=True)
    grafico.set_categories(categorias)
    grafico.height = 7
    grafico.width = 13
    resumo.add_chart(grafico, "A15")

    resumo["A13"] = "Preencha a aba 'Bugs'. Os indicadores serão atualizados pelo Excel."
    resumo["A13"].font = Font(italic=True, color="687770")
    resumo.merge_cells("A13:E13")

    wb.save(ARQUIVO_SAIDA)
    print(f"Relatório criado: {ARQUIVO_SAIDA}")

if __name__ == "__main__":
    gerar_relatorio()
