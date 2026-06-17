import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def multi_models_roc(path_list, colors, save=True, dpin=100):
    plt.figure(figsize=(15, 15), dpi=600)

    # 预处理文件路径：DVHFLDA优先
    dvhflda_files = [f for f in path_list if f.startswith('DVHFLDA_')]
    other_files = sorted([f for f in path_list if not f.startswith('DVHFLDA_')])
    sorted_paths = dvhflda_files + other_files

    for (path, colorname) in zip(sorted_paths, colors):
        df = pd.read_csv(f'aurocs2/{path}', sep='\t')
        fpr = df['FPR']
        tpr = df['TPR']
        name = path.split('_')[0]
        auc = path.split('_')[1][:path.split('_')[1].rfind('.')]

        plt.yticks(np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0]), fontsize=24, color='#000000')
        plt.xticks(np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0]), fontsize=24, color='#000000')
        plt.plot(fpr, tpr,
                 lw=10 if name == 'DVHFLDA' else 3,  # 加粗DVHFLDA线宽
                 label='{} (AUC={})'.format(name, auc),
                 color=colorname)

    plt.xlim([0, 1])
    plt.ylim([0, 1])
    plt.xlabel('False Positive Rate', fontsize=30)
    plt.ylabel('True Positive Rate', fontsize=30)
    plt.title('ROC Curve', fontsize=40)
    plt.legend(loc='lower right', fontsize=24, framealpha=1)
    plt.tick_params(axis='x', which='major', pad=10)
    plt.tick_params(axis='y', which='major', pad=3)

    if save:
        plt.savefig('DVHFLDAroc.eps', dpi=600, format='eps')
        plt.savefig('DVHFLDAroc.pdf', dpi=600, format='pdf')
        plt.savefig('DVHFLDAroc.svg', dpi=600, format='svg')
    return plt


import os

paths = os.listdir('aurocs2')

# 调整颜色顺序确保DVHFLDA对应紫色
multi_models_roc(
    paths,
    colors=[
        '#800080',  # DVHFLDA颜色（紫色）
        'crimson',
        'orange',
        'gold',
        'mediumseagreen',
        'red',
        'blue',
        'green'
    ]
)