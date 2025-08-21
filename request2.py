import requests
from bs4 import BeautifulSoup

url = 'https://sp.senai.br/unidade/santanadeparnaiba/'

try:
    response = requests.get(url)
    response.raise_for_status()  # Lança erro se o status não for 200
    soup = BeautifulSoup(response.text, 'html.parser')
    h1_tag = soup.find('h1')
    if h1_tag:
        print('Conteúdo do h1:', h1_tag.text.strip())
    else:
        print('Tag h1 não encontrada.')
except requests.exceptions.RequestException as e:
    print("Deu erro fi, não existe, tenta de novo")