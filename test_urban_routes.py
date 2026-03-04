import data
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from urban_routes_page import UrbanRoutesPage
from helpers import retrieve_phone_code


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        cls.driver.maximize_window()

    # ========================
    # MÉTODOS DE APOYO
    # Cada prueba necesita llegar hasta cierto punto del flujo.
    # Estos métodos evitan repetir código en cada test.
    # ========================

    def go_to_app(self):
        """Abre la aplicación."""
        self.driver.get(data.urban_routes_url)

    def setup_route(self):
        """Configura dirección, selecciona ícono taxi y hace clic en Pedir un taxi."""
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)
        page.select_taxi_icon()
        page.click_order_taxi()
        return page

    def setup_comfort(self):
        """Llega hasta la selección de tarifa Comfort."""
        page = self.setup_route()
        page.select_comfort_tariff()
        return page

    def setup_phone(self):
        """Llega hasta el teléfono confirmado."""
        page = self.setup_comfort()
        page.enter_phone_number(data.phone_number)
        code = retrieve_phone_code(self.driver)
        page.enter_phone_code(code)
        return page

    def setup_card(self):
        """Llega hasta la tarjeta agregada."""
        page = self.setup_phone()
        page.add_card(data.card_number, data.card_code)
        return page

    def setup_message(self):
        """Llega hasta el mensaje escrito."""
        page = self.setup_card()
        page.enter_message(data.message_for_driver)
        return page

    def setup_blanket(self):
        """Llega hasta manta y pañuelos activados."""
        page = self.setup_message()
        page.select_blanket_and_tissues()
        return page

    def setup_icecream(self):
        """Llega hasta 2 helados agregados."""
        page = self.setup_blanket()
        page.add_icecream(2)
        return page

    # ========================
    # 9 PRUEBAS INDEPENDIENTES
    # ========================

    # 1️⃣ Configuración de la dirección
    def test_set_route(self):
        self.go_to_app()
        page = UrbanRoutesPage(self.driver)
        page.set_route(data.address_from, data.address_to)

        from_value = self.driver.find_element(By.ID, "from").get_property("value")
        to_value = self.driver.find_element(By.ID, "to").get_property("value")

        assert from_value == data.address_from
        assert to_value == data.address_to

    # 2️⃣ Selección de la tarifa Comfort
    def test_select_comfort_tariff(self):
        self.go_to_app()
        self.setup_route()
        page = UrbanRoutesPage(self.driver)
        page.select_comfort_tariff()

        active_tariff = self.driver.find_element(
            By.XPATH, "//div[@class='tcard-title' and text()='Comfort']"
        )
        assert active_tariff.is_displayed()

    # 3️⃣ Ingreso del número de teléfono
    def test_enter_phone_number(self):
        self.go_to_app()
        page = self.setup_comfort()
        page.enter_phone_number(data.phone_number)

        phone_value = self.driver.find_element(By.ID, "phone").get_property("value")
        assert phone_value == data.phone_number

    # 4️⃣ Agregar tarjeta de crédito
    def test_add_card(self):
        self.go_to_app()
        page = self.setup_phone()
        page.add_card(data.card_number, data.card_code)

        payment_text = self.driver.find_element(By.CLASS_NAME, "pp-value-text").text
        assert payment_text != "Efectivo"

    # 5️⃣ Confirmación del código de la tarjeta
    def test_card_code_confirmed(self):
        self.go_to_app()
        page = self.setup_phone()
        page.add_card(data.card_number, data.card_code)

        # Verificar que el modal de agregar tarjeta se cerró correctamente
        modals = self.driver.find_elements(
            By.XPATH, "//div[@class='head' and text()='Agregar tarjeta']"
        )
        assert len(modals) == 0 or not modals[0].is_displayed()

    # 6️⃣ Envío de mensaje al conductor
    def test_enter_message(self):
        self.go_to_app()
        page = self.setup_card()
        page.enter_message(data.message_for_driver)

        message_value = self.driver.find_element(By.ID, "comment").get_property("value")
        assert message_value == data.message_for_driver

    # 7️⃣ Solicitud de manta y pañuelos
    def test_select_blanket_and_tissues(self):
        self.go_to_app()
        page = self.setup_message()
        page.select_blanket_and_tissues()

        blanket_input = self.driver.find_element(
            By.XPATH,
            "//div[text()='Manta y pañuelos']/following-sibling::div//input[@class='switch-input']"
        )
        assert blanket_input.is_selected()

    # 8️⃣ Pedido de 2 helados
    def test_add_icecream(self):
        self.go_to_app()
        page = self.setup_blanket()
        page.add_icecream(2)

        counter_value = self.driver.find_element(
            By.XPATH, "(//div[@class='counter-value'])[1]"
        ).text
        assert counter_value == "2"

    # 9️⃣ Aparición del modal para buscar un taxi
    def test_search_modal_appears(self):
        self.go_to_app()
        page = self.setup_icecream()
        page.click_reserve_and_wait_modal()

        modal = self.driver.find_element(
            By.XPATH, "//div[contains(text(),'Buscar')]"
        )
        assert modal.is_displayed()

    @classmethod
    def teardown_class(cls):
        time.sleep(3)
        cls.driver.quit()
























