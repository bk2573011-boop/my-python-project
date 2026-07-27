import os

def test_outputs():
    outputs = [
        "/tmp/output/text_files.tar.gz",
        "/tmp/output/image_files.tar.gz",
        "/tmp/output/data_files.tar.gz"
    ]
    for filepath in outputs:
        assert os.path.exists(filepath), f"Missing expected output: {filepath}"
