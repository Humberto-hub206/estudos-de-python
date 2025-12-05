#o exercicio 2 tem 3 atividades pelo que eu entendi
#primeira parte
def funcao(*args): #a função pode receber qualquer quantidade de argumentos
    qtd = len(args)
    concatenado = ''.join(str(arg) for arg in args) #pega todos os argumentos, transforma em texto e junta tudo numa única string, sem separação
    # .join() => junta todos os elementos em uma lista de string
    return qtd, concatenado
resultado = funcao(1,3,'flavio','avaty')
print(resultado)