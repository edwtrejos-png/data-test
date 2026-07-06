# Comandos para git
## 29/06/2026
## Sesion 4

-- 1.Jalar la rama origen
git pull origin main

-- 2.Obtener el estado actual
git status

-- 3.Agregar Cambios (seleccionar los archivos / todo lo qu se debe subir)
git add .

-- 4.Crear commit
git commit -m "descrición"

-- 5.Empujar la cambios a la rama main al repositorio remoto
git push origin main

git add . && git commit -m "sesion 2" && git push

--------------------------------------------------------
#Comandos docker

#Crear imagen
docker build -t jupyter_notebook .

#Listar imagenes
docker images

#Crear contenedor
docker run -d -p 8000:8888 --name jupyter jupyter_notebook

#estado del contenedor
docker ps

#log de ejecucion
docker logs -f jupyter

#Eliminar una imagen
docker rmi -f <<nombre_imagen>>

#Eliminar un contenedor
docker rm -f jupyter

----------------------------------------
Sesion 2

Python

#instalar paquetes 
pip install -r requirements.txt

----------------------------------------
Sesion 3

Iniciar el servidor mysql
docker compose up

problemas de ambientes
import sys
!{sys.executable} -m pip install pandas
!{sys.executable} -m pip install sqlalchemy

mport sys
import os

print("Ruta del Python activo:")
print(sys.executable)

print("\n¿Está activo un entorno virtual?")
if 'VIRTUAL_ENV' in os.environ:
    print(f"Sí, estás usando el entorno virtual en: {os.environ['VIRTUAL_ENV']}")
else:
    print("No directamente a través de variables de entorno (posiblemente usando el Python global de Codespaces o un entorno administrado por conda/jupyter).")