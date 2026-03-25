from pydantic import BaseModel, Field
from typing import Optional

# Modelo completo (POST / PUT)
class UsuarioBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50,
                        description="Nombre del usuario")
    edad: int   = Field(..., ge=0, le=120,
                        description="Edad válida entre 0 y 120")

# Modelo parcial (PATCH) — todos los campos son opcionales
class UsuarioPatch(BaseModel):
    nombre: Optional[str] = Field(None, min_length=3, max_length=50)
    edad:   Optional[int] = Field(None, ge=0, le=120)