from flask import Blueprint, request, jsonify
from app.models import User, Identity
from app import db
from app.services.hashing import generate_hash
from app.services.storage import save_file

kyc_bp = Blueprint("kyc", __name__)

# 🔹 Test route
@kyc_bp.route("/test")
def test():
    return {"message": "Backend working"}

# 🔹 KYC Verification
@kyc_bp.route("/verify", methods=["POST"])
def verify():
    try:
        name = request.form.get("name")
        dob = request.form.get("dob")
        id_number = request.form.get("id_number")

        document = request.files.get("document")
        face = request.files.get("face")

        if not all([name, dob, id_number, document, face]):
            return jsonify({"error": "Missing required fields"}), 400

        # Save files
        doc_path = save_file(document, "documents")
        face_path = save_file(face, "faces")

        # 🚀 Simulated face verification
        face_match = True

        if not face_match:
            return jsonify({"message": "Face mismatch"}), 400

        # Save user
        user = User(name=name, dob=dob, id_number=id_number)
        db.session.add(user)
        db.session.commit()

        # Generate hash identity
        hash_id = generate_hash(name, dob, id_number)

        identity = Identity(user_id=user.id, hash_id=hash_id, verified=True)
        db.session.add(identity)
        db.session.commit()

        print("FORM:", request.form)
        print("FILES:", request.files)

        return jsonify({
            "message": "Verified successfully",
            "hash": hash_id,
            "user_id": user.id
        })
    
    

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
