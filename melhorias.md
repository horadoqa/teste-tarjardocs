# Sugestões de implementação

- Ao clicar em Exportar PDF, abrir uma opção para salvar o nome.



## **Melhorias nos testes**

Existe um ponto especialmente importante nesse teste: **aplicar uma tarja visual não significa necessariamente anonimizar um documento.**

Por exemplo, um PDF pode apresentar um retângulo preto sobre um CPF, mas manter o número original no conteúdo interno do arquivo. Nesse caso, alguém poderia copiar o texto, pesquisar ou extrair o conteúdo e recuperar a informação.

Por isso, eu acrescentaria três cenários específicos:

| Cenário | Teste                                      | O que verificar                                                                                     |
| ------- | ------------------------------------------ | --------------------------------------------------------------------------------------------------- |
| CT-002  | Tentativa de recuperação de dados tarjados | Se é possível copiar ou extrair o texto original do PDF exportado.                                  |
| CT-003  | Preservação do documento original          | Se o arquivo original continua íntegro e sem alterações.                                            |
| CT-004  | Análise de múltiplos PDFs                  | Se a extensão processa vários documentos sem misturar informações ou aplicar tarjas incorretamente. |

**Minha recomendação como estratégia de QA:** não limitar esse relatório a testes funcionais. Como estamos avaliando uma ferramenta de anonimização LGPD, vale incluir testes de segurança, integridade documental e consistência dos dados exportados.


