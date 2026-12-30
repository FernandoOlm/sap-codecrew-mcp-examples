# Checklist: hierarquia de cliente errada, rebate no nível errado (SD + Vistex + reforma)

Checklist original do SAP CodeCrew. Exemplo fictício, sem dado de cliente, sem código real.

## Por que trava

Em acordos por grupo/rede, o rebate acumula no nó da hierarquia que o acordo aponta. Cliente pendurado no nó errado — ou fora da hierarquia — vende normalmente no SD e some do fechamento no Vistex. A operação parece certa no pedido e errada no accrual.

## Checklist

1. **Nó do acordo**: o contrato de rebate aponta para qual nível da hierarquia (rede, região, loja)?
2. **Cliente no nó certo**: cada estabelecimento está pendurado no nó que o acordo espera, com vigência cobrindo o período da venda?
3. **Parceiro no pedido**: o parceiro que determina o acordo é o mesmo que a hierarquia usa (sold-to, ship-to, payer)?
4. **Área de vendas**: organização/canal/setor da venda dentro do escopo do acordo?
5. **Reforma tributária**: na transição, a base de cálculo do rebate trata tributos antigos e novos sem contar a mesma operação duas vezes — premissa registrada, não assumida.
6. **Evidência**: pedido de exemplo fictício percorrendo SD → determinação do acordo → accrual, com o nível da hierarquia visível em cada passo.

## Como o SAP CodeCrew trabalha

Agente especialista de SD/Vistex prepara diagnóstico somente leitura e plano executável; o consultor humano decide o crítico. Arquitetura MCP híbrida, conector no ambiente do cliente: https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP.

— Fernando Olm de Lima, fundador da CodeCrew
