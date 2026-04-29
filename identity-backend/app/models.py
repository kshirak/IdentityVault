from app.extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    dob = db.Column(db.String(50))
    id_number = db.Column(db.String(100))

class Identity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    hash_id = db.Column(db.String(256))
    verified = db.Column(db.Boolean)

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    type = db.Column(db.String(50))

class Consent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    app_id = db.Column(db.Integer)
    shared_fields = db.Column(db.String(200))
    status = db.Column(db.String(20))
    timestamp = db.Column(db.DateTime)

class AccessLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    app_id = db.Column(db.Integer)
    action = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime)

class FinancialProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)

    income = db.Column(db.Integer)
    credit_score = db.Column(db.Integer)
    monthly_spending = db.Column(db.Integer)

    risk_level = db.Column(db.String(20))