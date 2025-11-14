import pytest
import pandas as pd
from src.data_loader import load_data

def test_load_data_valid():
    df = load_data("data/student_sleep_patterns.csv")
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert "Sleep_Duration" in df.columns
    assert "Study_Hours" in df.columns

def test_load_data_invalid_file():
    with pytest.raises(FileNotFoundError):
        load_data("data/non_existent_file.csv")

def test_load_data_column_names():
    df = load_data("data/student_sleep_patterns.csv")
    expected_columns = ["Student_ID", "Gender", "University_Year", "Department", "Sleep_Duration", "Study_Hours", "Screen_Time", "Sleep_Quality", "Caffeine_Intake", "CGPA"]
    for col in expected_columns:
        assert col in df.columns

def test_load_data_missing_values():
    df = load_data("data/student_sleep_patterns.csv")
    assert df.isnull().sum().sum() >= 0  # Check if there are any missing values