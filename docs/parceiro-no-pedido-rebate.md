# Parceiro errado no pedido, rebate certo no cliente errado

Conteúdo original e seguro do SAP CodeCrew, com cenário fictício. Sem dado de cliente, sem material de curso, sem código real. Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos.

## O cenário

Quem compra, quem recebe e quem paga nem sempre são o mesmo parceiro. Quando o pedido troca esses papéis — recebedor no lugar do comprador, por exemplo — o faturamento pode sair, a entrega acontecer, e mesmo assim a base do rebate no Vistex creditar o acordo errado, ou nenhum acordo.

## Checklist SD + Vistex + reforma

1. **Papéis explícitos no pedido**: comprador, recebedor e pagador conferidos contra o cadastro, não copiados do último pedido.
2. **Acordo amarrado ao parceiro certo**: a regra do rebate aponta para o papel que o contrato comercial definiu — escrito, não presumido.
3. **Devolução volta pelo mesmo parceiro** em que a venda entrou, para o estorno não criar saldo órfão no fechamento.
4. **Reforma tributária sem dupla leitura**: documento no novo regime mantém o parceiro e a classificação de base; trocar regime não pode trocar o dono do rebate.
5. **Evidência antes do ajuste**: documento de exemplo, parceiros envolvidos e impacto no accrual registrados no chamado antes de qualquer correção.

## Como o SAP CodeCrew trata

Chamado estruturado, diagnóstico somente leitura, causa raiz com evidência e plano executável com testes e rollback. Humano decide o crítico: https://sap.codecrew.com.br

— Fernando Olm de Lima, consultor SAP SD/Vistex e fundador da CodeCrew
