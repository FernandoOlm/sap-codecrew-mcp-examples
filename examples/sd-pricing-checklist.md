# Checklist original — chamado de pricing em SD (exemplo fictício)

Cenário fictício: "pedido da Empresa Exemplo saiu com preço 10% menor".

1. **Reproduza sem alterar nada**: mesmo cliente, material, quantidade,
   data de precificação. Anote o esquema de cálculo item a item.
2. **Condição por condição**: tipo de condição, registro encontrado,
   escala, validade, moeda e origem (manual x automática).
3. **Determinação**: área de vendas, grupo de clientes/material, hierarquia
   — o registro "errado" costuma ser o registro certo de outra chave.
4. **Datas**: validade do registro vs. data de precificação do pedido vs.
   data da fatura; reprecificação em massa pode ter reaberto o item.
5. **Descontos em cascata**: condição estatística, desconto de cabeçalho e
   rebate (Vistex) são coisas diferentes — não some duas vezes.
6. **Impostos**: confira a determinação fiscal do item antes de culpar o
   preço líquido (ver Reforma Tributária).
7. **Proposta**: causa raiz + correção mínima + impacto em pedidos abertos,
   para aprovação humana. Nada de "ajustar direto em produção".
