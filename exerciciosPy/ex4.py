#esse  é o exercicio 5 na lista  pois o 4 eu não cosegui fazer ainda
import random

def sorteio_dezenas():
    lista1 = list(range(10))  # [0,1,2,3,4,5,6,7,8,9]
    lista2 = list(range(10))

    dezenas = set()  # usamos set para evitar repetições

    while len(dezenas) < 5:
        random.shuffle(lista1) #.shuffle embaralha as listas 1 e 2
        random.shuffle(lista2)

        # sorteia um número de cada lista
        n1 = random.choice(lista1)
        n2 = random.choice(lista2)

        dezena = f"{n1}{n2}"

        # evita '00' e repetições
        if dezena != '00':
            dezenas.add(dezena)

    print("Dezenas sorteadas:")
    for d in dezenas:
        print(d)

# Executa a função
sorteio_dezenas()

