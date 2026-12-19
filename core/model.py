import joblib
import pandas as pd

from pathlib import Path

from sklearn.ensemble import RandomForestRegressor

from sklearn.model_selection import train_test_split

from sklearn.metrics import mean_absolute_error, r2_score

from core.data_generator import generate_dataset


BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "student_model.pkl"

FEATURES = [

    "attendance",

    "study_hours",

    "previous_score",

    "assignments",

    "sleep_hours"

]


def train_model():

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    dataset_path = generate_dataset()

    data = pd.read_csv(dataset_path)

    X = data[FEATURES]

    y = data["performance"]

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42

    )

    model = RandomForestRegressor(

        n_estimators=150,

        random_state=42,

        max_depth=10

    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    r2 = r2_score(y_test, predictions)

    joblib.dump(model, MODEL_PATH)

    return {

        "mae": round(mae, 2),

        "r2": round(r2, 3)

    }


def load_model():

    if not MODEL_PATH.exists():

        train_model()

    return joblib.load(MODEL_PATH)


def predict_performance(student_data):

    model = load_model()

    input_data = pd.DataFrame(

        [student_data],

        columns=FEATURES

    )

    prediction = model.predict(input_data)[0]

    prediction = max(0, min(100, prediction))

    return round(float(prediction), 2)


def get_performance_category(score):

    if score >= 85:

        return "Excellent"

    elif score >= 70:

        return "Good"

    elif score >= 50:

        return "Average"

    else:

        return "Needs Improvement"