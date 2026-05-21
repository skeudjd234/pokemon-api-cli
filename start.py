import requests

pokemon_name = input("정보를 조회하고 싶은 포켓몬의 이름을 입력하세요:").strip().lower()
try:
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f'\n이름: {data["name"]}')
        print(f'\n신장: {data["height"]}')
        print(f'\n무게: {data["weight"]}')
        if data["abilities"]:
            for i, item in enumerate(data["abilities"], start=1):
                print(f'\n능력 {i}: {item["ability"]["name"]}')
        else:
            print("\n능력이 없습니다.")
    elif response.status_code == 404:
        print("\n올바른 포켓몬의 이름을 입력하세요.")
    else:
        print("\n요청 실패.")
except requests.exceptions.RequestException:
    print("\n인터넷 요청 중 문제가 발생하였습니다.")