import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String, Boolean, Integer, ForeignKey, DATETIME, DECIMAL
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Avaliacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "avaliacao"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nota = Column(DECIMAL(precision=10, scale=2), nullable=False)
    dataAvaliacao = Column(DATETIME)
    comentario = Column(String(255))
    recomenda = Column(Boolean, default=False, nullable=False)
    idFilme = Column(Integer, ForeignKey('filme.id'), nullable=False)
    idPessoa = Column(Integer, ForeignKey('pessoa.id'), nullable=False)

    pessoa = relationship("Pessoa", back_populates="avaliacoes")
    filme = relationship("Filme", back_populates="avaliacoes")