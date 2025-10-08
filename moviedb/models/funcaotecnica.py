import uuid


from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String, Boolean

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Funcaotecnica(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "funcaotecnica"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(100), nullable=False)
    categoria = Column(String(100), nullable=False)
    descricao = Column(String(255), nullable=False)
    ativa = Column(Boolean, default=False, nullable=False)
