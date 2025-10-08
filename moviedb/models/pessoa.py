import uuid

from flask_login import UserMixin
from sqlalchemy import Column, String, Uuid, Text, ForeignKey, Date
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Pessoa(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "pessoa"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(100), nullable=False)
    nacionalidade = Column(String(255), nullable=False)
    dataNascimento = Column(Date, nullable=False)
    biografia = Column(String(255), nullable=False)
    foto_base64 = Column(Text, nullable=True, default=None)
    idSexo = Column(Uuid(as_uuid=True), ForeignKey("sexo.id"))

    sexo = relationship("sexo", back_populates="pessoas")
    participacoes = relationship("participacao", back_populates="pessoa")




