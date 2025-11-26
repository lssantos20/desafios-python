from datetime import datetime

def calcular_juros(valor, data_vencimento):
    hoje = datetime.now().date()
    venc = datetime.strptime(data_vencimento, "%d/%m/%Y").date()

    if hoje <= venc:
        return {"diasAtraso": 0, "juros": 0, "valorFinal": valor}

    dias = (hoje - venc).days
    juros = valor * 0.025 * dias
    total = valor + juros

    return {
        "diasAtraso": dias,
        "juros": round(juros, 2),
        "valorFinal": round(total, 2)
    }


print(calcular_juros(1000, "10/11/2025"))
