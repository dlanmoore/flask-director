import os
from flask import Flask, redirect, render_template, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import InputRequired, Length, Regexp, URL

# Retrieve the full path from where the file is
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Store database in data directory
DATABASE_PATH = os.environ.get("DATABASE_PATH", os.path.join(BASE_DIR, "database.db"))

# Create a new Flask application and set the Flask configurations
# SQLALCHEMY_DATABASE_URI: where SQLAlchemy stores and accesses the DB
# SQLALCHEMY_TRACK_MODIFICATIONS: do not store any modifications in memory
app = Flask(__name__)
app.config.update(
    SQLALCHEMY_DATABASE_URI=f"sqlite:///{os.path.join(BASE_DIR, 'database.db')}",
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
)

# Initialise SQLAlchemy as DB for Flask
db = SQLAlchemy(app)

# Define constant variables
MAX_ALIAS_LENGTH = 50
MIN_ALIAS_LENGTH = 1
MAX_URL_LENGTH = 2048
MIN_URL_LENGTH = 1

"""
URL DATABASE SCHEMA
db.Model = Inherits from the Database Model for SQLAlchemy
id = Creates an automatically incrementing primary key (int)
alias = Must conform to MAX_ALIAS_LENGTH, no duplicates, cannot be NULL
url = Must conform to MAX_URL_LENGTH, cannot be NULL
"""
class URLModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    alias = db.Column(db.String(MAX_ALIAS_LENGTH), unique=True, index=True, nullable=False)
    url = db.Column(db.String(MAX_URL_LENGTH), nullable=False)

class CreateLinkForm(FlaskForm):
    url = StringField(
        "URL",
        validators=[
            InputRequired(),
            Length(min=MIN_URL_LENGTH, max=MAX_URL_LENGTH),
            URL(),
        ],
        filters=[lambda value: value.strip() if value else value],
        render_kw={
            "placeholder": "Full URL",
            "maxlength": MAX_URL_LENGTH,
        },
    )
    alias = StringField(
        "URL Alias",
        validators=[
            InputRequired(),
            Length(min=MIN_ALIAS_LENGTH, max=MAX_ALIAS_LENGTH),
            Regexp(
                r"^[A-Za-z0-9_-]+$",
                message="URL alias may only contain letters, numbers, underscores, and dashes.",
            ),
        ],
        filters=[lambda value: value.strip() if value else value],
        render_kw={
            "placeholder": "Link Alias",
            "maxlength": MAX_ALIAS_LENGTH,
        },
    )
    submit = SubmitField("Create Link")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/create")
def create():
    return render_template("create.html")

@app.route("/visit/<alias>")
def visit(alias):
    return redirect("")