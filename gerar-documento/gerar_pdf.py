
import random
import uuid
import string

from datetime import datetime, timedelta
from xml.sax.saxutils import escape

from faker import Faker

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.units import cm


# ==========================================
# CONFIGURAÇÕES
# ==========================================

ARQUIVO_PDF = "documento_dados_fakes.pdf"

fake = Faker("pt_BR")
Faker.seed()
random.seed()


# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================

def gerar_numeros(tamanho):
    return "".join(
        random.choices(string.digits, k=tamanho)
    )


def gerar_placa():
    letras = "".join(
        random.choices(string.ascii_uppercase, k=3)
    )

    numeros = gerar_numeros(1)

    letra = random.choice(string.ascii_uppercase)

    final = gerar_numeros(2)

    return f"{letras}{numeros}{letra}{final}"


def gerar_chassi():
    caracteres = string.ascii_uppercase + string.digits

    # Evita I, O e Q
    caracteres = caracteres.replace("I", "")
    caracteres = caracteres.replace("O", "")
    caracteres = caracteres.replace("Q", "")

    return "".join(
        random.choices(caracteres, k=17)
    )


def gerar_data():
    inicio = datetime(2020, 1, 1)
    fim = datetime.now()

    dias = (fim - inicio).days

    return (
        inicio + timedelta(days=random.randint(0, dias))
    ).strftime("%d/%m/%Y")


# ==========================================
# GERAÇÃO DOS DADOS FICTÍCIOS
# ==========================================

nome = fake.name()

cidade = fake.city()

uf = random.choice([
    "SP", "RJ", "MG", "ES", "PR",
    "SC", "RS", "BA", "PE", "GO"
])

bairros = [
    "Centro",
    "Jardim das Flores",
    "Vila Nova",
    "Boa Vista",
    "Jardim América",
    "Santa Maria",
    "São José"
]

bancos = [
    "Banco do Brasil",
    "Caixa Econômica Federal",
    "Banco Bradesco",
    "Itaú Unibanco",
    "Banco Santander",
    "Banco Inter",
    "Nubank",
    "Banco C6"
]

estados_civis = [
    "Solteiro(a)",
    "Casado(a)",
    "Divorciado(a)",
    "Viúvo(a)",
    "União estável"
]

nacionalidades = [
    "Brasileira",
    "Brasileira nata",
    "Brasileira naturalizada"
]


endereco = fake.street_address()

email = fake.user_name().lower() + "@exemplo.com.br"

telefone = fake.phone_number()

celular = fake.cellphone_number()

banco = random.choice(bancos)

# Dados exclusivamente fictícios
cpf = fake.cpf()
cnpj = fake.cnpj()

data_nascimento = fake.date_of_birth(
    minimum_age=18,
    maximum_age=75
).strftime("%d/%m/%Y")


# ==========================================
# DICIONÁRIO DE INFORMAÇÕES
# ==========================================

dados = {
    "CPF": cpf,

    "E-mail": email,

    "Telefone Fixo": telefone,

    "Telefone Celular": celular,

    "RG": gerar_numeros(9),

    "Nascimento": data_nascimento,

    "Nome": nome,

    "Endereço": endereco,

    "Nome em narrativa": (
        f"{nome} é uma pessoa fictícia, "
        f"residente na cidade de {cidade}, "
        f"estado de {uf}, Brasil. "
        "Os dados apresentados foram gerados "
        "automaticamente para fins de teste."
    ),

    "CEP": fake.postcode(),

    "CNPJ": cnpj,

    "Chave PIX aleatória": str(uuid.uuid4()),

    "Agência bancária": gerar_numeros(4),

    "Conta bancária": (
        gerar_numeros(6) + "-" +
        gerar_numeros(1)
    ),

    "CNH": gerar_numeros(11),

    "Placa": gerar_placa(),

    "Chassi": gerar_chassi(),

    "Registro profissional": (
        random.choice(["CRM", "CREA", "OAB", "CRC"])
        + " "
        + gerar_numeros(6)
    ),

    "Matrícula": gerar_numeros(8),

    "Identificador de registro": str(uuid.uuid4()),

    "Código de registro/documento": (
        "DOC-" + gerar_numeros(10)
    ),

    "Estado civil": random.choice(estados_civis),

    "Nacionalidade / naturalidade": (
        random.choice(nacionalidades)
        + " / "
        + cidade
        + " - "
        + uf
    ),

    "Bairro / cidade / UF": (
        random.choice(bairros)
        + " / "
        + cidade
        + " / "
        + uf
    ),

    "Município / Cidade": cidade,

    "Instituição financeira": banco,

    "Outras datas": (
        "Emissão: " + gerar_data()
        + " | Atualização: " + gerar_data()
    ),

    "Valor financeiro": (
        "R$ "
        + f"{random.uniform(100, 100000):,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )
}


# ==========================================
# CONFIGURAÇÃO DO PDF
# ==========================================

documento = SimpleDocTemplate(
    ARQUIVO_PDF,
    pagesize=A4,
    rightMargin=2 * cm,
    leftMargin=2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm
)


# ==========================================
# ESTILOS
# ==========================================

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
    leading=12,
    textColor=colors.HexColor("#17231F")
)

