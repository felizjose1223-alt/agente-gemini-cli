# Agente de Inteligencia Artificial con Gemini (CLI)

**Proyecto:** Agente de IA ejecutado desde la línea de comandos de
Windows\
**Tecnología principal:** Python y Google Gemini\
**Archivo principal:** `agente_basico.py`

------------------------------------------------------------------------

## 1. Introducción

Este proyecto consiste en el desarrollo de un agente de inteligencia
artificial que se ejecuta desde la terminal de Windows. El agente
utiliza el modelo Gemini de Google para mantener conversaciones con el
usuario y, mediante herramientas programadas en Python, realizar tareas
auxiliares como leer y guardar archivos, consultar información en la web
y ejecutar scripts de Python bajo confirmación.

El propósito es ofrecer una herramienta sencilla que permita interactuar
con un modelo de IA desde una interfaz de texto, así como demostrar la
integración de un servicio de inteligencia artificial con funciones
locales.

## 2. Objetivos

### Objetivo general

Desarrollar un agente de inteligencia artificial basado en Gemini,
utilizando Python, que pueda conversar con el usuario y ejecutar
determinadas tareas mediante herramientas controladas.

### Objetivos específicos

-   Integrar la API de Gemini mediante el SDK oficial `google-genai`.
-   Configurar las credenciales de acceso de forma separada del código
    fuente.
-   Crear una interfaz de interacción desde la terminal.
-   Incorporar herramientas para leer y guardar archivos de texto.
-   Permitir consultas web y recuperación de contenido de direcciones
    URL públicas.
-   Incorporar comandos para administrar la conversación y guardar el
    historial.
-   Añadir controles básicos para limitar el acceso a archivos y la
    ejecución de scripts.

## 3. Tecnologías y herramientas utilizadas

  -----------------------------------------------------------------------
  Tecnología                          Uso dentro del proyecto
  ----------------------------------- -----------------------------------
  Python                              Lenguaje utilizado para desarrollar
                                      el agente.

  Google Gemini                       Modelo de inteligencia artificial
                                      que genera las respuestas.

  `google-genai`                      SDK oficial de Google para
                                      comunicarse con Gemini.

  `python-dotenv`                     Permite cargar la clave API desde
                                      un archivo `.env`.

  Visual Studio Code                  Entorno utilizado para editar y
                                      ejecutar el código.

  PowerShell                          Terminal utilizada para ejecutar el
                                      programa en Windows.
  -----------------------------------------------------------------------

## 4. Requisitos del sistema

Para instalar y ejecutar el proyecto se necesita:

-   Windows 10 o Windows 11.
-   Python compatible con las versiones admitidas por las dependencias
    instaladas.
-   Conexión a Internet.
-   Una clave API de Gemini obtenida desde Google AI Studio.
-   Visual Studio Code u otro editor de código.
-   Las dependencias indicadas en `requirements.txt`.

## 5. Estructura del proyecto

La carpeta del proyecto puede organizarse de la siguiente manera:

``` text
agente-gemini-cli/
│
├── agente_basico.py       # Programa principal del agente
├── prueba_gemini.py       # Prueba de conexión con Gemini
├── requirements.txt      # Dependencias de Python
├── .env                  # Clave API (archivo privado, no compartir)
├── .env.example          # Plantilla para configurar la clave API
├── .gitignore            # Archivos y carpetas excluidos de Git
├── iniciar_basico.bat    # Acceso rápido para iniciar el agente
└── historial_chats/      # Historiales guardados, si se generan
```

La estructura real puede variar según los archivos que se hayan creado
durante el desarrollo.

## 6. Instalación y configuración

### 6.1. Abrir la carpeta del proyecto

Abrir la carpeta `agente-gemini-cli` desde Visual Studio Code y abrir
una terminal integrada.

### 6.2. Crear y activar el entorno virtual

En PowerShell, ejecutar:

``` powershell
python -m venv .venv
```

