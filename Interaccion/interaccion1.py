"""Interacción con el usuario"""
import random
import os

def dificultad ():
    """Define la dificultad del juego"""
    dificultad = {
        "1": "facil",
        "2": "medio",
        "3": "dificil"
    }
    intentos = {
        "facil": 12,
        "medio": 6,
        "dificil": 3
    }
    on = input("¿Desea elegir la dificultad?: Si o No ")
    on = on.upper()
    while on == "SI":
        print(dificultad) 
        print("Seleccione la difultad del juego: ")
        opcion = input("Ingrese el número correspondiente a la dificultad deseada: ")
        if opcion in dificultad:
            opcion = dificultad[opcion]
            print("La dificultad seleccionada es: ", opcion)
            print("Tus intentos son: ", intentos[opcion])
            return opcion, intentos[opcion]
        else: 
            print("Opcion no valida selecciona una dificultad valida")            
    else:
        print("La dificultad seleccionada es: facil")
        print("Tus intentos son: 12")
        return "facil", 12
def cargar_desde(nombre_archivo):
    carpeta_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_completa = os.path.join(carpeta_actual, nombre_archivo)
    with open(ruta_completa, "r", encoding="utf-8") as archivo:
        return [linea.strip().upper() for linea in archivo if linea.strip()]
def categoria ():
    """Define la categoria de la palabra a adivinar"""
    categoria = {
        "1": ("Animales", cargar_desde("animales.txt")),
        "2": ("Paises", cargar_desde("paises.txt")),
        "3": ("Objetos", cargar_desde("objetos.txt"))
    }
    print("Seleccione la categoria de la palabra a adivinar: 1. Animales, 2. Paises, 3. Objetos ")
    opcion = input("Ingrese el número correspondiente a la categoria deseada: ")
    if opcion in categoria:
        return categoria[opcion]
    else:
        print("Opcion no valida")
        return categoria()
def palabra_aleatoria(categoria):
    """Selecciona una palabra aleatoria de la categoria seleccionada"""
    return random.choice(categoria[1])

def juego():
    """Inicia el juego del ahorcado, adivina la palabra"""
    nivel, vidas = dificultad()
    letras_acertadas = []
    letras_erradas = []
    categoria_seleccionada = categoria()
    palabra_secreta = palabra_aleatoria(categoria_seleccionada)
    while vidas > 0: 
        print("Palabra a adivinar: ", " ".join([letra if letra in letras_acertadas else "_" for letra in palabra_secreta]))
        print("Letras acertadas: ", " ".join(letras_acertadas))
        print("Letras erradas: ", " ".join(letras_erradas))
        print("Vidas restantes: ", vidas)
        letra = input("Ingrese una letra: ").upper()
        if len(letra) != 1 or not letra.isalpha():
            print("Error: Ingresa únicamente una letra válida (sin números ni espacios).")
            continue
        if letra in letras_acertadas or letra in letras_erradas:
            print(f"Ya habías intentado con la letra '{letra}'. Prueba con otra.")
            continue
        if letra in palabra_secreta:
            letras_acertadas.append(letra)
            if all(letra in letras_acertadas for letra in palabra_secreta):
                print("¡Felicidades! Has adivinado la palabra: ", palabra_secreta)
                break
        else:
            letras_erradas.append(letra)
            vidas -= 1 
    if vidas == 0:
        print("Perdiste, tu palabra era", palabra_secreta)
juego()





