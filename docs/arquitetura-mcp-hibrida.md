# Arquitetura MCP híbrida (visão pública)

```
Chamado → Triagem/completude → Agente especialista (SD · Vistex · Reforma)
        → Plano executável → Aprovação humana → Execução assistida → Registro
                              ▲
        Conector no ambiente do cliente (leitura primeiro, saída controlada)
```

- A orquestração fica na CodeCrew; o conector, no ambiente do cliente.
- Cada estágio tem entrada, saída e critério de aceite definidos; chamado
  incompleto volta para coleta em vez de virar chute.
- Escrita em sistema do cliente só com aprovação humana explícita e trilha
  de auditoria.
- Nenhum dado de cliente, credencial ou endpoint aparece neste repositório.
