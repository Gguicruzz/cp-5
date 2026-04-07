#Nome: Guilherme cruz alves 

print("0 - SAIR")
print("1 – Exercício Lista")
print("2 – Exercício String")
print(". - para sair do programa")

 

       
           
match input("Escolha: "):
    case "1": 
        print("Exercício Lista")
        lista = []
        #para o usuário digitar algo na lista ou "." para sair do programa
        while True: 
            num = input ("digite algo para a lista ou . para sair: ")
            if num == ".": 
                break 
            else: 
                lista.append(num)
        print(lista)
        #aqui ele separa a lista numérica e lista de outros 
        for i in lista:
            if i.isnumeric():
                print("Lista númerica",i)
            
            if  not i.isnumeric():
             print("lista outros:",i)
        #aqui ele faz a soma, média, valor máximo e mínimo da lista numérica
        print("soma da lista numérica:",sum(lista))
        print("média da lista numérica:",sum(lista)/len(lista))
        print("valor máximo da lista numérica:",max(lista))
        print("valor mínimo da lista numérica:",min(lista))
        
        #aqui ele pergunta para o usuário digitar um número que já esta na lista e verifica se ele esta ou não
        numero = int(input("Digite um número que já esta na lista : "))
        if numero in lista:
            print("O número", numero, "está na lista.")
        else:
            print("O número", numero, "não está na lista.")
    
    
    case "2": 
            frase = input("Digite uma frase: ")
            print("Nessa frase tem: ")
            print( len(frase), "palavras")
            
def  vogais(frase: str) -> list:
    vogais = "aeiouAEIOU"
    contagem = 0
    lista_vogais = []
    while True:
       indice = frase.find(vogais, contagem)
       if indice == -1:
           break
       else:
           lista_vogais.append(frase[indice])
           contagem = indice + 1
    return lista_vogais  
frase_vogais = vogais(frase)
print("vogais", frase_vogais)

           
def count_specials(frase: str, specials='@!&*') -> tuple:
    counts = {ch: 0 for ch in specials}
    for ch in frase:
        if ch in counts:
            counts[ch] += 1
    total = sum(counts.values())
    return counts, total

especiais = count_specials(frase)  
print("caracteres especiais", especiais)    



   
           
                

    
        