from app.file_processing import count_lines

def test_count_lines_simple(tmp_path):
    file_path = tmp_path / "file1.txt"
    file_path.write_text("one\ntwo\nthree\n")
    assert count_lines(file_path) == 3