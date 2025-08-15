from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

# CORS para desarrollo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sirve archivos estáticos en /static/
app.mount("/static", StaticFiles(directory="static"), name="static")

# Datos de ejemplo
items = {
    # 1: {"name": "Item 1", "description": "This is item 1"},
}

# Sirve el index.html directamente en /
@app.get("/", response_class=FileResponse)
async def serve_home():
    return FileResponse("static/index.html")

# Endpoint para listar todos los items
@app.get("/items/")
async def list_items():
    return {"items": items}

# Endpoint para obtener un item por ID
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    item = items.get(item_id)
    if item:
        return {"item": item}
    return {"error": "Item not found"}

# Endpoint para agregar un item
@app.post("/items/{nombre}/{description}")
async def add_item(nombre: str, description: str):
    if not items:
        items.update({1: {"name": nombre, "description": description}})
    else:
        item_id = max(items.keys()) + 1
        items[item_id] = {"name": nombre, "description": description}
    return {"message": "Item added successfully"}

# Endpoint para eliminar un item
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id in items:
        del items[item_id]
        return {"message": "Item deleted successfully"}
    
    
    
#********* Fake items ******************
fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

@app.get("/fake-items/")
async def read_item(skip: int = 2, limit: int = 1):
    #return "Hello world"
    return fake_items_db[skip : skip + limit]


#************* Item con BaseModal ******************
class Member(BaseModel):
    name: str
    last_name: str
    email: str
    age: int | None = None
    address: str | None = None

@app.post("/members/")
async def create_member(member: Member):
    return member