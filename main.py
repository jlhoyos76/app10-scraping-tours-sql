import requests
import selectorlib


URL = "https://programmer100.pythonanywhere.com/tours/"

def scrape(url):
    """ Scrape: "Extraer información de páginas web de forma automática" la página fuente de la URL"""
    response = requests.get(url).text
    source = response.text
    return source


if __name__ == "__main__":
    print(scrape(URL))