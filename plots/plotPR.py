import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def multi_models_pr(path_list, colors, save=True, dpin=100):
    """
    将多个机器模型的PR曲线图输出到一张图上

    Args:
        path_list (list): 包含PR数据文件路径的列表。
        colors (list): 用于每条曲线的颜色列表。
        save (bool): 是否保存图形，默认为True。
        dpin (int): 图片分辨率，默认为100。

    Returns:
        返回图形对象plt。
    """
    plt.figure(figsize=(15, 15), dpi=600)

    for (path, colorname) in zip(path_list, colors):
        df = pd.read_csv(f'pr/{path}', sep='\t')
        precision = df['Precision']
        recall = df['Recall']
        name = path.split('_')[0]
        aupr = path.split('_')[1][:path.split('_')[1].rfind('.')]
        plt.yticks(np.linspace(0, 1, num=11), fontsize=24, color='#000000')
        plt.xticks(np.linspace(0, 1, num=11), fontsize=24, color='#000000')
        plt.plot(recall, precision, lw=3 if name != 'GLALDA' else 10, label='{} (AUPR={})'.format(name, aupr), color=colorname)
    plt.xlim([0, 1])
    plt.ylim([0, 1])
    plt.xlabel('Recall', fontsize=30)
    plt.ylabel('Precision', fontsize=30)
    plt.title('Precision-Recall Curve', fontsize=40)
    plt.legend(loc='lower left', fontsize=24, framealpha=1)
    # 设定x轴刻度离轴线的距离为5
    plt.tick_params(axis='x', which='major', pad=10)

    # 设定y轴刻度离轴线的距离为3
    plt.tick_params(axis='y', which='major', pad=3)

    if save:
        plt.savefig('test1_1pr.pdf', dpi=600, format='pdf')
        plt.savefig('test1_1pr.eps', dpi=600, format='eps')
        plt.savefig('test1_1pr.svg', dpi=600, format='svg')
    return plt

import os
paths = os.listdir('pr')
multi_models_pr(paths,colors = [
          'crimson',
          'orange',
          'gold',
          'mediumseagreen',
           'red',
            'blue' ,
         'green',
            'purple'
         ]
)
# 'blue'
# 'green'
# 'purple'
# 'cyan'
# 'magenta'
# 'yellow'
# 'black'
# 'gray'
# 'brown'
# 'pink'
# 'olive'