# Laboratorio Profesional de Procesamiento de Imágenes con Kedro

Este repositorio contiene la implementación del laboratorio de procesamiento de imágenes utilizando Kedro, Poetry, Pillow y pytest.

## Integrantes
- UCV - Ingeniería de Sistemas

## Requisitos
- Python 3.10 a 3.12
- Poetry

## Instalación de dependencias
Para instalar las dependencias del proyecto, ejecute:
```bash
poetry install
```

## Ejecución de Pruebas Unitarias
Para ejecutar las pruebas y comprobar el correcto funcionamiento de los nodos:
```bash
poetry run pytest
```

## Ejecución del Linter
Para comprobar la calidad y estilo del código:
```bash
poetry run ruff check .
```

## Ejecución del Pipeline Kedro
Para correr el pipeline de procesamiento de imágenes:
```bash
poetry run kedro run
```

Una vez ejecutado, la imagen procesada se guardará en `data/03_primary/marte_processed.jpg` y la ruta se guardará como evidencia textual en `data/03_primary/processed_image_path.txt`.
