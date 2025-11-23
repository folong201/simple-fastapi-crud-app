
from mongoengine import Document, StringField, FloatField, IntField

class Product(Document):
    meta = {"collection": "products"}
    name = StringField(required=True, max_length=200)
    description = StringField()
    price = FloatField(required=True)
    in_stock = IntField(default=0)