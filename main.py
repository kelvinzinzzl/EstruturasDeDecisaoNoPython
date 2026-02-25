# usuario = input("digite o seu usuário: ")
# senha = int(input("digite a sua senha: "))
# if usuario == "admin" and senha == 1234:
#   print(f"bem-vindo {usuario}!")
#   idade = int(input("digite a sua idade: "))
#   match idade:
#     case 18:
#       print("você é maior de idade!") 
#     case 17:
#       print("você é menor de iadade!")
#     case _:
#       print("não sei qual a sua classificação!")
# else:
#   if usuario != "admin":
#     print("usuário incorreto!")
#   elif senha != 1234:
#     print("senha incorreta!")
#   else:
#     print("usuário e senha incorretos!")

usuario = input("digite seu usuário: ")
senha = int(input("digite a sua senha: "))
print(f"bem-vindo {usuário}!" if usuario == "admin" and
senha ==1234 else "usuário ou senha incorretos!")