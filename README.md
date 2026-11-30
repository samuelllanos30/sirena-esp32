# 🚨 Alerta Vecinal Inteligente — Sistema IoT de Sirena Comunitaria

Sistema integral de alerta temprana comunitaria compuesto por una **interfaz gráfica de monitoreo en Python (Flet)** bajo Programación Orientada a Objetos (POO) y un **nodo físico simulado en Wokwi (ESP32)** comunicado mediante protocolo **MQTT**.

---

## 1. Arquitectura de la Interfaz

```mermaid
flowchart LR
    A[EstadoSistema\nmodelo/estado.py] -->|Lee diccionario de estado| B[Encabezado\ncomponentes/encabezado.py]
    A -->|Actualiza lecturas\ncada 2 segundos| C[Vistas Modulares\nvistas/*.py]
    B -->|Banner de estado,\nselector de sector\ny botón silenciar| D[Orquestador Principal\ninterfaz/main.py]
    C -->|Sensores, Actuadores,\nConfiguración e Historial| D
```

* **Separación estricta entre modelo y vistas:** Las vistas (`vista_sensores.py`, `vista_actuadores.py`, `vista_config.py`, `vista_historial.py`) no almacenan lógica de negocio; leen directamente las propiedades y listas de `EstadoSistema` (`modelo/estado.py`) y ejecutan métodos de control (`evaluar_alertas()`, `silenciar_alarma()`).
* **Actualización periódica sin bloquear la UI:** Un bucle asíncrono (`asyncio.create_task`) ejecutado en `main.py` refresca las lecturas simuladas (o recibidas por MQTT) cada **2.0 segundos**, recalculando umbrales, añadiendo puntos a las gráficas (`LineChart`) y refrescando únicamente los controles visibles de la pestaña activa.
* **Diseño adaptable y navegación lateral:** Implementa `ft.NavigationRail` en el lateral izquierdo con 4 destinos principales (`Sensores y Gráficas`, `Sirena y Actuadores`, `Ajustes y Límites`, `Historial y Guía`) y un área de contenido expansible (`expand=True`) con desplazamiento vertical (`ScrollMode.AUTO`).

---

## 2. Programación Orientada a Objetos (POO)

| Concepto | Dónde se aplica en el código |
| :--- | :--- |
| **Encapsulamiento y Estado Centralizado** | La clase `EstadoSistema` (`modelo/estado.py`) centraliza atributos privados/públicos de sensores (`gas`, `intrusion`), umbrales (`umbral_gas`, `umbral_intrusion`), historial de puntos (`historial_gas`, `historial_intrusion`) y bitácora de eventos (`eventos`). |
| **Composición** | `main.py` ensambla objetos independientes dentro de la página principal (`ft.Page`): instancia `EstadoSistema`, construye el componente `Encabezado` y compone dinámicamente el contenedor central con las vistas (`VistaSensores`, `VistaActuadores`, `VistaConfig`, `VistaHistorial`). |
| **Polimorfismo / Interfaz Uniforme de Vistas** | Cada módulo de vista (`vista_sensores.py`, `vista_actuadores.py`, `vista_config.py`, `vista_historial.py`) expone una estructura uniforme de construcción (`construir()`) y actualización (`actualizar()`), permitiendo que `main.py` las intercambie y refresque sin acoplarse a sus controles internos. |
| **Callbacks** | `Encabezado` recibe la función `on_silenciar` y `on_cambiar_sector` desde `main.py`; las vistas reciben callbacks para notificar cambios de umbrales o disparos manuales de sirena y forzar el redibujado del banner superior. |
| **Eventos de UI** | Manejo explícito de eventos de Flet: `on_change` en `ft.Slider` y `ft.Switch` (simulación en vivo de gas e intrusión), `on_click` en `ft.ElevatedButton` (pánico, silenciar, guardar ajustes) y `on_change` en `ft.NavigationRail` (cambio de pestaña). |

---

## 3. Validación de Entradas y Manejo de Errores

En `vistas/vista_config.py`, antes de modificar los umbrales críticos en `EstadoSistema`, se ejecuta una validación defensiva sobre los campos de texto (`ft.TextField`):

* **Tipos inválidos:** Rechaza cadenas vacías, letras, símbolos o valores `NaN` / `inf` mediante bloques `try / except ValueError`.
* **Rangos físicos permitidos:**
  * **Umbral de Humo y Gas:** Solo acepta enteros dentro del rango analógico del ADC del ESP32 (`500` a `4000`).
  * **Umbral de Intrusión:** Solo acepta porcentajes válidos (`10` a `95`).
* **Retroalimentación visual:** Si el dato es inválido, bloquea la escritura en el modelo y despliega un mensaje de error claro (`ft.SnackBar` / texto de advertencia en rojo) indicando el rango permitido sin cerrar ni congelar la aplicación.

---

## 4. Estructura del Código

