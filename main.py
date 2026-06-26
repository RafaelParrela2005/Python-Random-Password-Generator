import random
import string

# Gerador de Senhas Aleatórias

print("Programa: Boas vindas ao Gerador de Senhas Aleatórias!! ")

while True:
    password_lenght = int(input("Programa: Qual tamanho escolhido para a senha?\nUsuário: "))
    if password_lenght > 5:
        break
    else:
        print("Programa: A senha deve ser maior ou igual a 6 caracteres. ")

characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

password = ""

for i in range(password_lenght):
    password += random.choice(characters)

print(f"Programa: A senha gerada é {password}.")