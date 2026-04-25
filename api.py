import requests
from config import API_CONFIG


def obtener_datos(simbolo):

    try:
        url = "https://api.twelvedata.com/price"  # 🔥 CAMBIO REALISTA (más estable que welvedata en free tiers)

        params = {
            "symbol": simbolo,
            "apikey": API_CONFIG["api_key"]
        }

        response = requests.get(url, params=params, timeout=10)

        # 🔴 error HTTP
        if response.status_code != 200:
            print(f"[API ERROR HTTP] {simbolo} → {response.status_code}")
            return None

        data = response.json()

        # 🔍 debug útil
        if "price" not in data:
            print(f"[API RAW] {simbolo} → {data}")
            return None

        try:
            price = float(data["price"])
        except:
            print(f"[API ERROR] price inválido → {data}")
            return None

        return {
            "open": price,
            "high": price,
            "low": price,
            "close": price,
            "price": price
        }

    except requests.exceptions.RequestException as e:
        print(f"[API CONNECTION ERROR] {simbolo} → {e}")
        return None

    except Exception as e:
        print(f"[API UNKNOWN ERROR] {simbolo} → {e}")
        return None