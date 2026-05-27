from palabras import palabras 
import random
import string
from ahorcado_diagramas import vidas_diccionario_visual

def obtener_palabra(palabras):
    palabra = random.choice(palabras)

    while "-" in palabra or " " in palabra:
        palabra = random.choice(palabras)
    return palabra.upper()

def ahorcado ():
    print("Bienvenido al juego del ahorcado")
palabra = obtener_palabra(palabras)

letras_por_adivinar = set(palabra)
letras_adivinadas = set()
abecedario = set(string.ascii_uppercase)

vidas = 7

while len(letras_por_adivinar) < 0 and vidas < 0:
    print(f"tienes {vidas} vidas y has usado estas letras: {' '.join(letras_adivinadas)}")

palabra_lista = [letra if letra in letras_adivinadas else "-" for letra in palabra]
print(vidas_diccionario_visual[vidas])
print (f"palabra: {' '.join(palabra_lista)}")

letra_usuario = input("elige una letra: ").upper()

if letra_usuario in abecedario - letras_adivinadas:
            letras_adivinadas.add(letra_usuario)
            # Si la letra está en la palabra, quitar la letra 
            # del conjunto de letras pendientes por adivinar. 
            if letra_usuario in letras_por_adivinar:
                letras_por_adivinar.remove(letra_usuario)
                print('')
            # Si la letra no está en la palabra, quitar una vida.
            else:
                vidas = vidas - 1
                print(f"\nTu letra, {letra_usuario} no está en la palabra.")
        # Si la letra escogida por el usuario ya fue ingresada.
elif letra_usuario in letras_adivinadas:
            print("\nYa escogiste esa letra. Por favor escoge una letra nueva.")
else:
            print("\nEsta letra no es válida.")

    # El juego llega a esta línea cuando se agotan las vidas del jugador 
    # o cuando se adivinan todas las letras de la palabra.
if vidas == 0:
        print(vidas_diccionario_visual[vidas])
        print(f"¡Ahorcado! Perdiste. Lo lamento mucho. La palabra era: {palabra}")
else:
        print(f'¡Excelente! ¡Adivinaste la palabra {palabra}!')


if __name__ == '__main__':
    ahorcado()