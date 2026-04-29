from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Configurar Jinja2 para templates
templates = Jinja2Templates(directory="templates")

# Diccionario de inventario (igual al de TIENDA.py)
inventario = {
    'C001': {'nombre': 'Remera blanca', 'precio': 499.90, 'stock': 10},
    'C002': {'nombre': 'Pantalón jean', 'precio': 1299.00, 'stock': 5},
    'C003': {'nombre': 'Camisa a cuadros', 'precio': 799.50, 'stock': 7},
    'C004': {'nombre': 'Chaqueta impermeable', 'precio': 1599.99, 'stock': 3},
    'C005': {'nombre': 'Shorts deportivos', 'precio': 599.00, 'stock': 8}
}

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, mensaje: str = None, tipo: str = None):
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "inventario": inventario,
        "mensaje": mensaje,
        "tipo": tipo
    })

@app.post("/comprar")
async def comprar_prenda(codigo: str = Form(...)):
    codigo = codigo.upper().strip()
    if codigo not in inventario:
        return RedirectResponse(url="/?mensaje=❌ Código no encontrado&tipo=error", status_code=303)
    
    if inventario[codigo]['stock'] <= 0:
        return RedirectResponse(url="/?mensaje=❌ Stock agotado para este producto&tipo=error", status_code=303)
    
    # Restar 1 al stock
    nombre_prenda = inventario[codigo]['nombre']
    inventario[codigo]['stock'] -= 1
    mensaje = f"✅ ¡Gracias! Compraste {nombre_prenda}. Stock restante: {inventario[codigo]['stock']}"
    return RedirectResponse(url=f"/?mensaje={mensaje}&tipo=exito", status_code=303)