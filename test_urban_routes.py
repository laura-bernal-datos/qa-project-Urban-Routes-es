import data
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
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

    def test_complete_taxi_order(self):
        self.driver.get(data.urban_routes_url)
        page = UrbanRoutesPage(self.driver)

        # 1. Configurar dirección
        page.set_route(data.address_from, data.address_to)

        # 2. Seleccionar ícono taxi
        page.select_taxi_icon()

        # 3. Pedir un taxi
        page.click_order_taxi()

        # 4. Seleccionar tarifa Comfort
        page.select_comfort_tariff()

        # 5. Ingresar número de teléfono
        page.enter_phone_number(data.phone_number)

        # 6. Ingresar código SMS
        code = retrieve_phone_code(self.driver)
        page.enter_phone_code(code)

        # 7. Agregar tarjeta de crédito
        page.add_card(data.card_number, data.card_code)

        # 8. Escribir mensaje para el conductor
        page.enter_message(data.message_for_driver)

        # 9. Activar manta y pañuelos
        page.select_blanket_and_tissues()

        # 10. Agregar 2 helados
        page.add_icecream(2)

        # 11. Reservar y esperar modal de búsqueda
        page.click_reserve_and_wait_modal()

        assert "Buscar" in self.driver.page_source

    @classmethod
    def teardown_class(cls):
        time.sleep(30)
        cls.driver.quit()