#
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



def multi_models_roc( path_list,colors, save=True, dpin=100):
    """
    将多个机器模型的roc图输出到一张图上

    Args:

    Returns:
        返回图片对象plt
    """
    plt.figure(figsize=(15, 15), dpi=600)
    
    for (path,colorname) in zip(path_list,colors):
        df = pd.read_csv(f'aurocs/{path}', sep='\t')
        fpr = df['FPR']
        tpr = df['TPR']
        name = path.split('_')[0]
        auc = path.split('_')[1][:path.split('_')[1].rfind('.')]
        plt.yticks(np.array([0,0.2,0.4,0.6,0.8,1.0]), fontsize=24, color='#000000')
        plt.xticks(np.array([0,0.2,0.4,0.6,0.8,1.0]), fontsize=24, color='#000000')
        plt.plot(fpr, tpr, lw=3 if name!='GLALDA' else 10 , label='{} (AUC={})'.format(name, auc), color=colorname)
    plt.xlim([0, 1])
    plt.ylim([0, 1])
    plt.xlabel('False Positive Rate', fontsize=30)
    plt.ylabel('True Positive Rate', fontsize=30)
    plt.title('ROC Curve', fontsize=40)
    plt.legend(loc='lower right', fontsize=24, framealpha=1)
    # 设定x轴刻度离轴线的距离为5
    plt.tick_params(axis='x', which='major', pad=10)

    # 设定y轴刻度离轴线的距离为3
    plt.tick_params(axis='y', which='major', pad=3)


    if save:
        plt.savefig('test1_1roc.eps',dpi=600,format='eps')
        #plt.savefig('multi_models_roc.pdf',dpi=600,format='pdf')
        plt.savefig('test1_1roc.pdf', dpi=600, format='pdf')
        plt.savefig('test1_1roc.svg', dpi=600, format='svg')

    return plt

import os
paths = os.listdir('aurocs')
multi_models_roc(paths,colors = [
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
# multi_models_roc(paths,colors = ['crimson',
#           'orange',
#           'gold',
#           'mediumseagreen',
#           'steelblue',
#           'mediumpurple',
#           'red'
#          ]
# )