# SAP CodeCrew — exemplos MCP: SD, Vistex e Reforma Tributária

Exemplos públicos, originais e seguros do
[SAP CodeCrew](https://sap.codecrew.com.br/): agentes especialistas para
suporte **SAP/AMS** com foco nos temas onde a experiência do fundador é
mais profunda — **SD (Order-to-Cash), Vistex (rebates e condições
comerciais) e a Reforma Tributária brasileira** — com orquestração via MCP,
conector no ambiente do cliente, leitura primeiro e **humano decidindo** o
que é crítico.

> Documentação e exemplos fictícios (MIT), escritos para este repositório.
> **Não** contém base de conhecimento privada, apostila, material de curso,
> código do conector real, credencial, endpoint ou dado de cliente.
> Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem
> aos respectivos donos. Empresas, materiais, pedidos e chamados dos
> exemplos são fictícios, e qualquer fluxo demonstrado aqui é **simulador**,
> não prova de integração com um SAP real.

## Foco 1 — SD (Order-to-Cash)

Pricing, disponibilidade, remessa, faturamento e NF-e: onde o chamado
"preço errado" quase sempre é condição, escala, data de validade ou
determinação — não "o sistema".
→ [`examples/sd-pricing-checklist.md`](examples/sd-pricing-checklist.md)

## Foco 2 — Vistex (rebates e condições)

Acordos de rebate, acúmulo (accrual), liquidação e a ponte com SD/FI: o
erro clássico é tratar rebate como desconto em fatura.
→ [`examples/vistex-rebate-checklist.md`](examples/vistex-rebate-checklist.md)

## Foco 3 — Reforma Tributária

IBS/CBS e a transição: o que mapear em SD (determinação de impostos,
condições, cenários de faturamento, documentos) antes de qualquer
parametrização, com validação fiscal humana.
→ [`examples/reforma-tributaria-sd.md`](examples/reforma-tributaria-sd.md)

## Arquitetura (visão pública)

- **Orquestração CodeCrew** fora do ambiente do cliente; **conector dentro**
  do ambiente do cliente, com saída controlada.
- Agentes por módulo/tema trabalham o chamado em estágios, com critérios de
  aceite e plano executável passo a passo.
- **Somente leitura primeiro**; escrita só com aprovação humana e registro.
- Completude do chamado validada antes da análise (sem dado, sem chute).

Detalhe: [`docs/arquitetura-mcp-hibrida.md`](docs/arquitetura-mcp-hibrida.md) ·
Simulador de triagem: [`examples/triagem_chamado_mock.py`](examples/triagem_chamado_mock.py) ·
Segurança: [`docs/seguranca-e-limites.md`](docs/seguranca-e-limites.md)

## Começar

https://sap.codecrew.com.br/ · Contato: atendimento@codecrew.com.br ·
Ecossistema: https://github.com/FernandoOlm/codecrew-solucoes-ia-mcp-api
