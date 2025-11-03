import requests
def send_request(url:str = None) -> dict:
  response = requests.get(url)
  if response.status_code == 200:
    return response.json()
  return False

def main():
  url = 'https://swapi.dev/api/people/1/'
  response = send_request(url)
  if not response:
    print('ничего не получилось')
    return

  name = response['name']
  height = response['height']
  mass = response['mass']
  hair_color = response['hair_color']
  homeworld = response['homeworld']

  response2 = send_request(homeworld)
  homeworld_name = response2['name']

  url3 = 'https://swapi.dev/api/starships/10/'
  response3 = send_request(url3)
  ship_name = response3['name']
  pilots = response3['pilots']



  print(f'Имя: {name}\nРост: {height}\nВес: {mass}\nЦвет волос: {hair_color}\n')
  print(f'{name} живёт на планете {homeworld_name}\n')
  print(f'Пилоты {ship_name}:')
  for i in pilots:
    print(f'- {send_request(i)["name"]}')

if __name__ == '__main__':
  main()
