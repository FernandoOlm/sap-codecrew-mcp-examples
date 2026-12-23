# Checklist original — da ordem ao faturamento em SD (com Vistex e reforma tributária no radar)

"Não faturou" é sintoma, não diagnóstico. Antes de mexer em configuração, percorra a cadeia ordem → remessa → faturamento com evidência em cada elo. Exemplo 100% fictício, sem dado de cliente.

## A cadeia, elo por elo

1. **Ordem de venda**: tipo de ordem, área de vendas, parceiros, material e quantidade conferem com o processo desenhado? Bloqueio de crédito ou de faturamento ativo?
2. **Pricing**: esquema de cálculo determinou preço, impostos e condições sem erro? Condição manual escondendo erro de determinação vira problema no rebate depois.
3. **Remessa**: estoque, local de expedição e registro de saída de mercadoria concluídos? Remessa sem saída não fatura — e não deveria.
4. **Faturamento**: documento gerado, tipo de faturamento correto, interface contábil liberada? Erro de conta ou de imposto aparece aqui, mas nasce antes.
5. **NF-e/eDocs**: nota autorizada, rejeição tratada na origem (cadastro, NCM, CFOP), nunca "reenviar até passar".
6. **Vistex**: o faturamento alimenta o acordo de rebate com a base certa? Documento cancelado ou estornado precisa refletir no acúmulo — senão o rebate paga sobre venda que não existiu.
7. **Reforma tributária**: com a transição para IBS/CBS, pricing, determinação de imposto e documento fiscal precisam ser revistos juntos; ajustar só a alíquota quebra o elo seguinte.

## Regra de trabalho

Diagnóstico somente leitura primeiro, causa raiz com evidência, plano executável com testes e rollback — e humano responsável pela decisão crítica. É assim que o SAP CodeCrew estrutura o chamado: https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos. Conteúdo original, com exemplo fictício.

— Fernando Olm de Lima, consultor SAP SD/Vistex, fundador da CodeCrew
