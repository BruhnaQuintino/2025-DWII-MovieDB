import uuid


from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Sexo(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "sexo"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(255), nullable=False, unique=True, index=True)
    idpessoa = Column(String(255), nullable=False, unique=True, index=True)

    def __init__(self, nome, idpessoa):
        self.nome = nome
        self.idpessoa = idpessoa
        def __repr__(self):
        return "<Sexo {}>".format(self.nome)

    def __repr__(self):
        return "<Sexo {}>".format(self.nome)

    def __str__(self):
        return "<Sexo {}>".format(self.nome)
    def __eq__(self, other):
        return self.idpessoa == other.idpessoa

