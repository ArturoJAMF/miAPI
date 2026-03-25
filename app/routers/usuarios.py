from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session

from app.models.usuario import UsuarioBase, UsuarioPatch
from app.data.db import get_db
from app.data.usuario import Usuario as usuarioDB
from app.security.auth import verificar_Peticion

router = APIRouter(prefix="/v1/usuarios", tags=["CRUD HTTP"])


# ─── GET todos ───────────────────────────────────────────────
@router.get("/", status_code=status.HTTP_200_OK)
async def consulta_usuarios(db: Session = Depends(get_db)):
    lista = db.query(usuarioDB).all()
    return {
        "status": "200",
        "total": len(lista),
        "usuarios": lista
    }


# ─── GET por ID ──────────────────────────────────────────────
@router.get("/{id}", status_code=status.HTTP_200_OK)
async def consulta_usuario_id(id: int, db: Session = Depends(get_db)):
    usuario = db.query(usuarioDB).filter(usuarioDB.id == id).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Usuario con id {id} no encontrado")
    return {
        "status": "200",
        "usuario": usuario
    }


# ─── POST ────────────────────────────────────────────────────
@router.post("/", status_code=status.HTTP_201_CREATED)
async def agregar_usuario(usuarioP: UsuarioBase, db: Session = Depends(get_db)):
    nuevo = usuarioDB(nombre=usuarioP.nombre, edad=usuarioP.edad)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {
        "mensaje": "Usuario agregado",
        "datos": nuevo,
        "status": "201"
    }


# ─── PUT (reemplazo total) ────────────────────────────────────
@router.put("/{id}", status_code=status.HTTP_200_OK)
async def actualizar_usuario(id: int, usuarioP: UsuarioBase,
                              db: Session = Depends(get_db)):
    usuario = db.query(usuarioDB).filter(usuarioDB.id == id).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Usuario con id {id} no encontrado")
    usuario.nombre = usuarioP.nombre
    usuario.edad   = usuarioP.edad
    db.commit()
    db.refresh(usuario)
    return {
        "mensaje": "Usuario actualizado (PUT)",
        "datos": usuario
    }


# ─── PATCH (actualización parcial) ───────────────────────────
@router.patch("/{id}", status_code=status.HTTP_200_OK)
async def actualizar_parcial_usuario(id: int, usuarioP: UsuarioPatch,
                                      db: Session = Depends(get_db)):
    usuario = db.query(usuarioDB).filter(usuarioDB.id == id).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Usuario con id {id} no encontrado")
    # Solo actualiza los campos que vienen en el body
    if usuarioP.nombre is not None:
        usuario.nombre = usuarioP.nombre
    if usuarioP.edad is not None:
        usuario.edad = usuarioP.edad
    db.commit()
    db.refresh(usuario)
    return {
        "mensaje": "Usuario actualizado (PATCH)",
        "datos": usuario
    }


# ─── DELETE ──────────────────────────────────────────────────
@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def eliminar_usuario(id: int,
                            usuarioAuth: str = Depends(verificar_Peticion),
                            db: Session = Depends(get_db)):
    usuario = db.query(usuarioDB).filter(usuarioDB.id == id).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Usuario con id {id} no encontrado")
    db.delete(usuario)
    db.commit()
    return {
        "mensaje": f"Usuario eliminado por {usuarioAuth}",
        "datos": usuario
    }