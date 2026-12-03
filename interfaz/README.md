# 🖥️ Módulo de Interfaz Gráfica — Alerta Vecinal Inteligente

Aplicación de escritorio desarrollada en **Python + Flet** bajo arquitectura modular orientada a objetos para el monitoreo comunitario de sensores de humo/gas e intrusión perimetral.

## Estructura del Módulo

* `main.py`: Orquestador principal de la ventana (`ft.Page`), barra de navegación lateral (`NavigationRail`) y ciclo asíncrono de actualización cada 2 segundos.
* `modelo/estado.py`: Clase `EstadoSistema` que encapsula las variables de estado, umbrales, historial de gráficas y bitácora de eventos.
* `componentes/encabezado.py`: Barra superior persistente con el logotipo, selector de sector comunitario y banner dinámico de estado.
* `vistas/`: Módulos independientes para cada pantalla (`vista_sensores.py`, `vista_actuadores.py`, `vista_config.py`, `vista_historial.py`).

## Instalación y Ejecución

```bash
pip install -r requirements.txt
python main.py