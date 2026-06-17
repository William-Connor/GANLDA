
import pandas as pd
from sklearn.metrics import roc_curve, auc, precision_recall_curve, accuracy_score, precision_score, recall_score, f1_score

import matplotlib.pyplot as plt



# 加载 Excel 文件
df = pd.read_excel('CapsNet-LDA.xlsx')

# 提取标签和预测值列的数据
labels = df['Label']
predictions = df['Prediction']

# # 计算 ROC 曲线数据
# fpr, tpr, _ = roc_curve(labels, predictions)
# roc_auc = auc(fpr, tpr)
#
# # 绘制 ROC 曲线
# plt.figure()
# plt.plot(fpr, tpr, color='darkorange', lw=2, label='ROC curve (area = %0.2f)' % roc_auc)
# plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
# plt.xlim([0.0, 1.0])
# plt.ylim([0.0, 1.05])
# plt.xlabel('False Positive Rate')
# plt.ylabel('True Positive Rate')
# plt.title('Receiver Operating Characteristic')
# plt.legend(loc="lower right")
# plt.show()
#
# # 计算 PR 曲线数据
# precision, recall, _ = precision_recall_curve(labels, predictions)
# pr_auc = auc(recall, precision)
#
# # 绘制 PR 曲线
# plt.figure()
# plt.plot(recall, precision, color='darkorange', lw=2, label='PR curve (area = %0.2f)' % pr_auc)
# plt.xlim([0.0, 1.0])
# plt.ylim([0.0, 1.05])
# plt.xlabel('Recall')
# plt.ylabel('Precision')
# plt.title('Precision-Recall Curve')
# plt.legend(loc="lower left")
# plt.show()



# 计算 ROC 曲线数据
fpr, tpr, _ = roc_curve(labels, predictions)
roc_auc = auc(fpr, tpr)

# 计算 PR 曲线数据
precision, recall, _ = precision_recall_curve(labels, predictions)
pr_auc = auc(recall, precision)

# # 保存 ROC 曲线数据到 my_roc.txt
# with open('my_roc.txt', 'w') as f:
#     f.write('FPR\tTPR\n')
#     for fp_rate, tp_rate in zip(fpr, tpr):
#         f.write(f'{fp_rate}\t{tp_rate}\n')
#
# # 保存 PR 曲线数据到 my_pr.txt
# with open('my_pr.txt', 'w') as f:
#     f.write('Recall\tPrecision\n')
#     for rec, prec in zip(recall, precision):
#         f.write(f'{rec}\t{prec}\n')
#




# 计算 ACC、P、R 和 F1 分数
threshold = 0.5  # 二分类阈值
predicted_classes = [1 if p > threshold else 0 for p in predictions]
acc = accuracy_score(labels, predicted_classes)
p = precision_score(labels, predicted_classes)
r = recall_score(labels, predicted_classes)
f1 = f1_score(labels, predicted_classes)

# 输出结果
print(f'AUC: {roc_auc:.4f}')
print(f'AUPR: {pr_auc:.4f}')
print(f'ACC: {acc:.4f}')
print(f'Precision: {p:.4f}')
print(f'Recall: {r:.4f}')
print(f'F1 Score: {f1:.4f}')
