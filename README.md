# Descarga de subtítulos 🔧

Breve guía para crear y activar un entorno virtual (venv) y ejecutar el script `descargar_subtitulos.py`.

**Requisitos:** Python 3 y `pip`.

---

## Linux / macOS

1. Crear venv:

```bash
python3 -m venv venv
```

2. Activar venv:

```bash
source venv/bin/activate
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

4. Ejecutar script:

```bash
python descargar_subtitulos.py <URL_del_video>
```

---

## Windows (PowerShell)

1. Crear venv:

```powershell
python -m venv venv
```

2. Activar venv:

```powershell
.\venv\Scripts\Activate.ps1
```

> Nota: si PowerShell bloquea la ejecución, ejecutar como administrador:
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned -Force
> ```

3. Instalar dependencias y ejecutar:

```powershell
pip install -r requirements.txt
python descargar_subtitulos.py <URL_del_video>
```

---

## Windows (cmd.exe)

Activar venv:

```cmd
.\venv\Scripts\activate.bat
```

---

Para salir del entorno virtual:

```bash
deactivate
```

---

¡Listo! ✅  Ahora puedes usar el script para descargar subtítulos.
