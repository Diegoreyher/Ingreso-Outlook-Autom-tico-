import time
import re
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Configuración de Selenium
driver_path = r'C:\Users\dreynosoh\OneDrive - Truper, S.A. de C.V\Escritorio\Análisis MeLi\ChromeDriver1\chromedriver.exe'
options = Options()
options.add_argument("--start-maximized")

service = Service(driver_path)
driver = webdriver.Chrome(service=service, options=options)

# Abre Outlook Web
driver.get("https://outlook.office.com/mail/")
time.sleep(random.uniform(3, 4))
email_input = driver.find_element(By.CSS_SELECTOR, 'input[name="loginfmt"]')
email_input.clear()
email_input.send_keys('@correo.com')

next_button = driver.find_element(By.CSS_SELECTOR,'input[id="idSIButton9"]')
next_button.click()
time.sleep(random.uniform(2,3))

password = driver.find_element(By.CSS_SELECTOR,'input[name="passwd"]')
password.clear()
password.send_keys('******')
time.sleep(random.uniform(2,4))
next_button2 = driver.find_element(By.CSS_SELECTOR,'input[id="idSIButton9"]')
next_button2.click()
next_button3 = driver.find_element(By.CSS_SELECTOR,'input[id="idBtn_Back"]')
next_button3.click()




# Esperar que cargue todo
time.sleep(3)

# Buscar correo de Mercado Libre con "código de seguridad"
emails = driver.find_elements(By.CSS_SELECTOR, 'div[aria-label*="Mercado Libre"]')
for email in emails:
    label = email.get_attribute("aria-label")
    if "código de seguridad" in label.lower():
        email.click()
        print("📩 Abriendo correo...")
        break

# Esperar que cargue el cuerpo del mensaje
time.sleep(6)


try:
    # Extraer texto del cuerpo del correo
    body = driver.find_element(By.CSS_SELECTOR, 'div[role="document"]').text

    # Buscar el número de 6 dígitos después del texto específico
    match = re.search(r'¡No compartas este código!\s*\n?(\d{6})', body)
    if match:
        codigo = match.group(1)
        print(f"✅ Código extraído: {codigo}")
    else:
        print("⚠️ No se encontró el código de 6 dígitos después de '¡No compartas este código!'.")
except Exception as e:
    print(f"❌ Error al extraer: {e}")
