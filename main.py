from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

ARCHIVO="tareas.txt"

class Tarea(BaseModel):
    nombre:str
    fecha:str

@app.post("/tareas")
def guardar_tarea(tarea:Tarea):

    id_nuevo=1

    if os.path.exists(ARCHIVO):

        with open(ARCHIVO,"r",encoding="utf8") as f:
            lineas=f.readlines()

            if lineas:
                ultimo=lineas[-1].split("|")
                id_nuevo=int(ultimo[0])+1

    with open(ARCHIVO,"a",encoding="utf8") as f:

        f.write(
            f"{id_nuevo}|{tarea.nombre}|{tarea.fecha}\n"
        )

    return {"mensaje":"Guardado"}

@app.get("/tareas")
def obtener_tareas():

    datos=[]

    if os.path.exists(ARCHIVO):

        with open(ARCHIVO,"r",encoding="utf8") as f:

            for linea in f:

                partes=linea.strip().split("|")

                datos.append({
                    "id":partes[0],
                    "nombre":partes[1],
                    "fecha":partes[2]
                })

    return datos