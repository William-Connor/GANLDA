import matplotlib.pyplot as plt


layer2 = ['1', '2', '3', '4']
auc_scores = [0.949, 0.944, 0.948,0.946]
aupr_scores = [0.947, 0.944, 0.947,0.946]









# Set the width of the bars
bar_width = 0.35

# Set position of bar on X axis
r1 = range(len(layer2))
r2 = [x + bar_width for x in r1]

# Make the plot
plt.bar(r1, auc_scores, color='blue', width=bar_width, edgecolor='grey', label='AUC')
plt.bar(r2, aupr_scores, color='green', width=bar_width, edgecolor='grey', label='AUPR')

# Add xticks on the middle of the group bars
plt.xlabel('Number of layer2', fontweight='bold')
plt.xticks([r + (bar_width/2) for r in range(len(auc_scores))], layer2)

# Add counts above the two bar graphs
for i in range(len(r1)):
    plt.text(r1[i], auc_scores[i], str(auc_scores[i]), ha='center', va='bottom')
    plt.text(r2[i], aupr_scores[i], str(aupr_scores[i]), ha='center', va='bottom')

plt.ylim(0.5, 1.1)  # Assuming a similar range as the provided image

# Create legend & title
plt.legend()
plt.title('Effect of the Number of layer2')


plt.savefig('layer2.pdf', dpi=600, format='pdf')
plt.savefig('layer2.eps',dpi=600,format='eps')

# Show plot
plt.show()
