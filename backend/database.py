from flask import Flask
from flask_pymongo import PyMongo

# Initialize the PyMongo object
mongo = PyMongo()

def init_db(app: Flask):
    mongo.init_app(app)

def get_db():
    return mongo.db
