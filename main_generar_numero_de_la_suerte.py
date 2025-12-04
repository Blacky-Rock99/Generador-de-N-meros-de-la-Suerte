import os
import random

# --- Funciones del bot ---

def coin_flip():
    return random.choice(["Cara", "Cruz"])

def random_emoji():
    emojis = ["😀", "🤣", "😎", "😡", "👻", "🤖", "🐶", "🐱", "🔥", "💎"]
    return random.choice(emojis)

def lucky_number():
    return random.randint(1, 100)

# --- Limpiar pantalla ---
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# --- Main ---
def main():
    while True:
        clear_screen()

        print("===============================")
        print("        🤖 MI SUPER BOT")
        print("===============================")
        print("1 - Lanzar moneda")
        print("2 - Emoji aleatorio")
        print("3 - Número de la suerte")
        print("4 - Salir")
        print("===============================")

        choice = input("\n¿Qué opción eliges?: ")

        clear_screen()

        if choice == "1":
            print("🪙 Lanzando moneda...\n")
            print("Resultado:", coin_flip())

        elif choice == "2":
            print("😄 Emoji seleccionado:\n")
            print(random_emoji())

        elif choice == "3":
            print("🍀 Tu número de la suerte es:\n")
            print(lucky_number())

        elif choice == "4":
            print("¡Hasta luego! 👋")
            break

        else:
            print("❌ Opción no válida.")

        input("\nPresiona ENTER para volver al menú...")

if __name__ == "__main__":
    main()
