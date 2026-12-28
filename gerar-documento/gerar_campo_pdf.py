from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)
from reportlab.lib.units import cm
from datetime import datetime


# Nome do arquivo PDF
ARQUIVO_PDF = "documento_dados.pdf"


# Lista de informações que serão incluídas no documento
campos = [
    "CPF",
    "E-mail",
    "Telefone",
    "RG",
    "Nascimento",
    "Nome",
    "Endereço",
    "Nome em narrativa",
    "CEP",
    "CNPJ",
    "Chave PIX aleatória",
    "Agência bancária",
    "Conta bancária",
    "CNH",
    "Placa",
    "Chassi",
    "Registro profissional",
    "Matrícula",
    "Identificador de registro",
    "Código de registro/documento",
    "Estado civil",
    "Nacionalidade / naturalidade",
    "Bairro / cidade / UF",
    "Município / Cidade",
    "Instituição financeira",
    "Outras datas",
    "Valor financeiro"
]


# Configuração do documento
documento = SimpleDocTemplate(
    ARQUIVO_PDF,
    pagesize=A4,
    rightMargin=2 * cm,
    leftMargin=2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm
)


# Estilos
styles = getSampleStyleSheet()

titulo = ParagraphStyle(
    "Titulo",
    parent=styles["Title"],
    fontSize=18,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#16865B"),
    spaceAfter=10
)

subtitulo = ParagraphStyle(
    "Subtitulo",
    parent=styles["Normal"],
    fontSize=9,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#687770"),
    spaceAfter=20
)

estilo_campo = ParagraphStyle(
    "Campo",
    parent=styles["Normal"],
    fontSize=9,
    textColor=colors.HexColor("#17231F")
)


# Conteúdo do PDF
conteudo = []

conteudo.append(
    Paragraph("DOCUMENTO DE DADOS", titulo)
)

conteudo.append(
    Paragraph(
        "Modelo de identificação e registro de informações",
        subtitulo
    )
)

conteudo.append(
    Paragraph(
        f"Data de geração: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        estilo_campo
    )
)

conteudo.append(Spacer(1, 15))


# Montagem da tabela
dados = [
    [
        Paragraph("<b>CAMPO</b>", estilo_campo),
        Paragraph("<b>INFORMAÇÃO</b>", estilo_campo)
    ]
]

for campo in campos:
    dados.append([
        Paragraph(campo, estilo_campo),
        ""
    ])


# Criação da tabela
tabela = Table(
    dados,
    colWidths=[7 * cm, 9.5 * cm],
    rowHeights=[0.8 * cm] + [1.05 * cm] * len(campos)
)

# Formatação visual
tabela.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#16865B")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#DCE5E0")),

    ("BACKGROUND", (0, 1), (-1, -1), colors.white),

    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

    ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ("RIGHTPADDING", (0, 0), (-1, -1), 8),

    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))


conteudo.append(tabela)


# Rodapé
def adicionar_rodape(canvas, doc):
    canvas.saveState()

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#687770"))

    canvas.drawString(
        2 * cm,
        1 * cm,
        "Documento de dados - Uso interno"
    )

    canvas.drawRightString(
        A4[0] - 2 * cm,
        1 * cm,
        f"Página {doc.page}"
    )

    canvas.restoreState()


# Gerar PDF
documento.build(
    conteudo,
    onFirstPage=adicionar_rodape,
    onLaterPages=adicionar_rodape
)

print(f"PDF gerado com sucesso: {ARQUIVO_PDF}")
