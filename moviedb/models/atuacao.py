import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Boolean, Double, String, INT

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Atuacao(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "atuacao"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    papel = Column(String, nullable=False)
    protagonista = Column(Boolean, nullable=False)
    creditado = Column(Boolean, nullable=False)
    cache = Column(Double, nullable=False)
    tempotela = Column(String, nullable=False)
