from ponto import Ponto

pontos = []

with open("dados.txt", "r") as arquivo:
    for linha in arquivo:
        linha = linha.strip()

        # pula linhas vazias
        if linha == "":
            continue

        partes = linha.split()

        # garante que há pelo menos 3 elementos
        if len(partes) < 3:
            print("Linha inválida ignorada:", linha)
            continue

        nome = partes[0]
        x = int(partes[1])
        y = int(partes[2])

        ponto = Ponto(nome, x, y)
        pontos.append(ponto)

for p in pontos:
    print(p)
