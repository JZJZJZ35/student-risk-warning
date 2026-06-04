import argparse
import pandas as pd
import joblib


MODEL_PATH = "student_risk_warning_model_from_script.pkl"


def parse_args():
    parser = argparse.ArgumentParser(description="学生学业高风险预测工具")

    parser.add_argument("--study", type=float, required=True, help="学习时长，不能为负数")
    parser.add_argument("--sleep", type=float, required=True, help="睡眠时长，不能为负数")
    parser.add_argument("--stress", type=float, required=True, help="压力评分，范围 1-10")
    parser.add_argument("--gender", type=str, required=True, choices=["男", "女"], help="性别，只能是 男 或 女")
    parser.add_argument("--grade", type=str, required=True, choices=["研一", "研二", "研三"], help="年级，只能是 研一、研二、研三")
    parser.add_argument("--threshold", type=float, default=0.5, help="高风险判断阈值，默认0.5")
    return parser.parse_args()


def validate_args(args):
    if args.study < 0:
        raise ValueError("学习时长不能为负数")

    if args.sleep < 0:
        raise ValueError("睡眠时长不能为负数")

    if args.stress < 1 or args.stress > 10:
        raise ValueError("压力评分必须在 1 到 10 之间")
    
    if args.threshold < 0 or args.threshold > 1:
        raise ValueError("阈值必须在 0 到 1 之间")


def load_model(model_path):
    return joblib.load(model_path)

def build_student_df(args):
    return pd.DataFrame({
        "学习时长": [args.study],
        "睡眠时长": [args.sleep],
        "压力评分": [args.stress],
        "性别": [args.gender],
        "年级": [args.grade]
    })


def predict_risk(model, student_df, threshold):
    risk_probability = model.predict_proba(student_df)[:, 1][0]
    prediction = 1 if risk_probability >= threshold else 0
    return prediction, risk_probability


def print_result(student_df, prediction, risk_probability, threshold):
    print("新学生信息：")
    print(student_df)

    print(f"预测类别：{prediction}")
    print(f"高风险概率：{risk_probability * 100:.2f}%")
    print(f"当前阈值：{threshold}")

    if prediction == 1:
        print("结论：该学生存在较高学业风险")
    else:
        print("结论：该学生暂未被判定为高风险")


def main():
    args = parse_args()
    validate_args(args)

    model = load_model(MODEL_PATH)
    student_df = build_student_df(args)
    prediction, risk_probability = predict_risk(model, student_df, args.threshold)

    print_result(student_df, prediction, risk_probability, args.threshold)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"输入错误：{e}")
