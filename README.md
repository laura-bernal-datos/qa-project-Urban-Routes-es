# Automatización de pruebas: Urban Routes

Pruebas automatizadas de la aplicación web **Urban Routes**, una plataforma para pedir taxis. Proyecto del sprint 9 del bootcamp de QA Engineer de TripleTen.

Las pruebas recorren el flujo completo de pedido de un taxi, desde escribir las direcciones hasta que aparece la ventana de búsqueda de conductor.

## Tecnologías y técnicas

- **Python 3.12**
- **Selenium WebDriver** para automatizar el navegador
- **Pytest** para ejecutar las pruebas
- **WebDriver Manager** para gestionar el driver de Chrome
- **Page Object Model (POM):** los localizadores y métodos de la página están separados de la lógica de las pruebas
- **Esperas explícitas** (`WebDriverWait` y `expected_conditions`) para sincronizar con la página
- **Google Chrome**

## Estructura

```
qa-project-Urban-Routes-es/
├── data.py                 # Datos de prueba (URL, direcciones, teléfono, tarjeta, mensaje)
├── helpers.py              # Obtiene el código de confirmación SMS
├── urban_routes_page.py    # Clase UrbanRoutesPage: localizadores y métodos (POM)
├── test_urban_routes.py    # Clase TestUrbanRoutes: casos de prueba
└── README.md
```

## Casos de prueba

| Prueba | Qué verifica |
| --- | --- |
| `test_set_route` | Se configuran la dirección de origen y la de destino |
| `test_select_comfort_tariff` | Se selecciona la tarifa Comfort |
| `test_enter_phone_number` | Se ingresa el número de teléfono (con confirmación por código SMS) |
| `test_add_card` | Se agrega una tarjeta y el método de pago deja de ser "Efectivo" |
| `test_card_code_confirmed` | Tras confirmar el código de la tarjeta, la ventana "Agregar tarjeta" se cierra |
| `test_enter_message` | Se escribe un mensaje para el conductor |
| `test_select_blanket_and_tissues` | Se activa la opción de manta y pañuelos |
| `test_add_icecream` | Se agregan 2 helados |
| `test_search_modal_appears` | Aparece la ventana de búsqueda de taxi |

Los datos de teléfono y tarjeta son de prueba, del entorno del bootcamp.

## Cómo ejecutarlas

1. Instala Python 3.12 o superior y Google Chrome.
2. Instala las dependencias:
   ```bash
   pip install selenium pytest webdriver-manager
   ```
3. En `data.py`, cambia `urban_routes_url` por la dirección activa del servidor de pruebas.
4. Ejecuta desde la carpeta del proyecto:
   ```bash
   pytest test_urban_routes.py -v
   ```
   O en PyCharm: clic derecho sobre `test_urban_routes.py` → *Run 'pytest in test_urban_routes.py'*.

---
**Laura Stefania Bernal Castillo** · [Portafolio](https://laura-bernal-datos.github.io) · [LinkedIn](https://www.linkedin.com/in/laura-bernal-se/)
