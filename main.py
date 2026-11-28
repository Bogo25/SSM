from io import BytesIO

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import quote
from PIL import Image

characters = []
sell = []
keep = []
driver = ''

def create_driver(browser):
    if browser.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("-headless")
        options.set_preference("permissions.default.image", 2)

        return webdriver.Firefox(options=options)

    elif browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--blink-settings=imagesEnabled=false")

        return webdriver.Chrome(options=options)

    else:
        raise ValueError("Unsupported browser. Use firefox or chrome.")

def get_mudae_image(character_name):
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
        pass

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

    return False


if __name__ == "__main__":
    driver = input('Is Chrome (1) or Firefox (2) installed? ')
    if driver == "1":
        driver = create_driver('Chrome')
    else:
        driver = create_driver('Firefox')

    print("\nGive character names, seperated by line. End with empty line")
    character = input()
    while character:
        characters.append(character)
        character = input()

    try:
        for character in characters:
            print('Loading...')
            try:
                display(character.replace('(', '{').replace(')', '}'))
            except requests.exceptions.MissingSchema as e:
                print(e, 'Or most probably the character is rated 18+', sep='\n')

            print(character)

            action = ''
            while True:
                if 'k' == action:
                    keep.append(character)
                    break
                elif 's' == action:
                    sell.append(character)
                    break

                action = input("Keep (k) or sell (s): ").lower()

        print('\n\n'
              '$note', '$'.join(sell), '$sell',
              '\n\n$note', '$'.join(keep), '$keep\n')
    finally:
        driver.quit()
