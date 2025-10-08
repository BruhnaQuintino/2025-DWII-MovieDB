import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Date, String, DECIMAL, Integer, ForeignKey, DATETIME
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Participacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "participacao"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    inicioTrabalho = Column(Date, nullable=False)
    fimTranalho = Column(Date, nullable=False)
    remuneracao = Column(DECIMAL(precision=10, scale=2), nullable=False)
    observacoes = Column(String(100), nullable=False)
    idPessoa = Column(Uuid(as_uuid=True), ForeignKey("pessoa.id"), nullable=False)
    idFilme = Column(Uuid(as_uuid=True), ForeignKey("filme.id"), nullable=False)
    idFuncaoTecnica = Column(Uuid(as_uuid=True), ForeignKey("funcaotecnica.id"), nullable=False)

    pessoa = relationship("Pessoa", back_populates="participacoes")
    filme = relationship("Filme", back_populates="participacoes")
    funcao = relationship("FuncaoTecnica", back_populates="participacoes")