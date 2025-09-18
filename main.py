from selenium import webdriver
from selenium.webdriver.common.by import By

import time


URL_MAPA_SABESP = "https://arcgis.cetesb.sp.gov.br/portal/apps/experiencebuilder/experience/?id=bdd0cbd4bf094df9a000bf663254c21f&page=Classificação-Atual"


def get_classificacao_praias():
    firefox_options = webdriver.FirefoxOptions()
    firefox_options.add_argument("--headless")


    with webdriver.Firefox(options=firefox_options) as driver:

        driver.get(URL_MAPA_SABESP)


        time.sleep(15)

        iframe_disgraca =  driver.find_element(By.ID, "ifrSandbox")

        driver.switch_to.frame(iframe_disgraca)

        div_elem =  driver.find_elements(By.CSS_SELECTOR, "div.feature-list-item > .list-item-content:nth-child(n+2)")

        print(len(div_elem))

        praias_classificacao = []

        for elem in div_elem:
            praia = elem.find_element(By.CSS_SELECTOR,"p:nth-child(1)>strong").text.strip()
            municipio =  elem.find_element(By.CSS_SELECTOR,"p:nth-child(2)>strong").text.strip()
            classificacao = elem.find_element(By.CSS_SELECTOR,"p:nth-child(3)>span>strong").text.strip()


            praias_classificacao.append({
                "praia": praia,
                "municipio": municipio,
                "classificacao": classificacao
            })


        return praias_classificacao
        





    # driver.close()




if __name__ == "__main__":
    classificacoes = get_classificacao_praias()

    for classificacao in classificacoes:
        print(classificacao)