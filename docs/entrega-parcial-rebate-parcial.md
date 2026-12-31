# Entrega parcial, faturamento parcial, rebate parcial: onde a conta se perde

Nota original do SAP CodeCrew, com cenário fictício. Sem cliente, sem dado real, sem material de terceiros. Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos.

## O cenário

Pedido de 100 unidades entra no acordo de rebate. Saem 60 na primeira remessa, 40 ficam pendentes, parte é cancelada depois. Se o accrual nasceu sobre o pedido inteiro, o fechamento discute sobre venda que nunca faturou.

## Onde conferir

1. **Evento que gera rebate:** o acordo precisa dizer se vale pedido, remessa, faturamento ou pagamento — e o sistema tem que seguir o contrato, não o hábito.
2. **Saldo pendente do pedido:** quantidade não entregue não é venda; cancelamento posterior precisa estornar o que foi provisionado.
3. **Devolução parcial** da parte entregue ajusta base e accrual no mesmo período em que acontece.
4. **Reforma tributária na transição:** documento parcial com tratamento fiscal diferente do restante exige premissa registrada, senão a base do rebate mistura regimes.
5. **Fechamento com trilha:** cada parcela do accrual apontando para o documento que a gerou; total sem origem é discussão garantida.

## Como o SAP CodeCrew ajuda

Diagnóstico SD/Vistex somente leitura, causa raiz com evidência e plano executável com testes e rollback. Humano decide o crítico. https://sap.codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
