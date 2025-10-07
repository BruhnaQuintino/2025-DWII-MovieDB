import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Boolean, String

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Genero(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "genero"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(60), nullable=False)
    descricao = Column(String(255), nullable=False)
    ativo = Column(Boolean, nullable=False, default=False)