```text
sirena-esp32/
├── interfaz/
│   ├── main.py                      # Punto de entrada: inicializa ft.Page, NavigationRail, bucle de 2s y enrutamiento de vistas
│   ├── README.md                    # Guía rápida de uso y ejecución de la interfaz gráfica
│   ├── assets/
│   │   └── logo.png                 # Logotipo institucional cargado mediante assets_dir="assets"
│   ├── modelo/
│   │   └── estado.py                # Clase EstadoSistema: lecturas, umbrales, evaluación de alertas, historial y bitácora
│   ├── componentes/
│   │   └── encabezado.py            # Barra superior persistente: logo, selector de barrio/sector y banner dinámico por color
│   └── vistas/
│       ├── vista_sensores.py        # Gráficas LineChart en tiempo real, barras de progreso y sliders/switches de simulación
│       ├── vista_actuadores.py      # Estado físico (sirena, relé, LED), botones de pánico diferenciados y botón silenciar
│       ├── vista_config.py          # Formularios de umbrales con validación y selector de frecuencia de tono (Hz)
│       └── vista_historial.py       # Registro cronológico de emergencias y guía operativa para ciudadanos
│
├── wokwi/
│   ├── diagram.json                 # Esquema electrónico de conexiones en Wokwi (ESP32, sensores, relé, LED y buzzer)
│   └── sketch.ino                   # Firmware del ESP32: lectura de sensores, control de actuadores y cliente MQTT
│
└── README.md                        # Documentación técnica completa del sistema
```

> **Nota de mantenimiento:** Para cambiar umbrales por defecto, paleta de colores de alerta o límites máximos, basta con editar los atributos iniciales de `EstadoSistema` en `interfaz/modelo/estado.py`.

---

## 5. De Datos Simulados a ESP32 Real (Integración MQTT)

La interfaz está desacoplada de la fuente de datos: las vistas solo consumen los atributos de `EstadoSistema` (`gas`, `intrusion`, `sirena_activa`, `tipo_alerta`) y llaman a los métodos de control.

Para conectar la interfaz directamente al **ESP32 físico o simulado en Wokwi** sin modificar ninguna vista ni validación:

1. Se incorpora un cliente MQTT (`paho-mqtt`) dentro de `modelo/estado.py` (o una subclase `EstadoMQTT(EstadoSistema)`).
2. Al recibir mensajes en los tópicos de sensores, el callback `on_message` actualiza `self.gas` y `self.intrusion` y ejecuta `self.evaluar_alertas()`.
3. Al presionar **Activar Sirena** o **Silenciar** en `vista_actuadores.py`, el método publica el comando directamente en el tópico de control del ESP32.

```python
# Ejemplo de acoplamiento en modelo/estado.py
import paho.mqtt.client as mqtt

client = mqtt.Client()
client.connect("broker.hivemq.com", 1883, 60)
# Las vistas y la validación de configuración permanecen exactamente iguales.
```

---

## 6. Firmware ESP32 y Simulación en Wokwi

### Componentes y Conexiones

| Componente | Pin ESP32 | Función en el Sistema |
| :--- | :--- | :--- |
| **ESP32 DevKit v1** | — | Microcontrolador principal con conectividad Wi-Fi y cliente MQTT |
| **Sensor Analógico / Potenciómetro** | `GPIO 34` (ADC1) | Simula la concentración de humo / gas (`0` – `4095`) |
| **Sensor PIR / Pulso Intrusión** | `GPIO 35` (Entrada) | Detecta movimiento o apertura perimetral (`0%` – `100%`) |
| **Módulo Relé + LED Rojo** | `GPIO 26` (Salida) | Conmuta la potencia de la sirena exterior e indica alarma visual |
| **Buzzer / Sirena Piezoeléctrica** | `GPIO 25` (PWM) | Emite la señal acústica modulada según la frecuencia configurada (Hz) |
| **Pulsador Físico Local** | `GPIO 27` (`INPUT_PULLUP`) | Permite disparo o silenciado manual desde el poste comunitario |

### Arquitectura del Nodo Físico

```mermaid
flowchart LR
    S1[Sensor Gas / Humo\nGPIO 34] --> ESP[ESP32\nFirmware IoT]
    S2[Sensor Intrusión\nGPIO 35] --> ESP
    BTN[Pulsador Local\nGPIO 27] --> ESP
    ESP --> REL[Relé + LED Alerta\nGPIO 26]
    ESP --> BUZ[Buzzer / Sirena\nGPIO 25]
    ESP <-->|Wi-Fi / TCP 1883| MQ[(Broker MQTT\nbroker.hivemq.com)]
```

### Funcionamiento y Reglas de Disparo

1. **Lectura continua no bloqueante:** El firmware muestrea los sensores sin detener la escucha de mensajes MQTT entrantes (usando temporización con `millis()`).
2. **Evaluación de doble emergencia:**
   * **Emergencia de Humo / Gas (Prioridad Crítica — Rojo):** Se dispara cuando $\text{Lectura}_{\text{gas}} > \text{Umbral}_{\text{gas}}$ (por defecto `2500` de `4095`). Activa relé, LED rojo y tono continuo de evacuación.
   * **Emergencia de Intrusión (Alerta Perimetral — Naranja):** Se dispara cuando $\text{Nivel}_{\text{intrusión}} > \text{Umbral}_{\text{intrusión}}$ (por defecto `70%`). Activa alerta disuasiva.
