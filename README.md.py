#AUTOMATIZACIÓN DE PRUEBAS DE LA APLICACIÓN WEB
#qa-project-Urban-Routes-es

#Descripción del proyecto
#Este proyecto contiene pruebas automatizadas para la aplicación web Urban Routes, una plataforma de solicitud de taxis.
#Las pruebas cubren el flujo completo de pedido de un taxi, desde la configuración de la dirección hasta la aparición del
#modal de búsqueda de conductor.

#Tecnologías y técnicas utilizadas
#Python 3.12 — lenguaje de programación principal
#Selenium WebDriver — automatización del navegador web
#Pytest — framework de ejecución de pruebas
#WebDriver Manager — gestión automática del driver de Chrome
#Page Object Model (POM) — patrón de diseño que separa los localizadores y métodos de la página de la lógica de las pruebas
#WebDriverWait / Expected Conditions — esperas explícitas para sincronización con el DOM
#Google Chrome — navegador utilizado para la ejecución de las pruebas

#Estructura del proyecto
#qa-project-Urban-Routes-es/
#├── data.py                  # Datos de prueba (URL, direcciones, teléfono, tarjeta)
#├── helpers.py               # Función para obtener el código de confirmación SMS
#├── urban_routes_page.py     # Clase UrbanRoutesPage: localizadores y métodos (POM)
#├── test_urban_routes.py     # Clase TestUrbanRoutes: casos de prueba
#└── README.md                # Documentación del proyecto

#Casos de prueba
#El test test_complete_taxi_order cubre las siguientes acciones en orden:
#Configurar la dirección de origen y destino
#Seleccionar el ícono de taxi
#Hacer clic en el botón "Pedir un taxi"
#Seleccionar la tarifa Comfort
#Ingresar el número de teléfono y confirmar el código SMS
#Agregar una tarjeta de crédito como método de pago
#Escribir un mensaje para el conductor
#Activar la opción de manta y pañuelos
#Agregar 2 helados
#Verificar que aparece el modal de búsqueda de taxi

#Instrucciones para ejecutar las pruebas
#1. Requisitos previos
#Asegúrate de tener instalado:
#Python 3.12 o superior
#Google Chrome (versión actualizada)

#2. Instalar dependencias
#Ejecuta el siguiente comando en la terminal dentro del directorio del proyecto:
#bashpip install selenium pytest webdriver-manager

#3. Actualizar la URL del servidor
#Antes de correr las pruebas, abre el archivo data.py y actualiza la URL con la dirección activa del servidor:
#pythonurban_routes_url = 'https://<tu-url-activa>.containerhub.tripleten-services.com/?lng=es'

#4. Ejecutar las pruebas
#Desde la terminal en el directorio raíz del proyecto:
#bashpytest test_urban_routes.py -v
#O directamente desde PyCharm haciendo clic derecho sobre el archivo test_urban_routes.py y seleccionando Run 'pytest in test_urban_routes.py'.

#5. Resultado esperado
#Si todo funciona correctamente verás:
#PASSED test_urban_routes.py::TestUrbanRoutes::test_complete_taxi_order