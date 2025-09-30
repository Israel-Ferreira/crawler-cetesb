from selenium import webdriver
from selenium.webdriver.common.by import By

import os

import json

import time
from datetime import datetime

from services.minio_service import MinioService


URL_MAPA_CETESB = "https://arcgis.cetesb.sp.gov.br/portal/apps/experiencebuilder/experience/?id=bdd0cbd4bf094df9a000bf663254c21f&page=Classificação-Atual"


def get_classificacao_praias():
    firefox_options = webdriver.FirefoxOptions()
    firefox_options.add_argument("--headless")


    with webdriver.Firefox(options=firefox_options) as driver:

        driver.get(URL_MAPA_CETESB)


        time.sleep(15)

        iframe_disgraca =  driver.find_element(By.ID, "ifrSandbox")

        driver.switch_to.frame(iframe_disgraca)

        div_elem =  driver.find_elements(By.CSS_SELECTOR, "div.feature-list-item > .list-item-content:nth-child(n+2)")
        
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
    minio_host =  os.getenv("MINIO_HOST")
    minio_access_key = os.getenv("MINIO_ACCESS_KEY")
    minio_secret_key =  os.getenv("MINIO_SECRET_KEY")


    nome_arquivo = f"praias_{datetime.now().date()}.json"
    path =  f"temp/{nome_arquivo}"


    if not os.path.exists("temp"):
        os.mkdir("temp")


    classificacoes = get_classificacao_praias()

    with open(path, "w", encoding="utf-8") as file:
        json.dump(classificacoes, file, ensure_ascii=False)


    minio =  MinioService(minio_host, minio_access_key, minio_secret_key, "cetesb-balneabilidade-raw")

    minio.upload_file(nome_arquivo, path)




    
