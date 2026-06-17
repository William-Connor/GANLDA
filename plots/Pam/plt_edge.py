import matplotlib.pyplot as plt


layer1 = ['2', '4', '6', '8',]
auc_scores = [0.9756, 0.9712, 0.9465,0.9563]
aupr_scores = [0.9781, 0.9675, 0.9379,0.9376]









# Set the width of the bars
bar_width = 0.45

# Set position of bar on X axis
r1 = range(len(layer1))
r2 = [x + bar_width for x in r1]

# Make the plot
plt.bar(r1, auc_scores, color='blue', width=bar_width, edgecolor='grey', label='AUC')
plt.bar(r2, aupr_scores, color='green', width=bar_width, edgecolor='grey', label='AUPR')
#hypergraph convolutional network layer
# Add xticks on the middle of the group bars
plt.xlabel('Number of hypergraph convolutional network layer', fontweight='bold')
plt.xticks([r + (bar_width/2) for r in range(len(auc_scores))], layer1)

# Add counts above the two bar graphs
for i in range(len(r1)):
    plt.text(r1[i], auc_scores[i], str(auc_scores[i]), ha='center', va='bottom')
    plt.text(r2[i], aupr_scores[i], str(aupr_scores[i]), ha='center', va='bottom')

plt.ylim(0.5, 1.1)  # Assuming a similar range as the provided image

# Create legend & title
plt.legend()
plt.title('Effect of the Number of hypergraph convolutional network layer')

#
plt.savefig('hconv.pdf', dpi=600, format='pdf')
plt.savefig('hconv.eps',dpi=600,format='eps')
# 保存为 SVG 文件
plt.savefig('hconv.svg', dpi=600, format='svg')

# 保存为 EMF 文件
plt.savefig('hconv.emf', dpi=600, format='emf')
# Show plot
plt.show()
