import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Date, String, Boolean

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Usuario(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "usuario"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nomeusuario = Column(String(60), nullable=False)
    email = Column(String(60), nullable=False)
    senha = Column(String(60), nullable=False)
    datacadastro = Column(Date, nullable=False)
    ativo = Column(Boolean, nullable=False)