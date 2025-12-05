#segunda parte
palavras = ['fita','Adenilton','armario','gaveta','Bruna','adentro','folga','impressora']
filtro = [p for p in palavras if not p.lower().startswith('a')] #pega as palavras que não começam com a
#.lower = transforma todas as letras da palavra "p" em minusculas. evitando A != a
#.startswith = verifica se a string começa com um texto. no caso "a"
print(filtro)