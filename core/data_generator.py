import pandas as pd
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATASET_PATH = DATA_DIR / "student_performance.csv"


def generate_dataset():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if DATASET_PATH.exists():
        return DATASET_PATH

    np.random.seed(42)

    students = 500

    attendance = np.random.randint(40, 101, students)

    study_hours = np.random.uniform(0.5, 10, students)

    previous_score = np.random.uniform(30, 100, students)

    assignments = np.random.uniform(20, 101, students)

    sleep_hours = np.random.uniform(3, 10, students)

    noise = np.random.normal(0, 5, students)

    performance = (
        attendance * 0.20
        + study_hours * 3.5
        + previous_score * 0.35
        + assignments * 0.20
        + sleep_hours * 1.5
        + noise
    )

    performance = np.clip(performance, 0, 100)

    dataset = pd.DataFrame({

        "attendance": attendance,

        "study_hours": study_hours,

        "previous_score": previous_score,

        "assignments": assignments,

        "sleep_hours": sleep_hours,

        "performance": performance

    })

    dataset.to_csv(DATASET_PATH, index=False)

    return DATASET_PATH