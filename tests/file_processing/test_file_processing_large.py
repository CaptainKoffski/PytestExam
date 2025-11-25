from app.file_processing import count_lines

def test_count_lines_large(tmp_path):
    file_path = tmp_path / "file2.txt"
    file_path.write_text("a\n" * 1000)
    assert count_lines(file_path) == 1000