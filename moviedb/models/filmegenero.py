import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Boolean, Integer, ForeignKey
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Filmegenero(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "filmegenero"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    generoPrincipal = Column(Boolean, nullable=False)
    idFilme = Column(Integer, ForeignKey('filme.id'), nullable=False)
    idGenero = Column(Integer, ForeignKey('genero.id'), nullable=False)

    filme = relationship("Filme", back_populates="generos")
    genero = relationship("Genero", back_populates="filmes")
