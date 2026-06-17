
data = readmatrix('liner.txt', 'Delimiter', ' ');

% 提取 hid1、hid2、AUC 和 AUPR
hid1 = [16, 32, 64,128,256,512];
hid2 = [16, 32, 64,128,256,512];
auc = data(:, 3);
aupr = data(:, 4);


% 创建网格
[hid1_grid, hid2_grid] = meshgrid(hid1, hid2);

% 绘制三维柱状图
figure;
bar3(AUC, 'detached');

% 设置颜色渐变
colormap('jet');
colorbar;

% 设置坐标轴
xlabel('hid1');
ylabel('hid2');
zlabel('AUC');

% 设置标题
title('The impact of different hid1 and hid2 values on AUC ');

% 添加网格
grid on;

% 调整视角
view([-60, 30]);
