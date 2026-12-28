# Install

## Criar ambiente virtual
python3 -m venv venv

## Ativar ambiente
source venv/bin/activate

## Instalar ReportLab
python -m pip install reportlab faker openpyxl    

## Verifique a instalação
python -c "import reportlab; print(reportlab.Version)"