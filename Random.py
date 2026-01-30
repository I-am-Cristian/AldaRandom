import random
import string

def numero_aleatorio(num1, num2):
    return random.randint(num1,num2)

def cadena_aleatoria(longitud):
    letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return ''.join(random.choice(letras) for _ in range (longitud))

def random_id():
    return cadena_aleatoria(10)

def main():
    print("numero random:", numero_aleatorio(1, 100))
    print("cadena aleatoria", cadena_aleatoria(8))
    print("Random ID", random_id())
    
main()