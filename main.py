import asyncio
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
import aiohttp
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from aiohttp_socks import ChainProxyConnector
from selenium_stealth import stealth
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



urls_yandex = ['https://market.yandex.ru/card/vertikalnyy-pylesos-kt-5180-1-cherno-zheltyy/103282415721?do-waremd5=LlxS0QmFW5ZzzWUeZs4vqQ&sponsored=1&cpc=ab8ZlcHLAxdFtWaIbnhavN2zErYQ5cqKVPjFPBF68giViqkyzAdJ9B8GbZS_sH2EYYcDWQDk-iSVwSdR_By-aJZaunO6GmgyTiF3Kk2LWeyba4DlmAWbo1MJIGhpERKZw6oRvrqFcmRvVKiLTQAhczXC4wUgP20Cook6j8JRKl80OCSbqZviia05S0RZdh3aMMWU3icS_bqFXWezGG8fZT6V5ZpIcIu1tf2twJFJFKATVetfOTjXwLWKdW7JL_LyHonxB_WVmEkf4uddoPAHB_mlMP3EK26QBqD1JkYzqKOL5x31sbEfSqqps70KHh54PbsYguT94UUz8jXFh83Rk14opMEVmTuaV4hZZ1KahzW4gyH9G_cX0Rocrv95kt6JZk4AZFFzrNvGAgSxOrNZ9jafVUVYHE-pQd-4DlbUKbMvvVjCUwrkB8TLaT4aGye1FXq-QwRLHVPiHzNkyixbiPNmPyTa0uKij2cQwzhpbmF8xVwzmpr9k7D-TN_F1zJ4', 'https://market.yandex.ru/card/ruchnoy-vertikalnyy-pylesos-enchen-vacuum-cleaner-v1-chernyy--dopolnitelnyy-filtr-s-konteynerom--bez-meshka/102497561616?do-waremd5=0Xr8VJfDjf6jkyTi2Tc_Yw&cpc=nVYi6zlM6RF5mozZyH4Bd-8e2svxhOu6lvtIUz3oJ5Lid9DSzuh7ZsA68NwNlpDE3Rn2HuOJ98_bEYlzXXPyYn5jXt6PAw7OQRbLKD287oTxN8LthtPXV4iImv4Ieq_h9cQaLaH8PXlJPMvcpfikf3qCJkf9qOV9H0YHMHZ0pvEQXtl2VEJgb4C4uEiCmxhhiteGAikHpT5JViPzc5YYi1WVUcraaXsT1V1PeFYjExExuenutnfEPSay0BV2-RxGghLb8CLReHGHSFl5FN4LyxV-yQ_h5ICRUb7J4yLQlv9suGW6qmPkh7Ea-STveo0F2RVFMCo3ZrngGB62zV2MGZpgMYL-a8tKA_XXpl82Wn3kRKMNxGI-5SNEybS_d7VtbP9zw6RjsJDoUOMFaXleqUjyd9l1v6WpEe9dsBhhPRMmqrDzuxqJMVGt30ndBUvv',
               'https://market.yandex.ru/product--smartfon-apple-iphone-16-pro-128-gb-dual-nano-sim-esim-belyi-titan/357396943?sku=103295176768&offerid=g7fKxsGpxyM-Da4HekCFhg&cpc=mL7dD-DSd3RVXQFRlESQRLNCCmxAf1S38NM-yOxHGYuHotuur4Zd-dTSAUt1T6Ike1HB-QUGieg91uM-QyuydCINkRIS8wAeG30ZMl1JY_QgzLEnUYmy3Ntaywy4jTJfZ-Y9wyiBcvR3B60hc87PEpw0f7J9eI1qr7L_yfNHnmjdQSKeAT-2DnRM4sXCIhwZLQW0YFit9urt4j1DrHmB8vSGxkiOShOe-Qd1aWZE4Hgl0GxD5vUAGTQ4M-cxzShh&show-uid=17427374057339404522006003&uniqueId=1873398&lr=47']
urls_ozon = ['https://www.ozon.ru/product/pylesos-vertikalnyy-dlya-doma-xiaomi-enchen-vacuum-cleaner-v1-kompaktnyy-domashniy-ruchnoy-794790677/?__rr=1&at=Y7tjXrolJu3G9N80tjMGxXltY2wM79fxAl3RlhEX7OGj&keywords=%D1%80%D1%83%D1%87%D0%BD%D0%BE%D0%B9+%D0%BF%D1%8B%D0%BB%D0%B5%D1%81%D0%BE%D1%81']
urls_wb = ['https://www.wildberries.ru/catalog/123057290/detail.aspx']

async def yandex(url, session):
    async with session.get(url) as response:
        soup = BeautifulSoup(await response.text(), 'lxml')
        price = soup.find(class_='ds-text ds-text_weight_bold ds-text_color_price-term ds-text_typography_headline-3 ds-text_headline-3_tight ds-text_headline-3_bold')
        title = soup.find(class_='_1nuzB _1MOwX _1bCJz Mb7vH')
        print(f'Yandex {title.text} {price.text}')

'''async def ozon(url):
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--start-maximized')
    with webdriver.Chrome(options=options) as driver:
        stealth(driver,
                languages=["en-US", "en"],
                vendor="Google Inc.",
                platform="Win32",
                webgl_vendor="Intel Inc.",
                renderer="Intel Iris OpenGL Engine",
                fix_hairline=True,
                )

        driver.get(url)
        try:
            # Ожидание загрузки страницы
            WebDriverWait(driver, 30).until(
                EC.presence_of_element_located((By.CLASS_NAME, "l5y_28.yl3_28"))
            )
            soup = BeautifulSoup(driver.text(), 'lxml')
            price = soup.find(class_='l5y_28.yl3_28')
            print(f'Ozon {price.text}')
        except:
            print("Элемент не найден или страница не загрузилась")'''


'''async def wb(url):
    options = webdriver.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--start-maximized')
    with webdriver.Chrome(options=options) as driver:
        stealth(driver,
                languages=["en-US", "en"],
                vendor="Google Inc.",
                platform="Win32",
                webgl_vendor="Intel Inc.",
                renderer="Intel Iris OpenGL Engine",
                fix_hairline=True,
                )

        driver.get(url)
        try:
            # Ожидание загрузки страницы
            WebDriverWait(driver, 30).until(
                EC.presence_of_element_located((By.CLASS_NAME, "price-block__wallet-price"))
            )
            soup = BeautifulSoup(driver.page_source, 'lxml')
            price = soup.find(class_='price-block__wallet-price')
            print(f'Wb {price.text}')
        except:
            print("Элемент не найден или страница не загрузилась")'''

async def main():
    ua = UserAgent()
    fake_ua = {'user-agent': ua.random}
    connector = ChainProxyConnector.from_urls(
        [
            'http://fflywpfd:nteoj9ltfr2f@38.154.227.167:5868',
            'http://fflywpfd:nteoj9ltfr2f@38.153.152.244:9594'
        ]
    )
    async with aiohttp.ClientSession(headers=fake_ua) as session:
        task = []
        task_yandex = [asyncio.create_task(yandex(link, session)) for link in urls_yandex]
        task.extend(task_yandex)
        '''task_ozon = [asyncio.create_task(ozon(link)) for link in urls_ozon]
        task.extend(task_ozon)
        task_wb = [asyncio.create_task(wb(link)) for link in urls_wb]
        task.extend(task_wb)'''
        await asyncio.gather(*task)

asyncio.run(main())