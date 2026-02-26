import pyttsx3
from num2words import num2words

def texto_a_voz(texto):
    engine = pyttsx3.init()
    engine.setProperty('rate', 130)
    engine.say(texto)
    engine.runAndWait()

def leer_numero_grande(numero):
    texto = num2words(numero, lang='es')  # Convertir el número a palabras en español
    texto_a_voz(texto)

# Ejemplo de uso
leer_numero_grande(200354230)

# Example usage
#texto = input("Texto : ")
#texto_a_voz(texto)
