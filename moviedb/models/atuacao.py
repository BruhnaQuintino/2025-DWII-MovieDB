import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Boolean, Double, String, INT, DECIMAL, Integer, ForeignKey
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Atuacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "atuacao"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    papel = Column(String(100), nullable=False)
    protagonista = Column(Boolean, default=False, nullable=False)
    creditado = Column(Boolean, default=False, nullable=False)
    cache = Column(DECIMAL(precision=10, scale=2), nullable=False)
    tempoTela = Column(Integer, nullable=False)
    idAtor = Column(Uuid(as_uuid=True), ForeignKey("ator.id"), nullable=False)
    idFilme = Column(Uuid(as_uuid=True), ForeignKey("filme.id"), nullable=False)

    ator = relationship("ator", back_populates="atuacoes")
    filme = relationship("filme", back_populates="atuacoes")
