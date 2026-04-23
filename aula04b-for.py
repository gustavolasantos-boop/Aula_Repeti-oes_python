for cp in range(3):
    print(f"Produto {cp}")

# de 1 até 10, pulando de 2 em 2
for i in range(1, 11 , 2):
    print(i)

#Atividade 3
qtd_produtos = int(input("Digite a qtd. de produtos: "))

for i in range(qtd_produtos):
    print(f"Produto {i+1}")

    #LAÇOS ANINHADOS
    # ESTRUTURA DE REP. ENCADEADA

for i in range(0, 4): #começa do 0 e acaba no 3; se esforca um pouco pq tu entendeu isso na aula
    for j in range( 0, 3,2):
        print(f"i:{i}, j:{j}")