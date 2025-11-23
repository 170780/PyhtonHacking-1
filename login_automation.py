from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver import FirefoxOptions
from selenium.webdriver import Firefox
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait




def has_valid_credentials_github():
    """Realiza login en github de manera automatica con selenium"""

    # Incializamos el driver de Firefox
    service = Service(GeckoDriverManager().install())
    options = FirefoxOptions()
    driver = Firefox(service=service, options=options)

    # Obtenemos la pagina de login de Github
    driver.get("https://github.com/login")

    # Usuario y Password de prueba
    usuario = "testuser"
    password = "testpassword"

    # Buscamos los campos login y password
    driver.find_element(By.ID, "login_field").send_keys(usuario) 
    driver.find_element(By.ID, "password").send_keys(password) 

    # Comprobamos si el login ha sifo exitoso
    WebDriverWait(driver=driver, timeout=10).until(
        lambda x: x.execute_script("return document.readyState == 'complete'")
    )
    

    err_msg = "Incorrect username or password"

    errors = driver.find_elements(By.CLASS_NAME, "js.flash-alert")

    if any(err_msg in e.text for e in errors):
        print("[!] El login no ha tenido exito.")
        driver.close()
        return  False
    else:
        print("[+] El login ha tenido exito")
        driver.close()
        return True
    
print(f"Resultado del login: {has_valid_credentials_github()}")