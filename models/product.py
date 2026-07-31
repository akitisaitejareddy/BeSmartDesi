from datetime import datetime
from . import db


class Product(db.Model):

    __tablename__ = "products"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(200),
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )

    cost = db.Column(
        db.Float,
        nullable=False
    )

    selling_price = db.Column(
        db.Float,
        nullable=False
    )

    profit_margin = db.Column(
        db.Float
    )

    opportunity_score = db.Column(
        db.Integer
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )