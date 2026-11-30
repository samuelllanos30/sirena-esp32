# 🚨 Alerta Vecinal Inteligente — Sirena Comunitaria IoT

Sistema integral de alerta temprana para comunidades y barrios, compuesto por un **nodo físico simulado en Wokwi (ESP32)** y una **interfaz gráfica modular en Python (Flet)** diseñada con lenguaje claro para cualquier operador o vecino.

---

## 🌟 ¿Qué hace este proyecto?

El sistema vigila y responde ante **dos tipos de emergencia comunitaria**, diferenciándolas visual y operativamente:

* 🔴 **Alerta de Humo / Fuga de Gas:** Monitorea la concentración en el aire (escala `0` a `4095`). Cuando supera el límite establecido, activa una alerta roja de evacuación.
* 🟠 **Alerta de Intrusión Perimetral:** Monitorea actividad o movimiento no autorizado (`0%` a `100%`). Cuando supera el umbral de seguridad, activa una alerta naranja de intrusión.

---

## 🏗️ Arquitectura General del Repositorio

El repositorio está dividido en dos módulos principales: el hardware/firmware en el poste comunitario y el panel visual de monitoreo.

```text
sirena-esp32/
├── wokwi/                      # Simulación del hardware y código del microcontrolador ESP32
│   ├── diagram.json            # Conexiones físicas de sensores, relé, LED y buzzer
│   └── sketch.ino              # Lógica embebida y comunicación MQTT
│
├── interfaz/                   # Aplicación de escritorio en Python + Flet (Arquitectura Modular)
│   ├── assets/
│   │   └── logo.png            # Identidad visual de la aplicación
│   ├── modelo/
│   │   └── estado.py           # Estado centralizado, reglas de alerta e historial de gráficas
│   ├── componentes/
│   │   └── encabezado.py       # Barra superior con logo, selector de barrio y banner dinámico
│   ├── vistas/
│   │   ├── vista_sensores.py   # Gráficas en tiempo real, simuladores deslizantes y modo automático
│   │   ├── vista_actuadores.py # Estado físico de equipos, botones de pánico y silenciador
│   │   ├── vista_config.py     # Ajuste de límites de disparo y selección de tono de sirena
│   │   └── vista_historial.py  # Bitácora cronológica de eventos y guía rápida de uso
│   ├── main.py                 # Punto de entrada limpio que ensambla el menú lateral y las vistas
│   └── README.md               # Documentación detallada de la interfaz
│
└── README.md                   # Documentación principal del sistema