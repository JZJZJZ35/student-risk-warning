# 第一个模型项目：学业风险预测

本项目使用学生问卷数据，训练一个学业高风险预测模型。模型根据学习时长、睡眠时长、压力评分、性别和年级，预测学生是否存在较高学业风险。

## 项目目标

本项目将成绩低于 75 分的学生定义为高风险学生：

```text
高风险 = 1：成绩 < 75
高风险 = 0：成绩 >= 75
```

模型输出两类结果：

```text
预测类别：0 或 1
高风险概率：模型认为该学生属于高风险的概率
```

## 文件说明

```text
survey_data.csv
原始问卷数据。

student_risk_warning.py
训练脚本，用于读取数据、训练模型、评估模型、生成高风险名单、保存模型。

predict_student_risk.py
预测脚本，用于加载训练好的模型，并预测一个新学生的高风险概率。

student_risk_warning_model_from_script.pkl
训练脚本生成的模型文件。

student_risk_prediction_results_from_script.xlsx
训练脚本生成的全体学生高风险预测结果表。

student_risk_warning_report.md
项目分析报告。
```

## 环境依赖

需要安装以下 Python 库：

```powershell
python -m pip install pandas scikit-learn openpyxl joblib
```

检查 Python 是否可用：

```powershell
python --version
```

## 推荐运行顺序

第一次运行项目时，建议按下面顺序执行：

```text
1. 先运行 student_risk_warning.py
   作用：训练模型，并生成模型文件。

2. 再运行 predict_student_risk.py
   作用：加载已经训练好的模型，预测一个新学生是否高风险。
```

注意：如果还没有生成模型文件，预测脚本可能无法正常运行。

## 训练模型

在本项目文件夹中打开终端，运行：

```powershell
python student_risk_warning.py
```

这个脚本不需要你在命令后面输入学生信息，它会自动读取当前文件夹中的 `survey_data.csv`。

训练脚本会执行以下步骤：

```text
1. 读取 survey_data.csv
2. 根据成绩创建“高风险”标签
3. 使用学习时长、睡眠时长、压力评分、性别、年级作为特征
4. 使用 OneHotEncoder 处理性别和年级
5. 使用 LogisticRegression 训练分类模型
6. 输出准确率、混淆矩阵和分类报告
7. 生成高风险预测结果 Excel
8. 保存模型文件
```

训练脚本输出文件：

```text
student_risk_prediction_results_from_script.xlsx
student_risk_warning_model_from_script.pkl
```

## 预测新学生

预测脚本使用命令行参数输入一个新学生的信息。

命令格式：

```powershell
python predict_student_risk.py --study 学习时长 --sleep 睡眠时长 --stress 压力评分 --gender 性别 --grade 年级
```

示例：预测一个高风险学生

```powershell
python predict_student_risk.py --study 3 --sleep 5 --stress 8 --gender 男 --grade 研二
```

示例：预测一个低风险学生

```powershell
python predict_student_risk.py --study 7 --sleep 8 --stress 4 --gender 女 --grade 研一
```

## 输入参数说明

```text
--study
学习时长，数字，不能为负数。

--sleep
睡眠时长，数字，不能为负数。

--stress
压力评分，数字，范围为 1 到 10。

--gender
性别，只能输入 男 或 女。

--grade
年级，只能输入 研一、研二、研三。

--threshold
高风险判断阈值，可选参数，默认值为 0.5。
```

## 自定义预警阈值

默认情况下：

```text
高风险概率 >= 0.5 -> 预测为高风险
高风险概率 < 0.5 -> 预测为非高风险
```

在学业预警场景中，如果希望减少漏报，可以降低阈值。例如：

```powershell
python predict_student_risk.py --study 4 --sleep 5 --stress 7 --gender 男 --grade 研一 --threshold 0.3
```

阈值降低后，模型会更敏感，更容易把学生判定为高风险，但误报也可能增加。

## 输出结果说明

预测脚本会输出：

```text
新学生信息
预测类别
高风险概率
当前阈值
文字结论
```

输出示例：

```text
预测类别：1
高风险概率：76.49%
当前阈值：0.5
结论：该学生存在较高学业风险
```

其中：

```text
预测类别 = 1：存在较高学业风险
预测类别 = 0：暂未被判定为高风险
```

## 查看帮助

可以运行：

```powershell
python predict_student_risk.py --help
```

查看所有参数说明。

## 注意事项

本项目使用的是模拟数据，样本量较小，因此模型结果只适合用于 Python 和数据科学流程练习，不能直接用于真实学业预警决策。

如果真实使用，需要更多样本、更严格的数据清洗、模型验证和业务审核。
