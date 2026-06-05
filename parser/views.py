from django.shortcuts import render
import requests
from bs4 import BeautifulSoup

from parser.models import Product



def index(request):
    if request.method == "POST":
        link = request.POST.get("url_from_user")
        if link is not None and len(link) > 0:
            headers = {'User-Agent': 'Mozilla/5.0'}
            r = requests.get(link, headers=headers)
            soup = BeautifulSoup(r.text, 'html.parser')
            ptext = soup.find('h1')

            result = {}

            # всі блоки характеристик
            for block in soup.select("div.br-pr-chr-item"):
                # всі рядки всередині блоку
                rows = block.select("div > div")
                
                for row in rows:
                    spans = row.find_all("span")
                    if len(spans) < 2:
                        continue
                    
                    key = " ".join(spans[0].get_text(strip=True).split())
                    
                    # беремо весь текст, включно з <a>
                    value = " ".join(spans[1].get_text(" ", strip=True).split())
                    
                    result[key] = value
            # print(result)
    

            arr = ['Колір', "Вбудована пам'ять", 'Виробник', 'Артикул', 'Діагональ екрану', 'Роздільна здатність екрану']   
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
             
            full_product_name = ptext.text.strip()
            prom_price= soup.select('span.red-price')
            number_of_reviews_block= soup.select('.reviews-count')
            number_of_reviews = number_of_reviews_block[0]
            regular_price = soup.select('div.price-wrapper')
            product_code = soup.select('div.product-code-num')
            

            product_info['full_product_name'] = full_product_name
            product_info['color'] = result.get(arr[0])
            product_info['storage_capacity']= result.get(arr[1]).replace('Gb', '')
            product_info['manufacturer'] = result.get(arr[2])
            product_info['regular_price'] = regular_price[0].text.replace('₴', '').replace(" ", '').strip()
            if len(prom_price) != 0: 
                product_info['promotional_price'] = prom_price[0].text.replace(" ", "").strip()
            product_info['product_photos']= [img.get('src') for img in soup.select("img.br-main-img") if img.get('src')]
            
            product_info['product_code'] = product_code[0].text.replace('Код товару:', "").strip()
            # print(product_info['product_code'])
            if len(number_of_reviews) != 0: 
                product_info['number_of_reviews'] = number_of_reviews.text.replace('відгуків', '').strip()
            else:
                product_info['number_of_reviews'] = 0
            product_info['screen_diagonal'] = result.get(arr[4]).strip('"')
            product_info['display_resolution'] = result.get(arr[5])
            product_info['product_specifications'] = result

            product = Product(**product_info)
            product.save()
            
            

            for key, value in product_info.items():
                print(f"{key}: {value}")
  

            return render(request, 'parser/index.html', {'text': ptext.text})
 
    return render(request, 'parser/index.html', {'text': ''})
    
    
