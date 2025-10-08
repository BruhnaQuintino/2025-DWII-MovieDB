import uuid


from flask_login import UserMixin
from sqlalchemy import Uuid, Column, String, Double, INT, Boolean, Text, DECIMAL, Integer
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Filme(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "filme"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulo_original = Column(String(255), nullable=False)
    titulo_nacional = Column(String(255), nullable=False)
    ano_lancamento = Column(Integer, nullable=False)
    duracao = Column(Integer, nullable=False)
    sinopse = Column(String(255), nullable=False)
    orcamento = Column(DECIMAL(precision=10, scale=2), nullable=False)
    faturamentoLancamento = Column(DECIMAL(precision=10, scale=2), nullable=False)
    posterPrincipal = Column(String, nullable=False)
    linkTrailer = Column(String(255), nullable=False)

    atuacoes = relationship("atuacao", back_populates="filme")
    participacoes = relationship("participacao", back_populates="filme")
    generos = relationship("filmeGenero", back_populates="filme")
    avaliacoes = relationship("avaliacao", back_populates="filme")