Activar el entorno virtual:

``` powershell
.\.venv\Scripts\Activate.ps1
```

Cuando esté activo, la terminal mostrará `(.venv)` al principio de la
línea.

### 6.3. Instalar las dependencias

Con el entorno virtual activo, ejecutar:

``` powershell
pip install -r requirements.txt
```

El archivo `requirements.txt` debe contener las dependencias utilizadas
por el proyecto, por ejemplo:

``` text
google-genai
python-dotenv
```

### 6.4. Configurar la clave API

Crear un archivo llamado `.env` en la carpeta principal del proyecto y
añadir:

``` text
GEMINI_API_KEY=TU_CLAVE_API
```

Sustituir `TU_CLAVE_API` por la clave propia, sin compartirla ni
publicarla. El archivo `.env` debe estar incluido en `.gitignore`.

El archivo `.env.example` puede distribuirse como plantilla, pero no
debe contener la clave real.

### 6.5. Ejecutar el agente

Con el entorno virtual activo, ejecutar:

``` powershell
python agente_basico.py
```

Si la configuración es correcta, el programa iniciará la interfaz de
conversación en la terminal.

## 7. Funcionalidades principales

Las siguientes funcionalidades están contempladas en la implementación
del agente. Su disponibilidad debe comprobarse mediante las pruebas
descritas en la sección 9.

### 7.1. Conversación con Gemini

El usuario puede escribir preguntas o instrucciones en la terminal. El
agente envía el mensaje al modelo Gemini y muestra la respuesta
recibida.

### 7.2. Lectura de archivos

La herramienta `leer_archivo` permite al agente consultar el contenido
de archivos de texto accesibles dentro de la carpeta del proyecto,
respetando las restricciones programadas.

### 7.3. Guardado de archivos

La herramienta `guardar_archivo` permite crear o actualizar archivos de
texto dentro de la carpeta del proyecto.

### 7.4. Búsqueda web

La herramienta `buscar_web` está diseñada para solicitar información web
mediante la función de búsqueda de Google disponible a través de Gemini.
Requiere conexión a Internet y disponibilidad de la herramienta para el
modelo y la cuenta utilizados.

### 7.5. Consulta de direcciones URL

La herramienta `obtener_url` está diseñada para recuperar texto de
direcciones web públicas. No debe utilizarse con direcciones privadas,
locales o de confianza desconocida.

### 7.6. Historial de conversaciones

El agente puede guardar el historial de una conversación para conservar
un registro de los mensajes intercambiados.

### 7.7. Ejecución de scripts

El comando `script` permite solicitar la ejecución de un archivo Python
del proyecto, previa confirmación del usuario. Esta función debe
utilizarse únicamente con scripts revisados y de confianza.

## 8. Comandos disponibles

  -----------------------------------------------------------------------
  Comando                             Función
  ----------------------------------- -----------------------------------
  `/ayuda`                            Muestra la ayuda y los comandos
                                      disponibles.

  `/modelos`                          Muestra la información de los
                                      modelos configurados o disponibles
                                      en el programa.

  `/limpiar`                          Inicia una conversación nueva.

  `/guardar`                          Guarda el historial de la
                                      conversación.

  `/notepad`                          Abre el Bloc de notas, según la
                                      implementación del programa.

  `script nombre.py`                  Solicita ejecutar un archivo Python
                                      del proyecto, previa confirmación.

  `/salir`                            Cierra el agente.
  -----------------------------------------------------------------------

Los nombres y el comportamiento exacto de los comandos corresponden a la
versión instalada de `agente_basico.py`.

## 9. Pruebas del sistema

