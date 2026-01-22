def avaliar_eor(r):
    resultados = []

    # Waterflooding
    if r["permeabilidade"] > 50 and r["viscosidade"] < 150 and r["so"] > 30:
        resultados.append({
            "metodo": "Waterflooding",
            "justificacao": (
                "Permeabilidade elevada (>50 mD), viscosidade do óleo moderada "
                "e saturação de óleo favorável indicam boa eficiência de deslocamento."
            ),
            "score": 3
        })

    # Injeção de Gás (CO₂)
    if r["profundidade"] > 800 and r["api"] > 22:
        resultados.append({
            "metodo": "Injeção de Gás (CO₂)",
            "justificacao": (
                "Profundidade adequada e óleo leve a médio (API > 22) "
                "favorecem condições de miscibilidade."
            ),
            "score": 3
        })

    # Injeção de Polímeros
    if (
        r["permeabilidade"] > 100 and
        10 <= r["viscosidade"] <= 150 and
        r["temperatura"] < 90
    ):
        resultados.append({
            "metodo": "Injeção de Polímeros",
            "justificacao": (
                "Alta permeabilidade e viscosidade moderada do óleo "
                "indicam melhoria da razão de mobilidade."
            ),
            "score": 4
        })

    # Injeção de Surfactantes
    if r["permeabilidade"] > 50 and r["so"] > 40 and r["temperatura"] < 100:
        resultados.append({
            "metodo": "Injeção de Surfactantes",
            "justificacao": (
                "Elevada saturação de óleo residual e condições térmicas "
                "adequadas favorecem redução da tensão interfacial."
            ),
            "score": 4
        })

    # Métodos Térmicos
    if (
        r["api"] < 20 and
        r["viscosidade"] > 200 and
        r["profundidade"] < 1500
    ):
        resultados.append({
            "metodo": "Métodos Térmicos",
            "justificacao": (
                "Óleo pesado e alta viscosidade justificam aplicação "
                "de métodos térmicos para redução da viscosidade."
            ),
            "score": 5
        })

    return resultados
