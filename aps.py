chave = 1234
idade = 18
admin = True

CHAVE = 1234
maiorDeIdade = idade >= 18

if (chave == CHAVE and maiorDeIdade) or (maiorDeIdade and admin):
    print("você tem acesso")
      
else:
    print("você não tem acesso")