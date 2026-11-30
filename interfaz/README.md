# 🔔 Alerta Vecinal Inteligente — Interfaz Gráfica (Parcial 3)

Panel de monitoreo y control visual desarrollado en **Python** con el framework **Flet**, diseñado para que cualquier operador o vecino pueda supervisar y controlar de manera sencilla la **Sirena Comunitaria IoT**.

---

## 🌟 ¿Qué hace esta aplicación?

1. **Vigilancia de dos tipos de emergencia diferenciadas:**
   * 🔴 **Alerta de Humo / Gas:** Detecta concentraciones peligrosas en el aire y activa una alarma roja de evacuación.
   * 🟠 **Alerta de Intrusión Perimetral:** Detecta movimientos sospechosos en zonas restringidas y activa una alarma naranja de seguridad.
2. **Gráficas en tiempo real:** Muestra la evolución de ambos sensores segundo a segundo.
3. **Simulación automática y manual:** Permite dejar los sensores funcionando solos o mover barras deslizantes para probar cómo reacciona el sistema ante una emergencia.
4. **Interfaz dividida en 4 ventanas claras (Menú Lateral):**
   * **Sensores y Gráficas:** Gráficas en vivo, simuladores manuales y encendido/apagado automático.
   * **Sirena y Actuadores:** Estado físico de la sirena, botones de emergencia manual y botón para silenciar.
   * **Ajustes y Límites:** Configuración de los valores de disparo y selección del tono de alarma.
   * **Historial y Guía:** Bitácora con la hora exacta de cada evento y guía rápida de uso.

---

## 📁 Organización del Proyecto

El código está dividido por responsabilidades para facilitar su lectura y mantenimiento:

```text
interfaz/
├── assets/
│   └── logo.png              # Logo oficial de la aplicación
├── modelo/
│   └── estado.py             # Almacena los datos, límites e historial de las gráficas
├── componentes/
│   └── encabezado.py         # Barra superior con logo, selector de barrio y banner de alerta
├── vistas/
│   ├── vista_sensores.py     # Ventana 1: Gráficas en vivo y controles de sensores
│   ├── vista_actuadores.py   # Ventana 2: Control de sirena, relé y botones manuales
│   ├── vista_config.py       # Ventana 3: Configuración de límites y tono de sonido
│   └── vista_historial.py    # Ventana 4: Historial de eventos y guía ciudadana
├── main.py                   # Archivo principal que conecta el menú lateral y arranca la app
└── README.md                 # Documentación del proyecto