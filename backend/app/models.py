from backend.app.extensions import db

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name_db = db.Column(db.String, unique=True, nullable=False)
    deadline_db = db.Column(db.String)
    description_db = db.Column(db.String)
    githubRepo_db = db.Column(db.String)
    amount_db = db.Column(db.Integer)
    BTCwallet_db = db.Column(db.String)