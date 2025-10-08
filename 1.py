import asyncio
import aiohttp

# Список прокси-серверов
proxies = [
    'http://fflywpfd:nteoj9ltfr2f@38.154.227.167:5868',
    'http://fflywpfd:nteoj9ltfr2f@38.153.152.244:9594',
]

async def check_proxy(proxy):
    url = 'http://httpbin.org/ip'  # URL для проверки прокси
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, proxy=proxy, timeout=5) as response:
                if response.status == 200:
                    data = await response.json()
                    print(f'Прокси {proxy} работает. IP: {data["origin"]}')
                else:
                    print(f'Прокси {proxy} не работает. Статус: {response.status}')
    except Exception as e:
        print(f'Ошибка с прокси {proxy}: {e}')

async def main():
    tasks = [check_proxy(proxy) for proxy in proxies]
    await asyncio.gather(*tasks)

# Запуск асинхронного кода
asyncio.run(main())