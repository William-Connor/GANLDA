import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os


def multi_models_pr(path_list, colors, save=True, dpin=100):
    """绘制多模型PR曲线对比图，突出显示DVHFLDA模型

    Args:
        path_list (list): 包含数据文件路径的列表
        colors (list): 颜色配置列表，长度应与path_list一致
        save (bool): 是否保存图像文件
        dpin (int): 输出图像分辨率

    Returns:
        matplotlib.pyplot对象
    """
    plt.figure(figsize=(15, 15), dpi=600)

    try:
        # ================== 文件预处理 ==================
        # 分离DVHFLDA文件和其他文件
        dvhflda_files = sorted([f for f in path_list if f.startswith('DVHFLDA_')])
        other_files = sorted([f for f in path_list if not f.startswith('DVHFLDA_')])
        sorted_paths = dvhflda_files + other_files

        # ================== 参数校验 ==================
        if len(sorted_paths) != len(colors):
            raise ValueError(f"颜色数量({len(colors)})与模型数量({len(sorted_paths)})不匹配")

        # ================== 绘图逻辑 ==================
        for path, colorname in zip(sorted_paths, colors):
            # 数据读取
            df = pd.read_csv(f'pr2/{path}', sep='\t')
            precision = df['Precision']
            recall = df['Recall']

            # 解析模型信息
            name = path.split('_')[0]
            aupr = path.split('_')[1][:path.split('_')[1].rfind('.')]

            # 设置样式参数
            line_style = '-'  # 统一使用实线
            line_width = 10 if name == 'DVHFLDA' else 3
            alpha = 1.0 if name == 'DVHFLDA' else 0.8

            # 绘制曲线
            plt.plot(recall, precision,
                     lw=line_width,
                     ls=line_style,
                     color=colorname,
                     alpha=alpha,
                     label=f'{name} (AUPR={aupr})')

        # ================== 图表样式设置 ==================
        # 坐标轴刻度
        plt.yticks(np.linspace(0, 1, 11), fontsize=24, color='#333333')
        plt.xticks(np.linspace(0, 1, 11), fontsize=24, color='#333333')

        # 坐标轴范围
        plt.xlim(-0.02, 1.02)
        plt.ylim(-0.02, 1.02)

        # 标签设置
        plt.xlabel('Recall', fontsize=30, labelpad=15)
        plt.ylabel('Precision', fontsize=30, labelpad=15)
        plt.title('Precision-Recall Curve Comparison', fontsize=40, pad=25)

        # 图例设置
        legend = plt.legend(loc='lower left',
                            fontsize=22,
                            frameon=True,
                            framealpha=0.95,
                            edgecolor='#666666',
                            borderpad=1,
                            handlelength=2)
        legend.get_frame().set_linewidth(2)

        # 网格和刻度
        plt.grid(True, linestyle=':', alpha=0.4)
        plt.tick_params(axis='both', which='major', pad=12)

        # ================== 输出设置 ==================
        if save:
            output_base = 'DVHFLDA_PR_Comparison'
            plt.savefig(f'{output_base}.pdf', dpi=600, format='pdf', bbox_inches='tight')
            plt.savefig(f'{output_base}.eps', dpi=600, format='eps', bbox_inches='tight')
            plt.savefig(f'{output_base}.svg', dpi=600, format='svg', bbox_inches='tight')

    except Exception as e:
        print(f"绘图错误: {str(e)}")
        plt.close()
        raise

    return plt


# 执行代码
if __name__ == "__main__":
    # 数据准备
    data_dir = 'pr2'
    try:
        all_files = os.listdir(data_dir)
        if not all_files:
            raise FileNotFoundError(f"目录 {data_dir} 中没有数据文件")

        # 颜色配置（DVHFLDA使用紫色）
        color_palette = ['#800080',
          'crimson',
          'orange',
          'gold',
          'mediumseagreen',
           'red',
            'blue' ,
         'green'
         ]
        # 文件排序处理
        dvhflda_files = sorted([f for f in all_files if f.startswith('DVHFLDA_')])
        other_files = sorted([f for f in all_files if not f.startswith('DVHFLDA_')])
        sorted_files = dvhflda_files + other_files

        # 执行绘图
        multi_models_pr(sorted_files, color_palette)

    except FileNotFoundError as e:
        print(f"文件错误: {str(e)}")