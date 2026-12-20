"""Simulador de triagem de chamado SAP (mock, dados fictícios).

Demonstra a ideia "completude antes da análise": chamado sem os dados
mínimos não avança para o agente especialista. Não conecta em SAP nenhum.
"""
CAMPOS_MINIMOS = ["modulo", "sintoma", "exemplo_ficticio", "impacto", "urgencia"]
ESPECIALISTA = {"SD": "agente-sd", "VISTEX": "agente-vistex",
                "REFORMA": "agente-reforma-tributaria"}

def triar(chamado: dict) -> dict:
    faltando = [c for c in CAMPOS_MINIMOS if not chamado.get(c)]
    if faltando:
        return {"status": "incompleto", "faltando": faltando}
    return {"status": "pronto_para_analise",
            "especialista": ESPECIALISTA.get(chamado["modulo"].upper(), "triagem-geral"),
            "proximo_passo": "plano executavel para aprovacao humana"}

if __name__ == "__main__":
    print(triar({"modulo": "Vistex", "sintoma": "rebate nao acumulou",
                 "exemplo_ficticio": "acordo EXEMPLO-001", "impacto": "fechamento",
                 "urgencia": "media"}))
    print(triar({"modulo": "SD", "sintoma": "preco errado"}))
