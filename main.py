import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://trendyol.com/")
driver.maximize_window()
input_eleman_by_name=driver.find_element(By.CLASS_NAME, "modal-section-close")
input_eleman_by_name.click()

input_searchbar=driver.find_element(By.CLASS_NAME, "vQI670rJ")
input_searchbar.send_keys("Iphone 13")

time.sleep(2)

input_searchbar.send_keys(Keys.ENTER)

wait = WebDriverWait(driver, 12)

wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.p-card-wrppr")))


cards = driver.find_elements(By.CSS_SELECTOR, "div.p-card-wrppr")

items = []
for i, card in enumerate(cards, 1):
    try:
        # İSİM (senin verdiğin sınıf öncelikli)
        title = ""
        try:
            title = card.find_element(By.CSS_SELECTOR, ".prdct-desc-cntnr-ttl-w").text.strip()
        except:
            # Bazı kartlarda isim farklı bir yapıda olabilir, yedek:
            try:
                title = card.find_element(By.CSS_SELECTOR, ".prdct-desc-cntnr .prdct-desc-cntnr-ttl").text.strip()
            except:
                title = ""

        # FİYAT (senin verdiğin sınıf)
        price = ""
        try:
            price = card.find_element(By.CSS_SELECTOR, ".price-information-container").text.strip()
        except:
            # Yedek: içinde 'price' geçen başka wrapper'lar
            try:
                price = card.find_element(By.CSS_SELECTOR, "[class*='price']").text.strip()
            except:
                price = ""

        if title:
            items.append({"title": title, "price": price})

        # Konsola ilk 5 tane göster, fazla uzamasın
        if i <= 5:
            print(f"{i}. {title} | {price}")

    except Exception as e:
        # Kart özelinde hata olursa atla
        continue

print("Toplanan ürün sayısı:", len(items))

df = pd.DataFrame(items)
df.to_excel("trendyol_iphone13.xlsx", index=False)
print("Excel yazıldı: trendyol_iphone13.xlsx")

input("Kapatmak için Enter’a bas...")
driver.quit()
