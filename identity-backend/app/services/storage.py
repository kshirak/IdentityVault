import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = "uploads"

def save_file(file, subfolder):
    folder_path = os.path.join(UPLOAD_FOLDER, subfolder)
    os.makedirs(folder_path, exist_ok=True)

    filename = secure_filename(file.filename)
    path = os.path.join(folder_path, filename)

    file.save(path)
    return path