import random
decisao= int(input("Quer jogar no modo: 1- fácil, 2- médio, ou 3-difícil?(Digite o numero da dificuldade)"))
while decisao not in [1, 2, 3]:
    print("Comando inválido. Tente novamnete")
    decisao = int(input("Quer jogar no modo: 1- fácil, 2- médio, ou 3-difícil?(Digite o numero da dificuldade)"))#uso de variavel universal para praticidade na hora de escrever o codigo
#Dificuldades:
def facil(lin,col):
    b=10#Quantidades de bombas
    bombas =[ [" " for _ in range(col)] for _ in range(lin)]
    i=0#contador
    while i<b:
        bombas_lin = random.randint(0, lin - 1)
        bombas_col = random.randint(0, col - 1)#sorteo da coordenadas das bomba
        if bombas[bombas_lin][bombas_col] == " ":
            bombas[bombas_lin][bombas_col] = "b"
            i+=1
    return bombas



def medio(lin,col):
        b = 40
        bombas =[ [" " for _ in range(col)] for _ in range(lin)]
        i=0
        while i < b:
            bombas_lin = random.randint(0, lin - 1)
            bombas_col = random.randint(0, col - 1)
            if bombas[bombas_lin][bombas_col] == " ":
                bombas[bombas_lin][bombas_col] = "b"
                i += 1
        return bombas


def dificil(lin,col):
    b = 99
    bombas =[ [" " for _ in range(col)] for _ in range(lin)]#tem que trocar lin pelo col necessariamente pois col tem maior valor(se n não faz toda a matriz)
    i=0
    while i < b:
        bombas_lin = random.randint(0, lin - 1)
        bombas_col = random.randint(0, col - 1)
        if bombas[bombas_lin][bombas_col] == " ":
            bombas[bombas_lin][bombas_col] = "b"
            i += 1
    #campo_real(lin, col, bombas)
    return bombas

def campo_real(lin, col, bombas):
    certo = False
    while not certo:
        try:#garantir que n seja colocado comando errados
            linha = int(input("Qual linha você escolhe? "))#Primeira jogada
            colu = int(input("Qual coluna você escolhe? "))
            if 1 <= linha <= lin and 1 <= colu <= col: certo = True
            else: print("Fora do mapa!")
        except: print("Digite números!")

    lih, coli = linha - 1, colu - 1
    
    primeira_jogada = True
    while primeira_jogada:
        while bombas[lih][coli] == "b":#Verificar se primeira jogada não foi em espaço bomba
            if decisao == 1: bombas = facil(lin, col)#se sim, repete mapa até achar um ideal
            elif decisao == 2: bombas = medio(lin, col)
            else: bombas = dificil(lin, col)
        
        contagem1 = 0#fazer com que começe a primeira jogada com cascata(clicar em 0)
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                ni, nj = lih + di, coli + dj
                if 0 <= ni < lin and 0 <= nj < col and bombas[ni][nj] == "b":#Garantir que vizinhos so sejam pegos que estiverem dentro da matriz e também ver se tem bombas em casa vizinha
                    contagem1 += 1
        
        if contagem1 == 0 :#Contagem serve para garantir para a primeira jogada aconteçer uma "cascata"(sempre ser 0 na primeira jogada)
            primeira_jogada = False
        else:
            if decisao == 1: bombas = facil(lin, col)#repete mapa se não atingir o resultado esperado
            elif decisao == 2: bombas = medio(lin, col)
            else: bombas = dificil(lin, col)

    resultado = [[0 for _ in range(col)] for _ in range(lin)]
    for i in range(lin):#Fazer a contagem de espaços vizinhos das bombas
        for j in range(col):
            if bombas[i][j] == "b":
                resultado[i][j] = "b"
            else:
                cont = 0#numero da casa em relação as bombas
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:#Verifica em uma casa se suas vizinhos tem bombas
                        ni= i + di 
                        nj =  j + dj
                        if 0 <= ni < lin and 0 <= nj < col and bombas[ni][nj] == "b":
                            cont += 1
                resultado[i][j] = cont#adiciona a matriz final o campo a ser jogado
    return resultado, lih, coli, bombas 

