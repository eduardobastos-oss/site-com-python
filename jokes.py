import requests

url = "https://official-joke-api.appspot.com/random_joke"

resposta = requests.get(url)

dados = resposta.json()

print("==========================================")
print("PIADA DO DIA")
print("==========================================")

print(dados["setup"])
input("Pressione ENTER para ver a resposta...")

print(dados["punchline"])