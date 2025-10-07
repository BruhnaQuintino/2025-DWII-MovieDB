import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Double, Date, String, Boolean

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Avaliacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "avaliacao"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nota = Column(Double, nullable=False)
    dataavaliacao = Column(Date, nullable=False)
    comentario = Column(String, nullable=False)
    recomenda = Column(Boolean, nullable=False)