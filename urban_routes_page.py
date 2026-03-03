from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UrbanRoutesPage:

    # ========================
    # LOCALIZADORES
    # ========================

    # Dirección
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    # Ícono taxi
    taxi_icon = (By.XPATH, "//div[contains(@class,'type')]//img[contains(@src,'taxi')]")

    # Botón pedir un taxi
    order_taxi_button = (By.XPATH, "//button[contains(text(),'Pedir un taxi')]")

    # Tarifa Comfort
    comfort_tariff = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']")

    # Teléfono
    phone_button = (By.CLASS_NAME, "np-button")
    phone_field = (By.ID, "phone")
    phone_next_button = (By.XPATH, "//button[contains(text(),'Siguiente')]")
    phone_code_field = (By.ID, "code")
    phone_confirm_button = (By.XPATH, "//button[contains(text(),'Confirmar')]")

    # Método de pago
    payment_button = (By.CLASS_NAME, "pp-button")
    add_card_title = (By.XPATH, "//div[@class='pp-title' and text()='Agregar tarjeta']")
    card_number_field = (By.ID, "number")
    card_code_field = (By.CSS_SELECTOR, "input.card-input#code")
    add_card_button = (By.XPATH, "//button[contains(text(),'Agregar') and not(contains(text(),'tarjeta'))]")
    close_modal_button = (By.CSS_SELECTOR, "button.close-button.section-close")

    # Mensaje conductor
    message_field = (By.ID, "comment")

    # Manta y pañuelos
    blanket_slider = (By.XPATH, "//div[text()='Manta y pañuelos']/following-sibling::div//span[@class='slider round']")

    # Helados
    icecream_plus_button = (By.XPATH, "(//div[@class='counter-plus'])[1]")

    # Botón reservar y modal búsqueda
    reserve_button = (By.CLASS_NAME, "smart-button")
    search_modal = (By.XPATH, "//div[contains(text(),'Buscar')]")

    # ========================
    # CONSTRUCTOR
    # ========================

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ========================
    # MÉTODOS
    # ========================

    # 1️⃣ Configurar dirección
    def set_route(self, address_from, address_to):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(address_from)
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(address_to)

    # 2️⃣ Seleccionar ícono taxi
    def select_taxi_icon(self):
        self.wait.until(
            EC.element_to_be_clickable(self.taxi_icon)
        ).click()

    # 3️⃣ Pedir un taxi
    def click_order_taxi(self):
        self.wait.until(
            EC.element_to_be_clickable(self.order_taxi_button)
        ).click()

    # 4️⃣ Seleccionar tarifa Comfort
    def select_comfort_tariff(self):
        self.wait.until(
            EC.element_to_be_clickable(self.comfort_tariff)
        ).click()

    # 5️⃣ Ingresar número de teléfono
    def enter_phone_number(self, phone_number):
        self.wait.until(
            EC.element_to_be_clickable(self.phone_button)
        ).click()
        self.wait.until(
            EC.visibility_of_element_located(self.phone_field)
        ).send_keys(phone_number)
        self.wait.until(
            EC.element_to_be_clickable(self.phone_next_button)
        ).click()

    # 6️⃣ Ingresar código SMS
    def enter_phone_code(self, code):
        self.wait.until(
            EC.visibility_of_element_located(self.phone_code_field)
        ).send_keys(code)
        self.wait.until(
            EC.element_to_be_clickable(self.phone_confirm_button)
        ).click()

    # 7️⃣ Agregar tarjeta de crédito
    def add_card(self, number, code):
        self.wait.until(
            EC.element_to_be_clickable(self.payment_button)
        ).click()
        self.wait.until(
            EC.element_to_be_clickable(self.add_card_title)
        ).click()
        self.wait.until(
            EC.visibility_of_element_located(self.card_number_field)
        ).send_keys(number)
        cvv = self.wait.until(
            EC.visibility_of_element_located(self.card_code_field)
        )
        cvv.send_keys(code)
        cvv.send_keys(Keys.TAB)
        self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        ).click()
        # Cerrar modal con JavaScript (el botón está oculto tras agregar)
        close_buttons = self.driver.find_elements(*self.close_modal_button)
        self.driver.execute_script("arguments[0].click();", close_buttons[-1])

    # 8️⃣ Escribir mensaje para el conductor
    def enter_message(self, message):
        self.wait.until(
            EC.visibility_of_element_located(self.message_field)
        ).send_keys(message)

    # 9️⃣ Activar manta y pañuelos
    def select_blanket_and_tissues(self):
        self.wait.until(
            EC.element_to_be_clickable(self.blanket_slider)
        ).click()

    # 🔟 Agregar helados
    def add_icecream(self, quantity):
        for _ in range(quantity):
            self.wait.until(
                EC.element_to_be_clickable(self.icecream_plus_button)
            ).click()

    # 1️⃣1️⃣ Reservar y esperar modal de búsqueda
    def click_reserve_and_wait_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.reserve_button)
        ).click()
        self.wait.until(
            EC.visibility_of_element_located(self.search_modal)
        )