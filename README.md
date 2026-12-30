# PymeFlow

## Descripción

PymeFlow es un proyecto en desarrollo para apoyar la gestión de pequeñas empresas mediante herramientas simples para sus operaciones.

## Objetivo

Construir una aplicación que ayude a organizar y automatizar tareas básicas del negocio, comenzando por sus modelos de dominio y cálculos de pedidos.

## Tecnologías principales

- Python 3.14
- `uv` para administrar el entorno y las dependencias
- `pytest` para las pruebas
- `logging`, incluido en Python, para registrar eventos

## Instalación local

Instala [uv](https://docs.astral.sh/uv/) y Python 3.14. Desde la carpeta del proyecto, ejecuta:

```bash
uv sync --dev
```

Para ejecutar las pruebas:

```bash
uv run pytest
```

## Estado actual

El proyecto está en una etapa inicial. Incluye una entidad básica de cliente, un cálculo de subtotal de pedidos con validaciones y un logger de consola. Hay pruebas para el cálculo del pedido; la aplicación todavía está en construcción.
