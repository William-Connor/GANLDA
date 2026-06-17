import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def multi_models_pr(path_list, colors, save=True, dpin=100):
    plt.figure(figsize=(15, 15), dpi=600)

    for (path, colorname) in zip(path_list, colors):
        df = pd.read_csv(f'pr/{path}', sep='\t')
        precision = df['Precision']
        recall = df['Recall']
        name = path.split('_')[0]
        aupr = path.split('_')[1][:path.split('_')[1].rfind('.')]
        plt.yticks(np.linspace(0, 1, num=11), fontsize=24, color='#000000')
        plt.xticks(np.linspace(0, 1, num=11), fontsize=24, color='#000000')
        plt.plot(recall, precision, lw=10 if name == 'GLALDA' else 3, label='{} (AUPR={})'.format(name, aupr),
                 color=colorname)

    plt.xlim([0, 1])
    plt.ylim([0, 1])
    plt.xlabel('Recall', fontsize=30)
    plt.ylabel('Precision', fontsize=30)
    plt.title('Precision-Recall Curve', fontsize=40)
    plt.legend(loc='lower left', fontsize=24, framealpha=1)
    plt.tick_params(axis='x', which='major', pad=10)
    plt.tick_params(axis='y', which='major', pad=3)

    if save:
        plt.savefig('GLALDApr.pdf', dpi=600, format='pdf')
        plt.savefig('GLALDApr.eps', dpi=600, format='eps')
        plt.savefig('GLALDApr.svg', dpi=600, format='svg')
    return plt


import os

paths = os.listdir('pr')
# 将GLALDA的文件排在首位
glalda_files = [f for f in paths if f.startswith('GLALDA_')]
other_files = [f for f in paths if not f.startswith('GLALDA_')]
sorted_paths = glalda_files + sorted(other_files)  # 其他文件按文件名排序

multi_models_pr(
    sorted_paths,
    colors=['crimson', 'orange', 'gold', 'mediumseagreen', 'red', 'blue', 'green']
)