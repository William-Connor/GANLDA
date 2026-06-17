# from sklearn.metrics import auc
# import pandas as pd
# import matplotlib.pyplot as plt
#
# # 读取文本文件，假定文件中的分隔符为制表符'\t'
# file_path = 'DMFLDA_auc_roc.txt'  # 使用上传的文件路径
#
# # 读取数据，假定第一行是头部信息
# data = pd.read_csv(file_path, sep='\t')
#
# # 计算AUC
# roc_auc = auc(data['FPR'], data['TPR'])
#
# # 打印AUC值
# print('AUC:', roc_auc)
#
# # 绘制ROC曲线
# plt.figure()
# plt.plot(data['FPR'], data['TPR'], color='darkorange', lw=2, label=f'ROC curve (area = {roc_auc:.2f})')
# plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
# plt.xlim([0.0, 1.0])
# plt.ylim([0.0, 1.05])
# plt.xlabel('False Positive Rate')
# plt.ylabel('True Positive Rate')
# plt.title('Receiver Operating Characteristic')
# plt.legend(loc="lower right")
# plt.show()
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import auc
#
# # 读取文本文件
# file_path = 'DMFLDA_auc_roc.txt'  # 请替换成你文件的实际路径
# data = pd.read_csv(file_path, delimiter='\t')
#
# # 获取FPR和TPR列
# fpr_values = data['FPR']
# tpr_values = data['TPR']
#
# # 绘制每对FPR和TPR的曲线
# plt.plot(fpr_values, tpr_values, label='ROC Curve')
#
# # 计算AUC
# roc_auc = auc(fpr_values, tpr_values)
# print('AUC:', roc_auc)
#
# # 添加图例和标签
# plt.legend()
# plt.xlabel('False Positive Rate')
# plt.ylabel('True Positive Rate')
# plt.title('ROC Curve')
# plt.grid(True)
#
# # 显示图形
# plt.show()
