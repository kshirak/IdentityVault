
def verify_faces(image1_path, image2_path):
    img1 = face_recognition.load_image_file(image1_path)
    img2 = face_recognition.load_image_file(image2_path)

    enc1 = face_recognition.face_encodings(img1)
    enc2 = face_recognition.face_encodings(img2)

    if not enc1 or not enc2:
        return False

    result = face_recognition.compare_faces([enc1[0]], enc2[0])
    return result[0]