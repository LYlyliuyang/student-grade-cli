import json
import os

import student_grade_cli


def setup_temp_data(tmp_path, monkeypatch):
    """把数据文件放到临时目录，避免影响项目中的真实数据。"""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(student_grade_cli, "DATA_FILE", "grades.json")


def test_save_and_load_data(tmp_path, monkeypatch):
    setup_temp_data(tmp_path, monkeypatch)

    students = [
        {"id": "2024001", "name": "刘洋", "score": 88.0}
    ]
    student_grade_cli.save_data(students)

    result = student_grade_cli.load_data()
    assert result == students


def test_calculate_average(capsys):
    students = [
        {"id": "2024001", "name": "刘洋", "score": 80.0},
        {"id": "2024002", "name": "张三", "score": 90.0},
    ]

    student_grade_cli.calculate_average(students)
    output = capsys.readouterr().out

    assert "85.00" in output


def test_delete_student(tmp_path, monkeypatch):
    setup_temp_data(tmp_path, monkeypatch)

    students = [
        {"id": "2024001", "name": "刘洋", "score": 88.0},
        {"id": "2024002", "name": "张三", "score": 90.0},
    ]

    monkeypatch.setattr("builtins.input", lambda _: "2024001")
    student_grade_cli.delete_student(students)

    assert len(students) == 1
    assert students[0]["id"] == "2024002"
