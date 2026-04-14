import requests
cep = input("Digite o CEP: ")

url = f"https://viacep.com.br/ws/{cep}/json/"
resposta = requests.get(url)
dados = resposta.json()

if "erro" not in dados:
    print('CEP:', dados['cep'])
    print('Logradouro:', dados['logradouro'])
    print('Bairro:', dados['bairro'])
    print('Cidade:', dados['localidade'])
    print('Estado:', dados['uf'])
else:
    print("CEP não encontrado.")