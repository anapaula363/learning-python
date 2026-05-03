#
# 
# 
# algoritmo == "AnalisadorSentimentos"

#var
#  palavra: caracter
#inicio


#  senao
#    SE (palavra = "triste") ou (palavra = "odio") ou (palavra = "horrivel") entao
#      escreval("sentimentos: NEGATIVO")
#    senao
#      escreval("sentimento: NEUTO")
#    fimse
#  fimse
# 


palavra = input('Digite uma frase:')

if (palavra == "maravilhoso") or (palavra == "feliz") or (palavra == "excelente"):
    print("sentimento: POSITIVO")

elif(palavra == "triste") or (palavra == "odio") or (palavra == "horrivel"):
    print("sentimentos: NEGATIVO")