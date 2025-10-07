import uuid

from flask_login import UserMixin
from  sqlalchemy import Column, String, Uuid, Date, Boolean, Text

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Pessoa(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "pessoa"


    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(60), nullable=False)
    nacionalidade = Column(String(60), nullable=False)
    nascimento = Column(Date, nullable=False)
    biografia = Column(String(60), nullable=False)

    com_foto = Column(Boolean, default=False, server_default='false')
    foto_base64 = Column(Text, nullable=True, default=None)
    avatar_base64 = Column(Text, nullable=True, default=None)
    foto_mime = Column(String(32), nullable=True, default=None)





