# Análisis de datos con IA generativa: código y prácticas

Material de trabajo del curso [Análisis de datos con IA generativa](https://certidevs.com/cursos/ia-para-data-science/) de CertiDevs: el código de sus 24 lecciones, listo para ejecutar con los datos de una tienda inventada, más prácticas, chuletas y piezas para tus proyectos.

No sustituye al curso. Las explicaciones, las capturas y los retos evaluables están en el campus. El curso forma parte de los itinerarios de [Data Analytics](https://certidevs.com/itinerarios/data-analytics/) y de [Ciencia de datos con IA](https://certidevs.com/itinerarios/ia-ciencia-datos/).

## Cómo empezar

1. Instala [uv](https://docs.astral.sh/uv/getting-started/installation/) y [Visual Studio Code](https://code.visualstudio.com/) con las extensiones de Python y Jupyter. uv descarga también la versión de Python que hace falta.
2. Abre una terminal en la carpeta del repositorio e instala las bibliotecas y los datos:

   ```bash
   uv sync
   uv run python datos/descargar.py
   ```

3. Copia `.env.example` como `.env` y escribe tu clave en `OPENAI_API_KEY`. El `.env` no se sube a Git.
4. Abre la carpeta del repositorio en Visual Studio Code. En los cuadernos, pulsa *Select Kernel* y elige el entorno `.venv`.

El entorno ya trae las bibliotecas de todo el curso, así que puedes saltarte los `uv init` y `uv add` de las lecciones.

## Módulos

| Módulo | Lecciones | Qué haces |
|---|---:|---|
| [1. Introducción e instalación](01-introduccion-instalacion/) | 4 | La primera petición, qué datos enviar y cómo guardar las claves. |
| [2. Asistente en cuadernos](02-asistente-en-notebooks/) | 4 | Pedir código de pandas a un modelo y comprobar que hace lo que dice. |
| [3. Análisis exploratorio](03-analisis-exploratorio/) | 5 | Explorar ventas, detectar anomalías y comprobar cada afirmación del modelo. |
| [4. Modelado con machine learning](04-modelado-machine-learning/) | 5 | Separar por fecha, crear variables, elegir modelo y decidir el umbral. |
| [5. Automatización de pipelines](05-automatizacion-pipelines/) | 3 | Documentar un pipeline, probar sus datos y repetirlo con una orden. |
| [6. Modelos locales y privacidad](06-llm-locales-privacidad/) | 3 | Modelos en tu ordenador, datos personales y entregas que otra persona repite. |

Cada carpeta de lección lleva un `README.md` con lo que hay dentro y lo que necesita. Los cuadernos se ejecutan de arriba abajo. Los programas de los módulos 5 y 6 se ejecutan desde la carpeta de su lección, con las órdenes de `ordenes.sh`.

## Prácticas

Hay dos por módulo, en `practicas/`. El enunciado está al principio del fichero y las comprobaciones, al final:

```bash
uv run python 03-analisis-exploratorio/practicas/practica_1.py
```

Hasta que la resuelvas, falla y te dice qué falta. La solución está en `practicas/soluciones/`. Ninguna llama a un modelo.

## Piezas para tus proyectos

| Pieza | Para qué |
|---|---|
| [Cliente con registro](extras/cliente_ia/) | Saber qué pediste, cuánto tardó y cuántos tokens gastó, sin guardar los datos |
| [Resumen sin enviar filas](extras/resumen_seguro/) | Pedir un resumen con recuentos y detectar cifras inventadas |
| [Evaluador de respuestas](extras/evaluador_salidas/) | Medir cuántas respuestas acierta un modelo y guardar el informe |

## Qué cuesta dinero

Las lecciones que llaman a OpenAI usan un modelo pequeño: ejecutar una vez todos esos ejemplos nos costó menos de 0,02 $. Dos lecciones comparan además con Claude, piden `ANTHROPIC_API_KEY` y se pagan aparte. Los modelos de [Ollama](https://ollama.com/download) se ejecutan en tu ordenador y no gastan saldo.

## Los datos

Brújula es una tienda de material de montaña inventada y sus clientes no existen. `datos/LEEME.txt`, que llega con la descarga, explica cada fichero.

## Comprobar que todo funciona

```bash
uv run pytest
uv run python scripts/comprobar.py
```

Las pruebas ejecutan las lecciones que no llaman a ningún modelo y las piezas reutilizables. `comprobar.py` revisa que todo el código compila, que las soluciones pasan y que los enunciados fallan. GitHub hace lo mismo en Linux y en Windows con cada cambio.

## Licencia

[MIT](LICENSE).
