import pandas as pd
import joblib
from datetime import datetime
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


DATA_FILE = "survey_data.csv"
MODEL_FILE = "student_risk_warning_model_from_script.pkl"
RISK_RESULT_FILE = "student_risk_prediction_results_from_script.xlsx"

FEATURE_COLUMNS = ["学习时长", "睡眠时长", "压力评分", "性别", "年级"]
NUMERIC_FEATURES = ["学习时长", "睡眠时长", "压力评分"]
CATEGORY_FEATURES = ["性别", "年级"]
TARGET_COLUMN = "高风险"

TEST_SIZE = 0.3
RANDOM_STATE = 42

RISK_RESULT_COLUMNS = [
    "学生ID",
    "性别",
    "年级",
    "学习时长",
    "睡眠时长",
    "压力评分",
    "成绩",
    "高风险",
    "预测高风险",
    "高风险概率",
]


def load_data(file_path):
    return pd.read_csv(file_path)


def create_target(df):
    df = df.copy()
    df[TARGET_COLUMN] = df["成绩"].apply(lambda x: 1 if x < 75 else 0)
    return df


def print_data_preview(df):
    print("数据读取成功")
    print(df.head())
    print()


def get_features_and_target(df):
    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]
    return X, y


def build_pipeline():
    preprocess = ColumnTransformer([
        ("category", OneHotEncoder(), CATEGORY_FEATURES),
        ("numeric", "passthrough", NUMERIC_FEATURES),
    ])

    pipe = Pipeline([
        ("preprocess", preprocess),
        ("model", LogisticRegression()),
    ])

    return pipe


def split_data(X, y):
    return train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )


def train_model(X_train, y_train):
    model = build_pipeline()
    model.fit(X_train, y_train)
    return model


def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    matrix = confusion_matrix(y_test, y_pred)
    report = classification_report(y_test, y_pred, zero_division=0)

    print("真实结果：")
    print(y_test.values)

    print("预测结果：")
    print(y_pred)

    print(f"准确率：{accuracy * 100:.2f}%")

    print("混淆矩阵：")
    print(matrix)

    print("分类报告：")
    print(report)

    return y_pred, accuracy, matrix, report


def generate_risk_list(df, model):
    X = df[FEATURE_COLUMNS]

    risk_prob = model.predict_proba(X)[:, 1]
    risk_pred = model.predict(X)

    result = df.copy()
    result["预测高风险"] = risk_pred
    result["高风险概率"] = risk_prob

    result = result.sort_values("高风险概率", ascending=False)
    return result


def save_risk_list(risk_result, file_path):
    output_path = Path(file_path)

    try:
        risk_result.to_excel(output_path, index=False)
    except PermissionError:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = output_path.with_name(f"{output_path.stem}_{timestamp}{output_path.suffix}")
        risk_result.to_excel(output_path, index=False)
        print(f"原文件被占用，已另存为：{output_path}")

    print(f"高风险预警名单已生成：{output_path}")
    print(risk_result[RISK_RESULT_COLUMNS])


def save_model(model, file_path):
    joblib.dump(model, file_path)
    print(f"模型已保存：{file_path}")


def main():
    df = load_data(DATA_FILE)
    df = create_target(df)
    print_data_preview(df)

    X, y = get_features_and_target(df)
    X_train, X_test, y_train, y_test = split_data(X, y)

    model = train_model(X_train, y_train)
    evaluate_model(model, X_test, y_test)

    risk_result = generate_risk_list(df, model)
    save_risk_list(risk_result, RISK_RESULT_FILE)
    save_model(model, MODEL_FILE)


if __name__ == "__main__":
    main()
