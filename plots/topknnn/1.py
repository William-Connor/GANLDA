import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
model_colors = {

    'GLALDA': 'red',
    'GAMCLDA': 'blue',
    'SDLDA': 'green',
    'DMFLDA': 'purple',
    'GANLDA': 'orange',
    'SIMCLDA': 'brown',
    'BiwalkLDA': 'pink',
    'CapsNet-LDA': 'Crimson'
    # Add additional model colors if needed
}

# Provide your model files
model_files = [

    'GLALDA.xlsx',
    'GAMCLDA.xlsx',
    'SDLDA.xlsx',
    'DMFLDA.xlsx',
    'GANLDA.xlsx',
    'SIMCLDA.xlsx',
    'BiwalkLDA.xlsx',
    'CapsNet-LDA.xlsx'
]

# model_colors = {
#     'DVHMGLDA':'#FFA500',
#     'MGSALDA': 'red',
#     'GAMCLDA': 'blue',
#     'SDLDA': 'green',
#     'DMFLDA': 'purple',
#     'GANLDA': 'orange',
#     'SIMCLDA': 'brown',
#     'BiwalkLDA': 'pink',
#     # Add additional model colors if needed
# }
#
# # Provide your model files
# model_files = [
#     'DVHMGLDA.xlsx',
#     'MGSALDA.xlsx',
#     'GAMCLDA.xlsx',
#     'SDLDA.xlsx',
#     'DMFLDA.xlsx',
#     'GANLDA.xlsx',
#     'SIMCLDA.xlsx',
#     'BiwalkLDA.xlsx'
# ]


# 召回率计算函数
def calculate_recall(df, top_n):
    true_labels = df.iloc[:, 0]
    predictions = df.iloc[:, 1]
    sorted_indices = predictions.argsort()[::-1]
    top_n_recall = true_labels.iloc[sorted_indices[:top_n]].sum() / top_n
    return top_n_recall
# # 召回率计算函数
# def calculate_recall2(df, top_n):
#     true_labels = df.iloc[:, 0]
#
#     predictions = df.iloc[:, 1]
#     pre = predictions
#     pre=  (pre > 0.5).astype(int)  # 大于0.5的为True，转换为1；否则为False，转换为0
#
#     sorted_indices = predictions.argsort()[::-1]
#     top_n_recall = pre.iloc[sorted_indices[:top_n]].sum() / top_n
#     return top_n_recall
# TopN值
#top_n_values = [100, 200, 300, 400, 500, 600,700]
top_n_values = [30, 60, 90, 120, 150, 180]
# 创建空的字典来存储召回率
recalls = {}

# 读取每个模型的xlsx文件并计算召回率
for file_name in model_files:
    df = pd.read_excel(file_name)
    # 从文件路径中提取文件名，并移除"AUC"和其后的部分
    model_name = os.path.splitext(os.path.basename(file_name))[0]
    model_name = model_name.split('_AUC')[0]
    recalls[model_name] = []
    for top_n in top_n_values:
        recall = calculate_recall(df, top_n)
        recalls[model_name].append(recall)




bar_width = 0.1  # Bar width
index = np.arange(len(top_n_values))  # The x locations for the groups

fig, ax = plt.subplots()

# Plot the recalls for each model using the defined colors
for i, model_name in enumerate(model_files):
    model_key = os.path.splitext(model_name)[0]  # Remove the file extension

    recall_values = recalls.get(model_key, [None] * len(top_n_values))


    # Use the index to position bars and ensure they are grouped together
    ax.bar(index + i * bar_width, recall_values,
           bar_width, label=model_key, color=model_colors[model_key])

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_ylabel('Recall')
ax.set_title('')
ax.set_xticks(index + bar_width * (len(model_files) / 2))
ax.set_xticklabels([f'Top{val}' for val in top_n_values])
ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=4)
plt.savefig('test1_topk1.pdf', dpi=600, format='pdf')
plt.savefig('test1_topk1.eps',dpi=600,format='eps')
plt.savefig('test1_topk1.svg',dpi=600,format='svg')
plt.show()
