# Faturamento errado hoje, rebate errado no fechamento (SD + Vistex + reforma tributária)

O erro de rebate raramente nasce no Vistex. Ele nasce no documento de faturamento: base errada, condição errada, cancelamento não refletido. Quando o fechamento chega, o acordo só soma o que o SD entregou. Exemplo 100% fictício.

## Onde o erro entra

1. **Base de cálculo**: o acordo acumula sobre valor líquido, bruto ou com imposto? Se a premissa do acordo e a condição do pricing divergem, cada nota desvia um pouco — e o desvio vira discussão no acerto.
2. **Documento cancelado/estornado**: venda que não existiu não pode gerar rebate. Confira se o estorno reverte o acúmulo no mesmo período.
3. **Nota complementar e devolução**: entram na base com o sinal certo? Devolução fora da base infla o rebate; complementar fora reduz.
4. **Cliente/grupo errado**: hierarquia de cliente ou parceiro de rebate mal determinado paga o acordo para o grupo errado — erro silencioso, sem mensagem de erro.
5. **Reforma tributária**: na transição IBS/CBS, a base "com ou sem imposto" muda de significado. Premissa de acordo escrita hoje precisa dizer explicitamente como trata o novo imposto, ou o fechamento vira interpretação.

## Conferência antes do acerto

- Amostra de documentos do período refeita à mão contra a premissa do acordo.
- Cancelamentos e devoluções do período conferidos no acúmulo.
- Divergência explicada por documento, nunca por "ajuste" genérico.

No SAP CodeCrew, esse diagnóstico é estruturado, somente leitura e com evidência antes de qualquer mudança: https://sap.codecrew.com.br

Projeto independente, sem afiliação ou endosso da SAP; marcas pertencem aos respectivos donos. Conteúdo original, com exemplo fictício.

— Fernando Olm de Lima, consultor SAP SD/Vistex, fundador da CodeCrew
