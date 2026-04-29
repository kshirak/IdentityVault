from flask import Blueprint, request, jsonify
from app.models import User, Identity, Consent, Application, AccessLog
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
    data = request.json

    identity = Identity.query.filter_by(user_id=data["user_id"]).first()

    if not identity:
        return jsonify({"error": "Identity not found"}), 404

    log = AccessLog(
        user_id=data["user_id"],
        app_id=data["app_id"],
        action="identity_shared",
        timestamp=datetime.now()
    )

    db.session.add(log)
    db.session.commit()

    return jsonify({
        "message": "KYC completed using existing identity",
        "hash": identity.hash_id
    })