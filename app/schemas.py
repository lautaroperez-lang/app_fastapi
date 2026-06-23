#  Corregido: BaseModel (con 'e', no 'Modal')
from pydantic import BaseModel

class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    categoria_id: int

#  Corregido: Nombre en Mayúscula (ProductoResponse) para que coincida con tu main.py
class ProductoResponse(ProductoCreate):
    id: int 
    
    #  Corregido: Config en Mayúscula y usando from_attributes (Pydantic V2)
    # Si tu profe usa una versión vieja, puedes dejar orm_mode = True, 
    # pero hoy en día se usa from_attributes = True
    class Config:
        from_attributes = True


#  Corregido: BaseModel (con 'e')
class CategoriaBase(BaseModel):
    nombre: str

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaResponse(CategoriaBase):
    id: int 

    #  Corregido: Config en Mayúscula y from_attributes
    class Config:
        from_attributes = True