Para comprobar el funcionamiento del proyecto, se recomienda realizar y
documentar las siguientes pruebas:

  ----------------------------------------------------------------------------
  Prueba                  Procedimiento                Resultado que se debe
                                                       comprobar
  ----------------------- ---------------------------- -----------------------
  Inicio del agente       Ejecutar                     El programa inicia sin
                          `python agente_basico.py`.   errores.

  Ayuda                   Escribir `/ayuda`.           Se muestran los
                                                       comandos disponibles.

  Conversación            Enviar una pregunta          Gemini devuelve una
                          sencilla.                    respuesta.

  Nueva conversación      Escribir `/limpiar`.         Se inicia una
                                                       conversación nueva.

  Guardado de historial   Escribir `/guardar`.         Se genera el archivo de
                                                       historial
                                                       correspondiente.

  Lectura de archivo      Pedir al agente que lea un   El agente devuelve su
                          archivo de prueba.           contenido.

  Guardado de archivo     Pedir que cree un archivo de El archivo aparece en
                          prueba.                      la carpeta del
                                                       proyecto.

  Búsqueda web            Solicitar una búsqueda       El agente devuelve
                          concreta.                    información de la
                                                       búsqueda, si la
                                                       herramienta está
                                                       disponible.

  Consulta de URL         Solicitar el contenido de    El agente recupera el
                          una URL pública.             texto permitido de la
                                                       página.

  Ejecución de script     Ejecutar un script propio y  El programa solicita
                          revisado.                    confirmación y muestra
                                                       el resultado.

  Salida                  Escribir `/salir`.           El agente se cierra
                                                       correctamente.
  ----------------------------------------------------------------------------

**Importante:** No se deben marcar pruebas como exitosas hasta haberlas
ejecutado y comprobado. Se recomienda añadir capturas de pantalla de la
terminal como evidencia de cada prueba.

## 10. Seguridad y buenas prácticas

-   No compartir la clave API ni incluirla en capturas de pantalla,
    documentos públicos o repositorios.
-   Mantener el archivo `.env` excluido mediante `.gitignore`.
-   No ejecutar scripts de procedencia desconocida.
-   Revisar el contenido de los archivos antes de permitir que el agente
    los modifique.
-   Utilizar únicamente direcciones web públicas y confiables.
-   Recordar que las restricciones del programa son controles básicos y
    no convierten la ejecución de código en un entorno aislado o
    completamente seguro.
-   Proteger los historiales de conversación, ya que pueden contener
    información privada.

## 11. Limitaciones

El funcionamiento del agente depende de la conexión a Internet, de la
disponibilidad del servicio Gemini, de la validez de la clave API y de
las cuotas o restricciones aplicables a la cuenta.

Las respuestas de la inteligencia artificial pueden contener errores. La
búsqueda web y la lectura de páginas también pueden verse afectadas por
cambios en los sitios consultados, restricciones de acceso o formatos
que no puedan procesarse.

La ejecución de scripts debe limitarse a archivos revisados por el
usuario. El agente está pensado como un proyecto educativo y de
experimentación, no como un sistema de seguridad ni como una plataforma
de ejecución aislada.

## 12. Conclusión

El desarrollo de este proyecto permite aplicar conocimientos de
programación en Python e integración de servicios externos mediante una
API. También demuestra cómo un modelo de inteligencia artificial puede
utilizar herramientas adicionales para interactuar con archivos y
consultar información.

El proyecto constituye una base para futuras mejoras, como incorporar
una interfaz gráfica, ampliar las herramientas disponibles, mejorar el
manejo de errores y añadir controles de seguridad más avanzados.

## 13. Mejoras futuras

Entre las posibles mejoras se encuentran:

-   Crear una interfaz gráfica para facilitar el uso del agente.
-   Incorporar más herramientas para automatizar tareas.
-   Mejorar la gestión y búsqueda del historial.
-   Añadir pruebas automatizadas.
-   Mejorar los mensajes de error y la recuperación ante fallos.
-   Implementar controles adicionales de permisos y validación.

------------------------------------------------------------------------

**Nota para la entrega:** Completar los datos de autor, asignatura,
docente e institución si se solicita. Añadir capturas reales de las
pruebas y actualizar cualquier sección que no coincida con la versión
final del código.
