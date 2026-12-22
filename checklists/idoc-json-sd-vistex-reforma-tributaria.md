# Checklist original: IDoc/JSON entre SD, Vistex e reforma tributária

Integração que "parou de faturar" raramente é problema do IDoc. Na maioria das vezes o IDoc só entregou, fielmente, um dado errado que nasceu antes: pricing, cadastro ou regra tributária. Este checklist original (exemplo fictício, sem cliente, endpoint ou código real) organiza a investigação na ordem certa.

## 1. Separe transporte de conteúdo

- [ ] O IDoc/JSON chegou? Status, horário e fila conferem?
- [ ] Chegou e foi rejeitado, ou nem saiu? São chamados diferentes.
- [ ] A mensagem de erro aponta campo, documento e valor — ou é genérica? Erro genérico é o primeiro defeito a corrigir.

## 2. Volte para o documento SD

- [ ] Ordem, remessa e fatura de exemplo anexadas ao chamado (documento fictício em demonstração; real só no ambiente do cliente).
- [ ] Pricing conferido condição a condição: preço, desconto, frete e tributos na sequência do esquema de cálculo.
- [ ] Determinação de impostos coerente com a operação: origem, destino, tipo de operação e regime do cliente/material.

## 3. Reforma tributária entra no pricing, não no fim

- [ ] As condições tributárias novas estão no esquema certo, na ordem certa, sem duplicar a carga antiga?
- [ ] O documento de exemplo foi recalculado depois da mudança de regra — ou o IDoc carrega valor velho com regra nova?
- [ ] Fatura, NF-e/eDocs e integração leem o mesmo valor final? Divergência entre os três é sintoma, não três bugs.

## 4. E o rebate Vistex?

- [ ] A base de cálculo do acordo usa o valor líquido que o pricing realmente gerou?
- [ ] Mudança tributária alterou a base do rebate sem ninguém revisar a premissa do acordo?
- [ ] Provisão e liquidação conferem com o mesmo período e a mesma regra?

## 5. Feche com plano executável

- [ ] Causa raiz com evidência (documento, condição, campo), não palpite.
- [ ] Correção passo a passo, impactos em documentos abertos, testes e rollback.
- [ ] Humano responsável aprova o crítico; agente não altera produção sozinho.

No SAP CodeCrew o chamado nasce estruturado, o diagnóstico é somente leitura e a entrega é esse plano: gestão e orquestração na CodeCrew, conector MCP no ambiente do cliente.

https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos. Conteúdo original de arquitetura e método, com dados fictícios.

— Fernando Olm de Lima, consultor SAP SD/Vistex e fundador da CodeCrew
