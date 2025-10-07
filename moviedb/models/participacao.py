import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Date, Double, String

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Participacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "participacao"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    iniciotrabalho = Column(Date, nullable=False)
    fimtrabalho = Column(Date, nullable=False)
    remuneracao = Column(Double, nullable=False)
    observacoes = Column(String, nullable=False)