# Relatório de Teste – TarjaDoc | Anonimizador LGPD

## 1. Identificação

| Campo               | Descrição                                                                                                                   |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Sistema             | TarjaDoc – Anonimizador LGPD                                                                                                |
| Tipo de aplicação   | Extensão para navegador                                                                                                     |
| Navegador           | Google Chrome                                                                                                               |
| Plataforma          | Chrome Web Store                                                                                                            |
| Documento utilizado | `documento_dados_fakes.pdf`                                                                                                 |
| Tipo de teste       | Teste funcional – Fluxo de anonimização de PDF                                                                              |
| Objetivo            | Validar o processo de importação, análise, identificação de dados pessoais, aplicação de tarjas e exportação de documentos. |

**Link da extensão:**\
[https://chromewebstore.google.com/detail/tarjadoc-anonimizador-lgp/kfeefkhfccmjackcfmakpjpjdhcenkcl?hl=pt-br](https://chromewebstore.google.com/detail/tarjadoc-anonimizador-lgp/kfeefkhfccmjackcfmakpjpjdhcenkcl?hl=pt-br)

## 2. Descrição da aplicação

O TarjaDoc é uma ferramenta destinada à proteção de dados pessoais em documentos PDF, permitindo identificar possíveis informações sensíveis antes do compartilhamento ou da disponibilização pública dos arquivos.

A extensão realiza a análise do documento, identifica possíveis dados pessoais e apresenta sugestões de anonimização para que o usuário possa revisar e selecionar quais informações deverão receber tarjas.

Após a revisão, o usuário pode exportar uma nova versão do documento com as informações selecionadas anonimizadas, preservando o arquivo original.

## 3. Objetivo do teste

Validar o fluxo funcional da extensão TarjaDoc, verificando se todas as etapas do processo de anonimização são executadas corretamente.

O teste contempla:

- Instalação e abertura da extensão.
- Importação de documentos PDF.
- Habilitação dos controles de análise.
- Organização dos documentos para processamento.
- Identificação e apresentação dos possíveis dados pessoais.
- Visualização dos textos identificados.
- Aplicação das tarjas nos campos selecionados.
- Exportação do documento anonimizado em PDF.
- Exportação dos dados em formato JSON.

## 4. Pré-condições

- Google Chrome instalado e disponível para utilização.
- Extensão TarjaDoc instalada e habilitada.
- Documento `documento_dados_fakes.pdf` disponível para upload.
- Permissão para realizar downloads no navegador.
- Ambiente com acesso à extensão.

## 5. Cenário de teste

**CT-001 – Importação, análise, anonimização e exportação de documento PDF.**

**Objetivo:** Verificar se o usuário consegue importar um documento PDF, executar sua análise, visualizar os dados pessoais identificados e exportar os arquivos resultantes do processamento.

### 5.1. Procedimento de execução

| Nº | Passo executado                                                  | Resultado esperado                                                                                        |
| -- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| 01 | Instalar a extensão TarjaDoc no Google Chrome.                   | Extensão instalada e disponível no navegador.                                                             |
| 02 | Abrir a extensão TarjaDoc – Anonimizador LGPD.                   | Tela inicial da aplicação apresentada corretamente.                                                       |
| 03 | Clicar em "Arraste ou selecione seus PDFs aqui".                 | Seletor de arquivos disponibilizado para escolha do documento.                                            |
| 04 | Selecionar o arquivo `documento_dados_fakes.pdf`.                | Documento carregado corretamente na aplicação.                                                            |
| 05 | Verificar a habilitação do botão "Analisar documento".           | Botão habilitado após a importação do PDF.                                                                |
| 06 | Clicar em "Analisar documento".                                  | Aplicação inicia o fluxo de processamento do arquivo.                                                     |
| 07 | Acessar a tela "Organizar PDFs".                                 | Documentos importados apresentados para organização da ordem de análise.                                  |
| 08 | Clicar em "Analisar Documento".                                  | Aplicação inicia a análise do documento conforme a ordem definida.                                        |
| 09 | Verificar a apresentação do documento analisado.                 | Documento exibido com as tarjas aplicadas aos campos identificados e selecionados.                        |
| 10 | Clicar em "Ver texto analisado da página", localizado no rodapé. | Sistema apresenta os textos identificados na página, permitindo conferir os valores associados às tarjas. |
| 11 | Acessar a opção "Exportar arquivos".                             | Aplicação apresenta a quantidade de páginas analisadas e as respectivas informações de anonimização.      |
| 12 | Clicar em "Exportar PDF".                                        | Download do arquivo `documento_ocr_revisado.pdf` realizado com sucesso.                                   |
| 13 | Selecionar a opção de exportação em formato JSON.                | Download do arquivo JSON realizado com sucesso.                                                           |

## 6. Validações complementares

Além da execução do fluxo principal, recomenda-se realizar as seguintes verificações:

| ID      | Validação                              | Critério de aceite                                                                                       |
| ------- | -------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| VAL-001 | Integridade do PDF exportado.          | Arquivo PDF abre corretamente e mantém a estrutura esperada do documento.                                |
| VAL-002 | Efetividade das tarjas.                | Informações anonimizadas não podem ser recuperadas por seleção, cópia, pesquisa ou extração de texto.    |
| VAL-003 | Preservação do original.               | Documento original permanece inalterado após o processamento.                                            |
| VAL-004 | Consistência da quantidade de páginas. | Quantidade de páginas exportadas corresponde ao documento processado, conforme o comportamento esperado. |
| VAL-005 | Conteúdo do JSON.                      | Arquivo JSON é válido, possui estrutura consistente e contém os dados esperados da análise.              |
| VAL-006 | Correspondência entre PDF e JSON.      | Informações registradas no JSON correspondem ao processamento realizado.                                 |
| VAL-007 | Download dos arquivos.                 | Arquivos exportados estão disponíveis no diretório de downloads e podem ser abertos.                     |

## 7. Evidências de teste

Registrar evidências das seguintes etapas:

1. Extensão instalada no Google Chrome.
2. Documento PDF importado.
3. Tela de organização dos documentos.
4. Documento após a análise.
5. Identificação dos dados pessoais e aplicação das tarjas.
6. Visualização dos textos analisados.
7. Tela de exportação dos arquivos.
8. PDF anonimizado exportado.
9. JSON exportado.

## 8. Resultado da execução

**Status do cenário:** Pendente de validação.

| Indicador              | Resultado   |
| ---------------------- | ----------- |
| Cenário executado      | 01 |
| Passos aprovados       | 13 |
| Passos reprovados      | 0 |
| Defeitos identificados | 0 |
| Evidências coletadas   | 12 |

## 9. Conclusão

O cenário tem como finalidade avaliar o fluxo funcional da extensão TarjaDoc, desde a importação do documento PDF até a geração dos arquivos resultantes da anonimização.

A validação deverá confirmar não apenas a execução das funcionalidades e a disponibilidade dos downloads, mas principalmente a efetividade da remoção ou ocultação dos dados pessoais no documento exportado.

A aprovação do cenário dependerá do atendimento aos resultados esperados e das validações complementares, especialmente aquelas relacionadas à segurança das informações e à impossibilidade de recuperação dos dados que receberam tarjas.

Verificado a proteção de segurança da extensão do TarjaDoc na utilização de outras extensões, ao tentar usar o GoFullPage.

