from io import BytesIO

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import quote
from PIL import Image

characters = []
sell = []
keep = []


def get_mudae_image(character_name):
    options = webdriver.FirefoxOptions()
    options.add_argument("-headless")
    options.set_preference("permissions.default.image", 2)

    driver = webdriver.Firefox(options=options)

    try:
        name = quote(character_name, safe="")
        url = f"https://mudae.net/character/{name}"

        driver.get(url)

        images = driver.find_elements(
            By.CSS_SELECTOR,
            'img[src*="/uploads/"]'
        )

        if images:
            return images[0].get_attribute("src")

        return None

    finally:
        driver.quit()

def display(name):
    response = requests.get(get_mudae_image(name))
    response.raise_for_status()

    img = Image.open(BytesIO(response.content)).convert("RGB").resize((45, 70))

    for y in range(0, img.height, 2):
        for x in range(img.width):
            r1, g1, b1 = img.getpixel((x, y))
            r2, g2, b2 = img.getpixel((x, y + 1))

            print(
                f"\033[38;2;{r1};{g1};{b1}m"
                f"\033[48;2;{r2};{g2};{b2}m▀",
                end=""
            )

        print("\033[0m")


if __name__ == "__main__":
    print("Give character names, seperated by line. End with empty line")
    x = input()
    while x:
        characters.append(x)
        x = input()

    for character in characters:
        print('Loading...')
        display(character)
        print(character)

        action = input()
        while 's' == action.lower() or action.lower() == 'k':
            if 'k' == input("Keep(k) or sell(s): ").lower():
                keep.append(character)
            else:
                sell.append(character)

    print('\n\n'
          '$note', '$'.join(sell), '$sell',
          '\n$note', '$'.join(keep), 'keep\n')


