from project import start
from project import collect_data
import csv
import tempfile
import os
from project import write_data

def test_start(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2")
    assert start() == 2

def test_collect_data():
    fake_inputs = iter([
        "100",
        "2",
        "Jeans",
        "2025-07-18"
    ])

    result = collect_data(input_func=lambda _: next(fake_inputs))

    assert result == {
        "amount": 100.0,
        "category": "Clothes",
        "description": "Jeans",
        "date": "2025-07-18"
    }


def test_write_data():

    data = {
        "amount": 100.0,
        "category": "Food",
        "description": "Lunch",
        "date": "2025-07-18"
    }


    temp_file = tempfile.NamedTemporaryFile(mode='w+', delete=False, newline='')
    file_name = temp_file.name
    temp_file.close()

    try:

        write_data(data, filename=file_name)


        with open(file_name, newline='') as file:
            reader = csv.DictReader(file)
            rows = list(reader)


            assert reader.fieldnames == ["amount", "category", "description", "date"]
            assert len(rows) == 1
            assert rows[0] == {
                "amount": "100.0",
                "category": "Food",
                "description": "Lunch",
                "date": "2025-07-18"
            }

    finally:

        os.remove(file_name)




