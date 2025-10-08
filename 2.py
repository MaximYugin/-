import asyncio
import aiohttp
from bs4 import BeautifulSoup
from openpyxl import Workbook, load_workbook

urls_yandex = ['https://market.yandex.ru/card/vertikalnyy-pylesos-kt-5180-1-cherno-zheltyy/103282415721?do-waremd5=LlxS0QmFW5ZzzWUeZs4vqQ&sponsored=1&cpc=ab8ZlcHLAxdFtWaIbnhavN2zErYQ5cqKVPjFPBF68giViqkyzAdJ9B8GbZS_sH2EYYcDWQDk-iSVwSdR_By-aJZaunO6GmgyTiF3Kk2LWeyba4DlmAWbo1MJIGhpERKZw6oRvrqFcmRvVKiLTQAhczXC4wUgP20Cook6j8JRKl80OCSbqZviia05S0RZdh3aMMWU3icS_bqFXWezGG8fZT6V5ZpIcIu1tf2twJFJFKATVetfOTjXwLWKdW7JL_LyHonxB_WVmEkf4uddoPAHB_mlMP3EK26QBqD1JkYzqKOL5x31sbEfSqqps70KHh54PbsYguT94UUz8jXFh83Rk14opMEVmTuaV4hZZ1KahzW4gyH9G_cX0Rocrv95kt6JZk4AZFFzrNvGAgSxOrNZ9jafVUVYHE-pQd-4DlbUKbMvvVjCUwrkB8TLaT4aGye1FXq-QwRLHVPiHzNkyixbiPNmPyTa0uKij2cQwzhpbmF8xVwzmpr9k7D-TN_F1zJ4', 'https://market.yandex.ru/card/ruchnoy-vertikalnyy-pylesos-enchen-vacuum-cleaner-v1-chernyy--dopolnitelnyy-filtr-s-konteynerom--bez-meshka/102497561616?do-waremd5=0Xr8VJfDjf6jkyTi2Tc_Yw&cpc=nVYi6zlM6RF5mozZyH4Bd-8e2svxhOu6lvtIUz3oJ5Lid9DSzuh7ZsA68NwNlpDE3Rn2HuOJ98_bEYlzXXPyYn5jXt6PAw7OQRbLKD287oTxN8LthtPXV4iImv4Ieq_h9cQaLaH8PXlJPMvcpfikf3qCJkf9qOV9H0YHMHZ0pvEQXtl2VEJgb4C4uEiCmxhhiteGAikHpT5JViPzc5YYi1WVUcraaXsT1V1PeFYjExExuenutnfEPSay0BV2-RxGghLb8CLReHGHSFl5FN4LyxV-yQ_h5ICRUb7J4yLQlv9suGW6qmPkh7Ea-STveo0F2RVFMCo3ZrngGB62zV2MGZpgMYL-a8tKA_XXpl82Wn3kRKMNxGI-5SNEybS_d7VtbP9zw6RjsJDoUOMFaXleqUjyd9l1v6WpEe9dsBhhPRMmqrDzuxqJMVGt30ndBUvv',
               'https://market.yandex.ru/product--smartfon-apple-iphone-16-pro-128-gb-dual-nano-sim-esim-belyi-titan/357396943?sku=103295176768&offerid=g7fKxsGpxyM-Da4HekCFhg&cpc=mL7dD-DSd3RVXQFRlESQRLNCCmxAf1S38NM-yOxHGYuHotuur4Zd-dTSAUt1T6Ike1HB-QUGieg91uM-QyuydCINkRIS8wAeG30ZMl1JY_QgzLEnUYmy3Ntaywy4jTJfZ-Y9wyiBcvR3B60hc87PEpw0f7J9eI1qr7L_yfNHnmjdQSKeAT-2DnRM4sXCIhwZLQW0YFit9urt4j1DrHmB8vSGxkiOShOe-Qd1aWZE4Hgl0GxD5vUAGTQ4M-cxzShh&show-uid=17427374057339404522006003&uniqueId=1873398&lr=47',
               ]
z = []
async def yandex(url, session):

    async with session.get(url) as response:
        soup = BeautifulSoup(await response.text(), 'lxml')
        price = soup.find(class_='ds-text ds-text_weight_bold ds-text_color_price-term ds-text_typography_headline-3 ds-text_headline-3_tight ds-text_headline-3_bold')
        title = soup.find(class_='_1nuzB _1MOwX _1bCJz Mb7vH')
        return price.text, url


async def main():
    wb = load_workbook('ТОВАРЫ.xlsx')
    ws = wb.active
    async with aiohttp.ClientSession() as session:
        task = []
        task_yandex = [asyncio.create_task(yandex(link, session)) for link in urls_yandex]
        task.extend(task_yandex)
        result = await asyncio.gather(*task)

        clean = [(price.replace('\u2006', ''), url)for price, url in result]
        for row in ws.iter_rows(min_row=2, max_row=10, values_only=False):
            if row[4].value:
                for i in clean:
                    if row[4].value == i[1]:
                        row[6].value = i[0]


    wb.save("ТОВАРЫ.xlsx")
    print("Данные сохранены в файл yandex_market.xlsx")

asyncio.run(main())