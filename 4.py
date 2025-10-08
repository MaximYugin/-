import aiohttp, aiofiles
import asyncio
from bs4 import BeautifulSoup
import os


sem = asyncio.Semaphore(30)


async def main():
    z = []
    x = 'https://asyncio.ru/zadachi/3/'
    async with aiohttp.ClientSession() as session:
        async with session.get('https://asyncio.ru/zadachi/4/index.html') as response:
            a = await response.text()
            soup = BeautifulSoup(a, 'html.parser')
            main_tag = soup.find('main')
            img_tags = main_tag.find_all('img')
            for i in img_tags:
                async with session.get(f'https://asyncio.ru/zadachi/4/{i}') as resp:
                    async with aiofiles.open(rf'C:\Users\User\Desktop\rf\https://asyncio.ru/zadachi/4/{i}.jpg', 'wb') as f:
                        content = await resp.read()
                        await f.write(content)

def get_folder_size(folder_path):
    total_size = 0
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            total_size += os.path.getsize(file_path)
    return total_size


folder_path = r"C:\Users\User\Desktop\rf"
print(get_folder_size(folder_path))

asyncio.run(main())