3. **Prioridad de silenciado:** Al recibir orden de silenciado desde la interfaz o el pulsador físico, apaga los actuadores y retorna el estado a **Seguro (Verde)**.

### Bucle Principal No Bloqueante (ESP32)

```mermaid
flowchart TD
    A([Inicio: Configurar pines, Wi-Fi y MQTT]) --> B{¿Conexión MQTT activa?}
    B -- No --> C[Reconectar al broker cada 5s]
    C --> D
    B -- Sí --> D[Procesar mensajes entrantes client.loop]
    D --> E{¿Pasaron 2000 ms?}
    E -- No --> D
    E -- Sí --> F[Leer ADC Gas GPIO 34 y Sensor Intrusión GPIO 35]
    F --> G{¿Supera umbral Gas o Intrusión?}
    G -- Sí --> H[Activar Relé GPIO 26 + Buzzer PWM GPIO 25]
    G -- No --> I[Mantener actuadores en reposo]
    H --> J[Publicar JSON de estado en tópicos MQTT]
    I --> J
    J --> D
```

---

## 7. Comunicación MQTT

* **Broker:** `broker.hivemq.com`, puerto `1883` (público, compatible con la simulación en Wokwi).
* **Prefijo de tópicos:** `comunidad/sirena/<sector>/...` para evitar colisiones con otros usuarios del broker público.
* **Tolerancia a desconexión:** Si se pierde conexión Wi-Fi/MQTT, el nodo continúa evaluando umbrales localmente y reintenta reconectar cada `5 s`.

### ESP32 → Interfaz (Telemetría y Estado)

| Tópico | Ejemplo de Mensaje (Payload) | Descripción |
| :--- | :--- | :--- |
| `comunidad/sirena/sensores/gas` | `{"valor": 2840, "umbral": 2500, "alerta": true}` | Publica lectura analógica de humo/gas cada 2 segundos |
| `comunidad/sirena/sensores/intrusion` | `{"porcentaje": 82, "umbral": 70, "alerta": true}` | Publica nivel de actividad perimetral detectada |
| `comunidad/sirena/estado/actuadores` | `{"sirena": "ENCENDIDA", "tipo": "GAS", "rele": true}` | Confirma el estado físico real del relé y la sirena |
| `comunidad/sirena/estado/conexion` | `conectado` / `desconectado` | Tópico de disponibilidad del nodo comunitario |

### Interfaz → ESP32 (Comandos y Configuración)

| Tópico | Ejemplo de Mensaje | Efecto en el Nodo |
| :--- | :--- | :--- |
| `comunidad/sirena/comando/sirena` | `ACTIVAR_GAS` / `ACTIVAR_INTRUSION` / `SILENCIAR` | Enciende la sirena manualmente o silencia una alarma activa |
| `comunidad/sirena/config/umbral_gas` | `2500` | Actualiza el límite de disparo del sensor de humo/gas (`500` – `4000`) |
| `comunidad/sirena/config/umbral_intrusion` | `70` | Actualiza el límite de disparo de intrusión (`10` – `95`) |
| `comunidad/sirena/config/tono` | `1500` | Modifica la frecuencia PWM del buzzer en Hertz (`1000`, `1500` o `2200`) |

---

## 8. Cómo Ejecutar el Proyecto

### En la Interfaz Gráfica (PC)

1. Verifica tener **Python 3.9+** instalado.
2. Instala Flet desde la terminal:
   ```bash
   pip install flet
   ```
3. Entra a la carpeta de la interfaz y ejecuta el punto de entrada:
   ```bash
   cd interfaz
   python main.py
   ```
4. **Pruebas rápidas:**
   * En **Sensores y Gráficas**, desliza *Humo y Gas* por encima de `2500` → banner **rojo**.
   * Desliza *Intrusión* por encima de `70%` → banner **naranja**.
   * En **Sirena y Actuadores**, pulsa **Apagar y Silenciar Sirena** → banner **verde**.

### En Wokwi (Simulación del ESP32)

1. Abre el proyecto en Wokwi cargando `wokwi/diagram.json` y `wokwi/sketch.ino`.
2. Inicia la simulación (*Start Simulation*).
3. Mueve el potenciómetro de gas por encima de `2500` para observar la activación del LED rojo, el relé y la publicación en el monitor serial.

---

## 9. Limitaciones Conocidas

* **Persistencia en memoria:** El historial de eventos y gráficas se almacena en listas en memoria RAM dentro de `EstadoSistema`; al cerrar la ventana de la aplicación el historial se reinicia.
* **Seguridad del broker público:** Al emplear `broker.hivemq.com` sin TLS ni credenciales para facilitar la simulación en Wokwi, cualquier cliente que conozca el tópico puede suscribirse; en un despliegue comunitario real se debe migrar a un broker privado con autenticación y cifrado TLS.
* **Modo simulación integrado:** La interfaz incluye generadores aleatorios y controles deslizantes (`sliders`) para demostrar las alertas sin hardware conectado; en producción se desactiva el modo simulación para operar exclusivamente con telemetría MQTT real.