def analizar(nombre, datos, historial):

    price = datos["price"]

    # =========================
    # 📊 MOVIMIENTO BASE
    # =========================
    open_price = datos["open"]
    change = ((price - open_price) / open_price) * 100 if open_price else 0

    # =========================
    # 📈 MOMENTUM (INTELIGENTE)
    # =========================
    if len(historial) >= 10:
        base = historial[-10]
        momentum = ((historial[-1] - base) / base) * 100 if base else 0
    else:
        momentum = 0

    # =========================
    # 📉 VOLATILIDAD (FILTRO DE RUIDO)
    # =========================
    if len(historial) >= 10:
        base = historial[-10]
        volatility = ((max(historial[-10:]) - min(historial[-10:])) / base) * 100 if base else 0
    else:
        volatility = 0

    # =========================
    # 🧠 SCORE INTELIGENTE (NO LINEAL)
    # =========================
    score = 50

    # tendencia principal (peso alto)
    score += momentum * 3.5

    # movimiento inmediato (peso medio)
    score += change * 2.0

    # penalización de ruido
    score -= volatility * 2.2

    # filtro de estabilidad (clave)
    if volatility > 2.5:
        score -= 5

    # clamp
    score = max(0, min(100, score))

    # =========================
    # 📊 TENDENCIA REAL
    # =========================
    if momentum > 0.6 and change > 0:
        trend = "ALCISTA"
    elif momentum < -0.6 and change < 0:
        trend = "BAJISTA"
    else:
        trend = "LATERAL"

    # =========================
    # 🎯 DECISIÓN INTELIGENTE
    # =========================

    # filtro de mercado lateral (evita ruido)
    if trend == "LATERAL":
        decision = "ESPERAR"

    else:
        # confirmación doble (evita falsas entradas)
        if score >= 72 and momentum > 0 and change > 0:
            decision = "COMPRA"
        elif score >= 72 and momentum < 0 and change < 0:
            decision = "VENTA"
        else:
            decision = "ESPERAR"

    # =========================
    # 📦 OUTPUT FINAL
    # =========================
    return {
        "asset": nombre,
        "price": round(price, 4),
        "score": round(score, 2),
        "trend": trend,
        "decision": decision,
        "momentum": round(momentum, 2),
        "volatility": round(volatility, 2),
        "change": round(change, 2)
    }