import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Ator(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "ator"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nomeartistico = Column(String(255), nullable=True, default=None)