import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Pessoa(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "pessoa"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulo_original = Column(String)
    titulo_nacional = Column(String)
    descricao = Column(String)

