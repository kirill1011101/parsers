from django.shortcuts import render
from playwright.sync_api import sync_playwright
from parser.models import Product


def index(request):
    if request.method == "POST":
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            link = request.POST.get("url_from_user")

            page.goto(f'{link}')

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
            
            specifications_block = page.locator("//div[contains(@class,'br-pr-chr-item')]")
            specifications = {}
            for s in specifications_block.all():
                data = [' '.join(t.strip().replace('\xa0', ' ').split()) for t in s.locator("span").all_text_contents()]
                for i in range(0, len(data), 2):
                    specifications[data[i]] = data[i + 1]
            full_product_name = page.locator("//h1[contains(@class,'desktop-only-title')]").all_text_contents()
            color = specifications.get("Колір")
            storage_capacity = specifications.get("Вбудована пам'ять")
            manufacturer = specifications.get("Виробник")
            product_photos = [loc.get_attribute("src") for loc in page.locator("//img[contains(@class,'br-main-img')]").all()] #[img.get('src') for img in page.locator("//h1[contains(@class,'img.br-main-img')]").() if img.get('src')]
            product_code = page.locator("//div[contains(@class,'product-code-num')]").all_text_contents()
            price = page.locator("//div[contains(@class,'main-price-block')]").locator("//div[contains(@class,'price-wrapper')]").all_text_contents()
            number_of_reviews = page.locator("//div[contains(@class,'main-comments-block')]").locator("//a[contains(@class,'reviews-count')]").all_text_contents()
            screen_diagonal = specifications.get("Діагональ екрану")
            display_resolution = specifications.get("Роздільна здатність екрану")
            
            product_info['full_product_name'] = full_product_name[0].strip()
            product_info['color'] = color
            product_info['storage_capacity'] = storage_capacity.replace("Gb", "").strip()
            product_info['manufacturer'] = manufacturer
            product_info['regular_price'] = price[0].replace(" ", "").replace("₴", "").strip()
            if len(price)==2:
                product_info['promotional_price'] = price[1].replace(" ", "").replace("₴", "").strip()
            product_info['product_photos'] = product_photos
            product_info['product_code'] = product_code[0].replace("Код товару:", "").strip()
            product_info['number_of_reviews'] = number_of_reviews[0].replace('відгуків', '').strip()
            product_info['screen_diagonal'] = screen_diagonal.strip('"')
            product_info['display_resolution'] = display_resolution
            product_info['product_specifications'] = specifications


            # print([p.strip() for p in price])

            print(full_product_name[0].strip())
            print(color)
            print(storage_capacity)
            print(manufacturer)
            if len(price)==2:
                print(price[0].replace(" ", "").replace("₴", "").strip(), price[1].replace(" ", "").replace("₴", "").strip())
            else:
                print(price[0].replace(" ", "").replace("₴", "").strip())
            print(product_photos)
            print(product_code[0].replace("Код товару:", "").strip())
            print(number_of_reviews[0].replace('відгуків', '').strip())
            print(screen_diagonal)
            print(display_resolution)
            print(specifications)


            for key, value in product_info.items():
                print(f"{key}: {value}")
   
            browser.close()
        product = Product(**product_info)
        product.save()

    
    return render(request, "playwrightparser/index.html")