def restricao(lin,col):#serve para garantir que usuário não escolha uma coluna ou linha inválida
    restricao_lin = list(range(1, lin + 1))
    restricao_col = list(range(1, col + 1))
    return restricao_lin,restricao_col



def inicio(decisao):#Onde será decidido o tamanho da matriz
    if int(decisao)==1:
        linhas=9
        colunas=9
        return linhas, colunas
    if decisao==2:
        linhas=16
        colunas=16
        return linhas, colunas
    if decisao==3:
        linhas = 16
        colunas = 32
        return linhas, colunas


def matriz_jogo(decisao):#função principal
   comeco=inicio(decisao)
   lin, col = comeco[0], comeco[1]#dimensões da matriz
   restricao_lin,restricao_col=restricao(lin,col)
   
   if decisao==1: 
       mapa=facil(lin,col)
   elif decisao==2: 
       mapa=medio(lin,col)
   else: 
       mapa=dificil(lin,col)
   
   campo=[[" " for _ in range(col)] for _ in range(lin)]#criação de uma matriz com espaços vazios para vizualização do usuário
   fim_jogo = False
   jogada_1=True
   while fim_jogo == False:
       contar=0
       for colunas in range(col+1):#mostrar numero da coluna
           if colunas!=col:
                if colunas<10:
                    print(colunas, end="   ")
                else:
                    print(colunas,end="  ")
           else:
               print(colunas)
        
       for matrix in campo:
           contar+=1#mostra numero da linha 
           if contar<10:
            print(str(contar)+" | "+ " | ".join(matrix)+" | ")#Fazer print da matriz visualizável pelo usuário de maneira mais 
           else:
               print((str(contar)+"| "+ " | ".join(matrix)+" | "))
       
       if jogada_1:
           resultado, linha, colu,mapa = campo_real(lin, col, mapa)
           jogada_1 = False
       else:
           try:
                linha= int(input("Qual linha? "))
                colu= int(input("Qual coluna? "))
                if linha not in restricao_lin or colu not in restricao_col:#verificação de restrição
                    print("Inválido!")
                    continue
           except: 
            print("Erro!")
            continue
           linha -= 1; colu -= 1#fazer que seja mais intuitivo a escolha de linha e coluna(não começa por 0 para o usuário)
        #caso clique em espaço ja descoberto
       if campo[linha][colu] != " ":
           print("Já escolhida!") 
           continue
        #Se perder:
       if resultado[linha][colu] == "b":
           for r in resultado: print(" | "+ " | ".join(map(str, r))+" | ")#Printa o mapa completo
           print("Você perdeu!")#
           fim_jogo = True
           continue
       
       # Cascata
       campo[linha][colu] = str(resultado[linha][colu])
       if resultado[linha][colu] == 0:#Verifica se clicou em 0 e se sim, marca a cordenada colocada na variavel
            pendentes = [(linha, colu)] 
            while pendentes:#enquanto tiver coordenadas 0
                at_i, at_j = pendentes.pop() #tira ultima coordenada colocado e analisa os vizinhos, dos quais tbm vao ser tirados
                for di in range(at_i - 1, at_i + 2):
                    for dj in range(at_j - 1, at_j + 2):
                        if 0 <= di < lin and 0 <= dj < col:#estar dentro do campo
                            if campo[di][dj] == " ":
                                campo[di][dj] = str(resultado[di][dj]) 
                                if resultado[di][dj] == 0:
                                    pendentes.append((di, dj))#adiciona vizinhos a lista, ate não1 ter mais 0 na vizinhança

       fechados = sum(conta.count(" ") for conta in campo)#Calcula quantaos espaços vazios ainda tem. Determina a vitoria
       if decisao == 1:
            bombas_no_jogo = 10
       elif decisao == 2:
            bombas_no_jogo = 40
       elif decisao == 3:
            bombas_no_jogo = 99
       if fechados == bombas_no_jogo:
           print("VOCÊ VENCEU!") 
           fim_jogo = True











matriz_jogo(decisao)#começo do codigo
