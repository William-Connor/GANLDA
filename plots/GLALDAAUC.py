import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def multi_models_roc(path_list, colors, save=True, dpin=100):
    plt.figure(figsize=(15, 15), dpi=600)

    for (path, colorname) in zip(path_list, colors):
        df = pd.read_csv(f'aurocs/{path}', sep='\t')
        fpr = df['FPR']
        tpr = df['TPR']
        name = path.split('_')[0]
        auc = path.split('_')[1][:path.split('_')[1].rfind('.')]
        plt.yticks(np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0]), fontsize=24, color='#000000')
        plt.xticks(np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0]), fontsize=24, color='#000000')
        plt.plot(fpr, tpr, lw=10 if name == 'GLALDA' else 3, label='{} (AUC={})'.format(name, auc), color=colorname)

    plt.xlim([0, 1])
    plt.ylim([0, 1])
    plt.xlabel('False Positive Rate', fontsize=30)
    plt.ylabel('True Positive Rate', fontsize=30)
    plt.title('ROC Curve', fontsize=40)
    plt.legend(loc='lower right', fontsize=24, framealpha=1)
    plt.tick_params(axis='x', which='major', pad=10)
    plt.tick_params(axis='y', which='major', pad=3)

    if save:
        plt.savefig('GLALDAroc.eps', dpi=600, format='eps')
        plt.savefig('GLALDAroc.pdf', dpi=600, format='pdf')
        plt.savefig('GLALDAroc.svg', dpi=600, format='svg')

    return plt


import os

paths = os.listdir('aurocs')
# 将GLALDA的文件排在首位
glalda_files = [f for f in paths if f.startswith('GLALDA_')]
other_files = [f for f in paths if not f.startswith('GLALDA_')]
sorted_paths = glalda_files + sorted(other_files)  # 其他文件按文件名排序

multi_models_roc(
    sorted_paths,
    colors=['crimson', 'orange', 'gold', 'mediumseagreen', 'red', 'blue', 'green']
)