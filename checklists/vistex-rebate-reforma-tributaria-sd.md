# Checklist original: Vistex (rebates), reforma tributária e SD

Conteúdo original da CodeCrew, com exemplos fictícios. Não contém material de
curso, dado de cliente, endpoint, credencial nem código de produto. Projeto
independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos
donos. Valide sempre a legislação vigente e as notas oficiais aplicáveis ao seu
cenário antes de configurar.

## 1. Antes de mexer: o chamado bem aberto

- [ ] Processo afetado (ordem, faturamento, rebate, NF-e/eDocs) e impacto no negócio.
- [ ] Documento de exemplo fictício ou anonimizado e mensagem de erro completa.
- [ ] O que mudou por último: acordo comercial, tabela de preço, regra fiscal, cadastro.
- [ ] Critério de aceite e plano de rollback definidos antes da alteração.

## 2. Rebates no Vistex: onde o erro costuma nascer

- [ ] Acordo vigente no período da fatura (validade, status, parceiros elegíveis).
- [ ] Base de cálculo conferida: quais itens, impostos e descontos entram ou saem.
- [ ] Escala/faixa do acordo compatível com o volume real do período.
- [ ] Liquidação e contabilização testadas com documento fictício antes do fechamento.
- [ ] Divergência entre comercial e financeiro registrada com evidência, não com opinião.

## 3. Reforma tributária: SD e pricing sob transição

- [ ] Mapear onde cada tributo nasce no pricing: condição, fórmula, conta contábil.
- [ ] Separar o que é regra atual do que é regra de transição; não misturar os dois no mesmo teste.
- [ ] Revisar cadastros que alimentam a determinação fiscal (material, cliente, operação).
- [ ] Testar ordem → faturamento → NF-e/eDocs de ponta a ponta com cenário fictício.
- [ ] Registrar premissas fiscais adotadas e quem as validou (humano responsável).

## 4. Entrega com método

Diagnóstico somente leitura, causa raiz com evidência e plano executável:
configuração passo a passo ou especificação de desenvolvimento, com impactos,
testes e rollback. Agente não altera produção sozinho; o crítico é decisão humana.

É assim que o [SAP CodeCrew](https://sap.codecrew.com.br) opera chamados:
gestão e orquestração na CodeCrew, conector MCP no ambiente do cliente,
especialista por módulo (SD, Vistex e os demais) e humano decidindo o crítico.

— Fernando Olm de Lima, consultor SAP SD/Vistex, fundador da CodeCrew
