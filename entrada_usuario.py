import request

usuario = input ("Digite o nome do usuário do GitHub: ")

url = f"https://api.github.com/users/{usuario}"

response = requests.get(url)

if response.status_code == 200:

        data = response.json()
        print("Nome:", dados["name"])
        print("Seguidores:", dados["followers"])
        print("Repositórios públicos:", dados["public_repos"])
    else:
        print("Usuário não encontrado.")