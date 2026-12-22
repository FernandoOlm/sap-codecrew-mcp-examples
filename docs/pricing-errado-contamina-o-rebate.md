# Pricing errado contamina o rebate: SD, Vistex e reforma tributária como um sistema só

Chamado clássico de AMS: "o IDoc rejeitou a fatura" ou "o rebate fechou diferente do esperado". Quase nunca o defeito está onde o sintoma aparece. Ele nasceu antes, no pricing — e com a reforma tributária mexendo nas condições do SD, nasceu em três lugares ao mesmo tempo.

## A cadeia do erro

1. **Condição tributária fora de ordem** no esquema de cálculo: a base de uma condição lê o valor antes/depois do tributo errado, e o líquido do documento já nasce torto.
2. **Documento não recalculado** depois da mudança de regra: ordem antiga, regra nova, fatura emitida com valor velho — e a NF-e/eDocs lê outro número.
3. **Base do rebate desatualizada:** o acordo Vistex calcula sobre um líquido que o pricing não gera mais. Provisão e liquidação divergem, e o fechamento vira discussão em vez de conferência.

## Método de investigação

- [ ] Um documento de exemplo completo: ordem, remessa, fatura, pricing condição a condição.
- [ ] Fatura, NF-e/eDocs e integração lendo o mesmo valor final — divergência é sintoma único, não três bugs.
- [ ] Premissa do acordo Vistex relida contra o pricing atual, incluindo o efeito da reforma na base.
- [ ] Causa raiz com evidência (documento, condição, campo), correção passo a passo, impacto em documentos abertos, testes e rollback.
- [ ] Humano responsável aprova o crítico; agente não altera produção sozinho.

É esse método que o SAP CodeCrew aplica: chamado estruturado com validação de completude, diagnóstico somente leitura, especialistas por módulo — SD e Vistex incluídos —, gestão e orquestração na CodeCrew e conector MCP no ambiente do cliente.

https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos. Conteúdo original de método, sem cliente, endpoint ou código real.

— Fernando Olm de Lima, consultor SAP SD/Vistex e fundador da CodeCrew
