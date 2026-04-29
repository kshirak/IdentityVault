from flask import Blueprint, request, jsonify
from app.models import User, Identity, Consent, Application, AccessLog, FinancialProfile
from app import db
from datetime import datetime

wallet_bp = Blueprint("wallet", __name__)

# 🔹 Get Wallet
@wallet_bp.route("/wallet/<int:user_id>", methods=["GET"])
def get_wallet(user_id):
    user = User.query.get(user_id)
    identity = Identity.query.filter_by(user_id=user_id).first()

    if not user or not identity:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "name": user.name,
        "dob": user.dob,
        "verified": identity.verified,
        "hash": identity.hash_id
    })


# 🔹 Create Consent
@wallet_bp.route("/consent", methods=["POST"])
def create_consent():
    data = request.json

    consent = Consent(
        user_id=data["user_id"],
        app_id=data["app_id"],
        shared_fields=",".join(data["fields"]),
        status="approved",
        timestamp=datetime.now()
    )

    db.session.add(consent)
    db.session.commit()

    return jsonify({"message": "Consent recorded"})


# 🔹 Use Identity (Bank side)
@wallet_bp.route("/use-identity", methods=["POST"])
def use_identity():
    data = request.get_json(force=True)

    identity = Identity.query.filter_by(user_id=data["user_id"]).first()

    if not identity:
        return jsonify({"error": "Identity not found"}), 404

    financial = FinancialProfile.query.filter_by(user_id=data["user_id"]).first()

    log = AccessLog(
        user_id=data["user_id"],
        app_id=data["app_id"],
        action="identity_shared",
        timestamp=datetime.now()
    )

    db.session.add(log)
    db.session.commit()

    return jsonify({
        "message": "KYC + Financial verified",
        "hash": identity.hash_id,
        "credit_score": financial.credit_score if financial else None,
        "risk_level": financial.risk_level if financial else None
    })

@wallet_bp.route("/financial", methods=["POST"])
def create_financial():
    # 🔥 safer way to read JSON
    data = request.get_json(force=True)

    if not data:
        return {"error": "Invalid or missing JSON"}, 400

    user_id = data.get("user_id")
    income = data.get("income")
    credit_score = data.get("credit_score")
    monthly_spending = data.get("monthly_spending")

    if not all([user_id, income, credit_score, monthly_spending]):
        return {"error": "Missing fields"}, 400

    # Risk logic
    if credit_score > 700:
        risk = "Low"
    elif credit_score > 500:
        risk = "Medium"
    else:
        risk = "High"

    profile = FinancialProfile(
        user_id=user_id,
        income=income,
        credit_score=credit_score,
        monthly_spending=monthly_spending,
        risk_level=risk
    )

    db.session.add(profile)
    db.session.commit()

    return {
        "message": "Financial profile created",
        "risk": risk
    }