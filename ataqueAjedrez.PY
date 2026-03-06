import numpy as np
import random

#muestra el "tablero de ajedrez"
def mostrarTablero(tablero):
        print("Tablero:\n")
        for fila in matriz:
            print(' '.join(str(elem) for elem in fila))

#funciones para saber si la pieza ataca al rey
def peonAtacaRey(tablero):
    ataca = False
    i = 0
    f = 1
    fila_rey, columna_rey = encontrar_posicion(tablero, 1)
    fila_peon, columna_peon = encontrar_posicion(tablero, 'p')
    columna_peon += 1
    fila_peon +=1
    for i in range(f):
        if fila_rey == fila_peon and columna_peon == columna_rey:
            ataca = True
        fila_peon = fila_peon - 2
    return ataca 


def torreAtacaRey(tablero, atacante = 't'):
    fila_rey, columna_rey = encontrar_posicion(tablero, 1)
    fila_torre, columna_torre = encontrar_posicion(tablero, atacante)
    ataca = False
    if fila_torre == fila_rey or columna_rey == columna_torre:
        ataca = True
    return ataca 

def alfilAtacaRey(tablero, atacante = 'a'):
    fila_rey, columna_rey = encontrar_posicion(tablero, 1)
    fila_alfil, columnaalfil = encontrar_posicion(tablero, atacante)
    ataca = False
    for i in range(0, 6):
        if (fila_rey == fila_alfil + i) and ((columna_rey == columnaalfil + i) or (columna_rey == columnaalfil - i)):
            ataca = True
        elif (fila_rey == fila_alfil - i) and ((columna_rey == columnaalfil + i) or (columna_rey == columnaalfil - i)):
            ataca = True
    return ataca 

def caballoAtacaRey(tablero):
    ataca = False
    i = 0
    f = 3
    fila_rey, columna_rey = encontrar_posicion(tablero, 1)
    fila_caballo, columna_caballo = encontrar_posicion(tablero, 'c')
    if (fila_caballo - 2 == fila_rey) and ((columna_caballo + 1 == columna_rey) or (columna_caballo - 1 == columna_rey)):
        ataca = True
    elif (fila_caballo - 1 == fila_rey) and ((columna_caballo + 2 == columna_rey) or (columna_caballo - 2 == columna_rey)):
        ataca = True
    elif (fila_caballo + 2 == fila_rey) and ((columna_caballo + 1 == columna_rey) or (columna_caballo - 1 == columna_rey)):
        ataca = True
    elif (fila_caballo + 1 == fila_rey) and ((columna_caballo + 2 == columna_rey) or (columna_caballo - 2 == columna_rey)):
        ataca = True

    return ataca
    
def reynaAtacaRey(tablero):
    ataca = False
    if alfilAtacaRey(tablero, 'r') or torreAtacaRey(tablero, 'r'):
        ataca = True
    
    return ataca
    

#creo una funcion q le das el tablero y la pieza y te devuelve la ubicacion
def encontrar_posicion(matriz, pieza):
    for fila in range(8):
        for columna in range(8):
            if matriz[fila][columna] == pieza:
                return fila, columna
    return None

matriz = np.zeros((8, 8), dtype=object) #creo una matriz 8x8 simulando un tablero de ajedrez
#el dtype es para poder mezclar numeros y letras en la matriz
piezas = {
    'p': [],  # peon
    't': [],  # torre
    'a': [],  # alfil
    'r': [],  # reina
    'c': [],  # caballo
    '1': []   # rey 
}
ocupadas = set() #para no poner una letra sobre otra si se da el caso

# Función para obtener una posición aleatoria pero q no este ocupada
def posicion_libre():
    while True:
        fila = random.randint(0, 7)
        columna = random.randint(0, 7)
        if (fila, columna) not in ocupadas:
            ocupadas.add((fila, columna))
            return fila, columna

# Colocar el número 1 (rey) en una posición aleatoria 
f, c = posicion_libre()
matriz[f, c] = 1
piezas['1'].append((f + 1, c +1)) 
    
#metemos las piezas en el tablero
letras = ['p', 't', 'a', 'r', 'c']
for letra in letras:
    f, c = posicion_libre()
    matriz[f, c] = letra
    piezas[letra].append((f + 1, c + 1))#agrego donde se ubica cada pieza en su lista

mostrarTablero(matriz)

if peonAtacaRey(matriz):
    print("PEON ATACA")
else:
    print("PEON NO ATACA")

if torreAtacaRey(matriz):
    print("TORRE ATACA")
else:
    print("TORRE NO ATACA")

if caballoAtacaRey(matriz):
    print("CABALLO ATACA")
else:
    print("CABALLO NO ATACA")

if alfilAtacaRey(matriz):
    print("ALFIL ATACA")
else:
    print("ALFIL NO ATACA")

if reynaAtacaRey(matriz):
    print("REYNA ATACA")
else:
    print("REYNA NO ATACA")


