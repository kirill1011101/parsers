from django.shortcuts import render
from selenium import webdriver
from selenium.webdriver.common.by import By

def index(request):
    if request.method == "POST":
        driver = webdriver.Chrome()
        driver.get("https://brain.com.ua/ukr/Mobilniy_telefon_Samsung_Galaxy_A07_4_128Gb_Black_SM-A075FZKGSEK-p1267688.html")


        product_info={'full_product_name': None,
                          'color': None,
                          'storage_capacity': None,
                          'manufacturer': None,
                          'regular_price': None,
                          'promotional_price': None,
                          'product_photos': None,
                          'product_code': None,
                          'number_of_reviews': None,
                          'screen_diagonal': None,
                          'display_resolution': None,
                          'product_specifications': None,}
        

        specifications_block_find = driver.find_element(By.XPATH, "//*[text()='Всі характеристики']").click()
        specifications_block = driver.find_element(By.CLASS_NAME, "br-characteristics-wrapper").find_element(By.CLASS_NAME, "br-pr-scroll").find_elements(By.TAG_NAME, "span")
        specifications = {}
        for s in specifications_block:
            print(s.text)
        for i in range(0, len(specifications_block), 2):
            key = specifications_block[i].text
            value = specifications_block[i + 1].text
            specifications[key] = value
            print(key, "->", value)
        print(specifications)


        
        full_product_name = driver.find_element(By.TAG_NAME, "h1")
        color = specifications.get("Колір")
        storage_capacity = specifications.get("Вбудована пам'ять")
        manufacturer = specifications.get("Виробник")
        # regular_price = driver.find_element()
        # promotional_price = driver.find_element()
        # product_photos = driver.find_element()
        # product_code = driver.find_element()
        # number_of_reviews = driver.find_element()
        # screen_diagonal = driver.find_element()
        # display_resolution = driver.find_element()
        # product_specifications = driver.find_element()
        
        
        
        print(full_product_name.text)
        # print(specifications.text)
        
        
        driver.quit()
    return render(request, 'seleniumparser/index.html')