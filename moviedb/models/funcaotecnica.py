import uuid


from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String, Boolean

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Funcaotecnica(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "funcaotecnica"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(255), nullable=False, unique=True, index=True)
    categoria = Column(String(255), nullable=False, unique=True, index=True)
    descricao = Column(String(255), nullable=False, unique=True, index=True)
    ativa= Column(Boolean, nullable=False, unique=True, index=True)
