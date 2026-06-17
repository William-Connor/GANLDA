import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cm

# Load data
data = []
with open("liner.txt", "r") as file:
    for line in file:
        parts = line.split()
        hid1, hid2 = int(parts[0].split('=')[1]), int(parts[1].split('=')[1])
        auc, aupr = float(parts[2]), float(parts[3])
        data.append((hid1, hid2, auc, aupr))

# Prepare data for plotting
hid1_values = sorted(set(row[0] for row in data))
hid2_values = sorted(set(row[1] for row in data))

auc_values = np.zeros((len(hid1_values), len(hid2_values)))
aupr_values = np.zeros((len(hid1_values), len(hid2_values)))

for row in data:
    hid1_index = hid1_values.index(row[0])
    hid2_index = hid2_values.index(row[1])
    auc_values[hid1_index, hid2_index] = row[2]
    aupr_values[hid1_index, hid2_index] = row[3]

# import matplotlib.pyplot as plt
# import numpy as np
# from mpl_toolkits.mplot3d import Axes3D
# from matplotlib import cm
#
# # 假设我们有一个数据集
# NL = [20, 40, 60, 80, 100, 120, 140, 160, 180]
# ND = [26, 50, 74, 98, 122, 146, 170, 194, 218]
# AUC = np.random.rand(len(NL), len(ND))  # 随机数据，用实际数据替换
#
# NL_grid, ND_grid = np.meshgrid(NL, ND)
# AUC_values = AUC.T
#
# fig = plt.figure()
# ax = fig.add_subplot(111, projection='3d')
#
# # 创建3D柱状图
# xpos, ypos = NL_grid.ravel(), ND_grid.ravel()
# zpos = np.zeros_like(xpos)
# dx = dy = 10
# dz = AUC_values.ravel()
#
# ax.bar3d(xpos, ypos, zpos, dx, dy, dz, shade=True, color=cm.viridis(dz / max(dz)))
#
# ax.set_xlabel('N_L')
# ax.set_ylabel('N_D')
# ax.set_zlabel('AUC')
# ax.set_title('LOOCV')
#
# plt.show()