estilo_valor = ParagraphStyle(
    "Valor",
    parent=estilo_campo,
    fontSize=8,
    leading=11,
    wordWrap="CJK"
)

estilo_cabecalho = ParagraphStyle(
    "Cabecalho",
    parent=estilo_campo,
    textColor=colors.white,
    fontName="Helvetica-Bold"
)


# ==========================================
# CONTEÚDO DO DOCUMENTO
# ==========================================

conteudo = []

conteudo.append(
    Paragraph("DOCUMENTO DE DADOS FICTÍCIOS", titulo)
)

conteudo.append(
    Paragraph(
        "Identificação e registro de informações "
        "para testes e desenvolvimento",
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


# ==========================================
# MONTAGEM DA TABELA
# ==========================================

tabela_dados = [
    [
        Paragraph("CAMPO", estilo_cabecalho),
        Paragraph("INFORMAÇÃO", estilo_cabecalho)
    ]
]

for campo, valor in dados.items():

    tabela_dados.append([
        Paragraph(escape(campo), estilo_campo),
        Paragraph(escape(str(valor)), estilo_valor)
    ])


tabela = Table(
    tabela_dados,
    colWidths=[6 * cm, 11 * cm],
    repeatRows=1,
    hAlign="LEFT"
)


# ==========================================
# FORMATAÇÃO DA TABELA
# ==========================================

tabela.setStyle(TableStyle([

    ("BACKGROUND", (0, 0), (-1, 0),
     colors.HexColor("#16865B")),

    ("GRID", (0, 0), (-1, -1),
     0.5, colors.HexColor("#DCE5E0")),

    ("BACKGROUND", (0, 1), (-1, -1),
     colors.white),

    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

    ("LEFTPADDING", (0, 0), (-1, -1), 8),

    ("RIGHTPADDING", (0, 0), (-1, -1), 8),

    ("TOPPADDING", (0, 0), (-1, -1), 7),

    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),

]))


conteudo.append(tabela)


# ==========================================
# RODAPÉ
# ==========================================

def adicionar_rodape(canvas, doc):

    canvas.saveState()

    canvas.setFont("Helvetica", 8)

    canvas.setFillColor(
        colors.HexColor("#687770")
    )

    canvas.drawString(
        2 * cm,
        1 * cm,
        "DADOS FICTÍCIOS - USO EXCLUSIVO EM TESTES"
    )

    canvas.drawRightString(
        A4[0] - 2 * cm,
        1 * cm,
        f"Página {doc.page}"
    )

    canvas.restoreState()


# ==========================================
# GERAÇÃO DO PDF
# ==========================================

documento.build(
    conteudo,
    onFirstPage=adicionar_rodape,
    onLaterPages=adicionar_rodape
)


print("\nPDF gerado com sucesso!")
print(f"Arquivo: {ARQUIVO_PDF}")
print(f"Total de campos preenchidos: {len(dados)}")
print("\nDados gerados:")

for campo, valor in dados.items():
    print(f"{campo}: {valor}")
