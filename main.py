from engine import Engine


def menu():

    print("\n==============================")
    print("📊 TRADING SYSTEM")
    print("==============================")
    print("1. FOREX")
    print("2. GENERAL")

    op = input("👉 Selecciona: ")

    return "FOREX" if op == "1" else "GENERAL"


if __name__ == "__main__":

    mode = menu()

    engine = Engine(mode)
    engine.run()