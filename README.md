# PIPCTV

**Plantilla Informática para Canal de Televisión** · Comvasquez Ltda. · Calbuco, Chile

PIPCTV lee fuentes RSS configurables y genera una gráfica de noticias para una emisión televisiva. Su panel de escritorio administra fuentes y actualización; un servidor local publica la salida transparente para OBS.

## Captura del programa

![Panel de control de PIPCTV con fuentes RSS configuradas y la dirección de salida para OBS](assets/PIPCTV-control-panel.png)

## Vista de emisión en funcionamiento

Esta es la salida gráfica de PIPCTV con titulares RSS, panel lateral, fecha y hora, y cintillo inferior. El espacio amplio es transparente: en OBS queda superpuesto sobre el video.

![Salida de emisión de PIPCTV en funcionamiento, con titulares RSS, zócalo y cintillo de noticias](https://github.com/user-attachments/assets/38cf4fcc-3fb1-4df1-a636-235dcc5ff32e)

## Linux x86_64

Descarga el paquete `.deb` de la sección **Releases** e instálalo en Debian o Ubuntu:

```bash
sudo apt install ./PIPCTV-1.0.0-Linux-x86_64.deb
```

Abre **PIPCTV** desde el menú de aplicaciones. También puedes ejecutar `/opt/pipctv/PIPCTV` desde una terminal. Para quitarlo, ejecuta `sudo apt remove pipctv`.

La configuración de Linux se guarda en `${XDG_CONFIG_HOME:-$HOME/.config}/PIPCTV/config.json`, separada de los archivos instalados.

## Salida para OBS

1. Inicia PIPCTV y agrega fuentes RSS con el formato `Nombre | Categoría | URL`.
2. En OBS agrega una fuente **Navegador** encima del video.
3. Usa la dirección `http://127.0.0.1:8765/overlay`, con ancho 1920 y alto 1080.
4. En el panel, selecciona **Abrir vista de emisión** para revisar la gráfica.

El panel y OBS deben ejecutarse en el mismo equipo. La salida `/overlay` tiene fondo transparente. La disponibilidad y el contenido dependen de cada fuente; agrega solo RSS públicos cuyo uso permita el editor.

## Ejecutar desde el código fuente

Requiere Python 3.11 o 3.12, PySide6 Essentials, una sesión gráfica y conexión a Internet para consultar RSS.

```bash
./run_linux.sh
```

## Compilar en Linux

En Linux x86_64 con Python 3.12, `python3-venv`, `dpkg-deb` y `tar`:

```bash
./build_linux.sh
```

El proceso genera un paquete instalable `.deb` y un archivo portable `.tar.gz` en `release/`. La compilación debe realizarse en Linux; el ejecutable no es intercambiable con Windows ni macOS.

## Windows y macOS

- Windows: ejecuta `build_windows.bat` en Windows con Python 3.12 de 64 bits.
- macOS: ejecuta `bash run_macos.command` desde esta carpeta.

El paquete Fix 36 incluye los recursos originales de la aplicación, el overlay para OBS, sus fuentes RSS predeterminadas y el proceso de compilación de Windows.
