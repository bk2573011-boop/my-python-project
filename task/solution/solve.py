import zipfile
import tarfile
import os

zip_path = "/app/data/archive.zip"
out_dir = "/app/output"
os.makedirs(out_dir, exist_ok=True)
extract_dir = "/tmp/extracted"

if os.path.exists(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

ext_map = {
    ".txt": os.path.join(out_dir, "text_files.tar.gz"),
    ".jpg": os.path.join(out_dir, "image_files.tar.gz"),
    ".csv": os.path.join(out_dir, "data_files.tar.gz")
}

for ext, tar_path in ext_map.items():
    with tarfile.open(tar_path, "w:gz") as tar:
        if os.path.exists(extract_dir):
            for root, _, files in os.walk(extract_dir):
                for f in files:
                    if f.endswith(ext):
                        full_p = os.path.join(root, f)
                        tar.add(full_p, arcname=f)
