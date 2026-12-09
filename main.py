import random
import requests

API_URL = "https://api-colombia.com/api/v1/TypicalDish"


# ---------- PASO 1: ENTRADA DEL USUARIO ----------
def pedir_numero(mensaje):
    """Pide un número entero al usuario y repite hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit():
            return int(texto)
        print("⚠️  Por favor escribe un número entero positivo.")


# ---------- PASO 2: SALIDA ----------
def ingredientes_a_texto(dish):
    """La API puede devolver los ingredientes como texto o como lista."""
    ingredientes = dish.get("ingredients")
    if isinstance(ingredientes, list):
        return ", ".join(str(i) for i in ingredientes)
    return ingredientes or "No disponible"


def mostrar_plato(dish):
    print()
    print(f"🍽️  {dish.get('name', 'Sin nombre')}  (#{dish.get('id')})")
    print(f"   🥘 Ingredientes: {ingredientes_a_texto(dish)}")
    descripcion = dish.get("description")
    if descripcion:
        print(f"   📖 {descripcion}")


def mostrar_banner():
    print("╔════════════════════════════════════════╗")
    print("║  🇨🇴  MENÚ DE SABORES DE COLOMBIA  🇨🇴  ║")
    print("╚════════════════════════════════════════╝")


# ---------- PASO 3: API (función que califican los tests) ----------
def dish_fetch(num):
    """Recibe un número y devuelve un diccionario con la información del plato."""
    respuesta = requests.get(f"{API_URL}/{num}", timeout=10)
    respuesta.raise_for_status()
    return respuesta.json()


# ---------- PASO 4: PROCESAR JSON ----------
def listar_platos():
    """Trae todos los platos de la API (una lista de diccionarios)."""
    respuesta = requests.get(API_URL, timeout=10)
    respuesta.raise_for_status()
    return respuesta.json()


def buscar_platos(platos, termino):
    """Filtra los platos cuyo nombre o ingredientes contengan el término."""
    termino = termino.lower()
    return [
        p for p in platos
        if termino in p.get("name", "").lower()
        or termino in ingredientes_a_texto(p).lower()
    ]


def plato_aleatorio(platos):
    return random.choice(platos)


# ---------- PASO 5: MENÚ INTERACTIVO ----------
def main():
    mostrar_banner()
    nombre = input("\n👋 ¿Cómo te llamas? ").strip() or "viajero"
    print(f"\n¡Bienvenido, {nombre}! Vamos a recorrer Colombia a través de su comida.")

    mi_menu = []

    while True:
        print("\n─── ¿Qué quieres hacer? ───")
        print("1. Ver un plato por su número")
        print("2. Buscar por nombre o ingrediente")
        print("3. 🎲 Sorpréndeme con un plato")
        print("4. ➕ Agregar un plato a mi menú")
        print("5. 📋 Ver mi menú")
        print("0. Salir")

        opcion = input("\nElige una opción: ").strip()

        try:
            if opcion == "1":
                numero = pedir_numero("Número del plato: ")
                mostrar_plato(dish_fetch(numero))

            elif opcion == "2":
                termino = input("🔎 ¿Qué buscas? ").strip()
                resultados = buscar_platos(listar_platos(), termino)
                if resultados:
                    print(f"\nEncontré {len(resultados)} resultado(s):")
                    for plato in resultados:
                        mostrar_plato(plato)
                else:
                    print(f'No encontré nada con "{termino}" 😢')

            elif opcion == "3":
                print("\n✨ Hoy te recomiendo:")
                mostrar_plato(plato_aleatorio(listar_platos()))

            elif opcion == "4":
                numero = pedir_numero("Número del plato a agregar: ")
                plato = dish_fetch(numero)
                if any(p["id"] == plato["id"] for p in mi_menu):
                    print("Ese plato ya está en tu menú.")
                else:
                    mi_menu.append(plato)
                    print(f"✅ \"{plato['name']}\" agregado a tu menú.")

            elif opcion == "5":
                if not mi_menu:
                    print("Tu menú está vacío. Usa la opción 4 para agregar platos.")
                else:
                    print(f"\n📋 MENÚ DE {nombre.upper()}")
                    for plato in mi_menu:
                        mostrar_plato(plato)

            elif opcion == "0":
                print(f"\n¡Buen provecho, {nombre}! 🇨🇴 Gracias por probar el menú.")
                break

            else:
                print("Opción no válida, intenta de nuevo.")

        except requests.exceptions.HTTPError:
            print("❌ Ese plato no existe en la API. Prueba con otro número.")
        except requests.exceptions.RequestException:
            print("❌ No pude conectarme a la API. Revisa tu internet.")


if __name__ == "__main__":
    main()