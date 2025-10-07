import uuid


from flask_login import UserMixin
from sqlalchemy import Uuid, Column, String, Double, INT, Boolean, Text,

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Filme(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "filme"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulooriginal = Column(String(255), nullable=False, unique=True, index=True)
    titulonacional = Column(String(255), nullable=False, unique=True, index=True)
    anolancamento = Column (INT, nullable=False, unique=True, index=True)
    lancamento = Column(String(255), nullable=False, unique=True, index=True)
    duracao = Column (INT, nullable=False, unique=True, index=True)
    sinopse = Column(String(255), nullable=False, unique=True, index=True)
    orcamento = Column(Double, nullable=False, unique=True, index=True)
    faturamentolancamento = Column (Double, nullable=False, unique=True, index=True)
    posterprincipal = Column (Boolean, nullable=False, unique=True, index=True)
    linktrailer = Column (String(255), nullable=False, unique=True, index=True)

    com_foto = Column(Boolean, default=False, server_default='false')
    foto_base64 = Column(Text, nullable=True, default=None)
    avatar_base64 = Column(Text, nullable=True, default=None)
    foto_mime = Column(String(32), nullable=True, default=None)







