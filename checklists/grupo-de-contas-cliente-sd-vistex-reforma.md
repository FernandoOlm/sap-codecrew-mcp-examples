# Checklist: grupo de contas do cliente, SD + Vistex + reforma tributária

Conteúdo original e seguro do SAP CodeCrew, com cenário fictício. Sem dado de cliente, sem material de curso, sem código real. Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos.

## Por que o grupo de contas importa

O grupo de contas define campos obrigatórios, numeração e comportamento do cadastro do cliente. Grupo errado na criação vira campo faltando no pedido, parceiro que não entra, e venda que não cai na base do acordo de rebate — o erro nasce no cadastro e só aparece no fechamento.

## Conferências

1. **Grupo coerente com o papel**: cliente que compra, recebe e paga pode precisar de papéis distintos; um cadastro genérico para tudo esconde essa diferença.
2. **Campos fiscais completos na criação**, não no primeiro faturamento: identificação fiscal, endereço e dados para NF-e/eDocs conferidos antes da primeira ordem.
3. **Área de vendas e canal** compatíveis com o acordo de rebate pretendido — cadastro fora da área do acordo gera venda invisível para o Vistex.
4. **Reforma tributária**: classificação fiscal do cliente revisada para o novo regime, sem manter regra antiga e nova contando a mesma operação.
5. **Mudança de grupo não é edição comum**: se o cadastro nasceu errado, avalie impacto em documentos já emitidos e na base histórica do rebate antes de corrigir.

## Como o SAP CodeCrew trata

Agente especialista de SD/Vistex prepara evidência e plano executável a partir do chamado estruturado; diagnóstico somente leitura e humano responsável pela decisão crítica: https://sap.codecrew.com.br

— Fernando Olm de Lima, consultor SAP SD/Vistex e fundador da CodeCrew
