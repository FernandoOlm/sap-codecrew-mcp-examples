# Acordo por volume: a faixa que ninguém testou é a que o cliente atinge

Texto original do SAP CodeCrew. Exemplo fictício, sem dado de cliente, sem código real.

## O problema

Acordo de rebate por faixas de volume costuma ser testado na faixa do meio — a esperada. Aí o cliente vende acima do teto, ou fica a um pedido da faixa seguinte, e o fechamento vira discussão: a última faixa é aberta ou tem teto? O retroativo recalcula desde o primeiro pedido ou só o excedente? A devolução derruba a faixa já atingida?

## O que definir antes de configurar

1. **Base da faixa**: valor, quantidade ou margem — e se tributos entram ou saem da base, premissa ainda mais sensível com a reforma tributária na transição.
2. **Retroatividade**: atingiu a faixa, o percentual novo vale para tudo ou só para o que passar do limite?
3. **Teto e última faixa**: acima do maior limite, mantém o percentual, zera ou exige aditivo?
4. **Devolução e nota de crédito**: reduzem a base do período e podem rebaixar a faixa — regra escrita antes do primeiro fechamento.
5. **Vigência e hierarquia**: período do acordo e nível do cliente (rede/loja) que acumula o volume.
6. **Teste nas bordas**: um pedido fictício em cada fronteira de faixa, incluindo o que cruza a faixa e o que volta por devolução.

## Como o SAP CodeCrew trabalha

Especialista SD/Vistex com diagnóstico somente leitura, evidência e plano executável; humano decide o crítico: https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP.

— Fernando Olm de Lima, fundador da CodeCrew
