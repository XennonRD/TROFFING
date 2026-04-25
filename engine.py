import time

from config import ACTIVOS_GENERAL, ACTIVOS_FOREX, INTERVALO_SEGUNDOS
from api import obtener_datos
from analyzer import analizar
from memory import Memory


class Engine:

    def __init__(self, mode="GENERAL"):

        self.memory = Memory()

        if mode == "FOREX":
            self.activos = ACTIVOS_FOREX
        else:
            self.activos = ACTIVOS_GENERAL

    def run(self):

        ciclo = 1

        while True:

            compras = 0
            ventas = 0
            esperas = 0
            scores = []

            print("\n" + "=" * 120)
            print(f"📊 SMART MARKET ENGINE | CICLO #{ciclo}")
            print("=" * 120)

            resultados = []

            for nombre, simbolo in self.activos.items():

                datos = obtener_datos(simbolo)

                if not datos:
                    print(f"⚠ SIN DATOS: {nombre}")
                    continue

                price = datos["price"]

                self.memory.add(nombre, price)
                historial = self.memory.get(nombre)

                res = analizar(nombre, datos, historial)

                decision = res["decision"]
                scores.append(res["score"])

                if decision == "COMPRA":
                    compras += 1
                elif decision == "VENTA":
                    ventas += 1
                else:
                    esperas += 1

                barra = "█" * int(res["score"] // 10) + "░" * (10 - int(res["score"] // 10))

                # ==============================
                # 📊 OUTPUT ULTRA DETALLADO
                # ==============================
                print("\n" + "-" * 120)
                print(f"📌 ACTIVO        : {nombre}")
                print(f"💰 PRECIO        : {res['price']}")
                print(f"📊 SCORE         : {res['score']}")
                print(f"📈 TENDENCIA     : {res['trend']}")
                print(f"⚡ MOMENTUM      : {res['momentum']}")
                print(f"📉 VOLATILIDAD   : {res['volatility']}")
                print(f"📊 CAMBIO %      : {res['change']}")
                print(f"🎯 DECISIÓN      : {decision}")
                print(f"📊 FUERZA        : {barra}")

                resultados.append(res)

            # ==============================
            # 📊 RESUMEN GLOBAL MEJORADO
            # ==============================
            print("\n" + "=" * 120)
            print("📊 GLOBAL MARKET ANALYSIS")
            print("=" * 120)

            if resultados:

                avg_score = sum(scores) / len(scores)

                best = max(resultados, key=lambda x: x["score"])

                print(f"🔥 MEJOR ACTIVO     : {best['asset']}")
                print(f"💰 PRECIO           : {best['price']}")
                print(f"📊 SCORE            : {best['score']}")
                print(f"🎯 SEÑAL            : {best['decision']}")
                print(f"📈 TENDENCIA        : {best['trend']}")
                print(f"⚡ MOMENTUM         : {best['momentum']}")
                print(f"📉 VOLATILIDAD      : {best['volatility']}")

                print("\n" + "-" * 120)
                print(f"🟢 COMPRA : {compras}")
                print(f"🔴 VENTA  : {ventas}")
                print(f"🟡 ESPERA : {esperas}")
                print(f"📊 SCORE PROMEDIO : {round(avg_score,2)}")

                if compras > ventas:
                    print("📈 SESGO: BULLISH → mercado con presión alcista")
                elif ventas > compras:
                    print("📉 SESGO: BEARISH → mercado con presión bajista")
                else:
                    print("⚖ SESGO: NEUTRAL → sin dirección clara")

            print("=" * 120)

            ciclo += 1
            time.sleep(INTERVALO_SEGUNDOS)