import matplotlib.pyplot as plt

# Data from the image
heads = ['1', '2', '3', '4']
auc_scores = [0.947, 0.992, 0.993, 0.989]
aupr_scores = [0.947, 0.645, 0.696, 0.619]

# Set the width of the bars
bar_width = 0.35

# Set position of bar on X axis
r1 = range(len(heads))
r2 = [x + bar_width for x in r1]

# Make the plot
plt.bar(r1, auc_scores, color='blue', width=bar_width, edgecolor='grey', label='AUC')
plt.bar(r2, aupr_scores, color='green', width=bar_width, edgecolor='grey', label='AUPR')

# Add xticks on the middle of the group bars
plt.xlabel('Number of Heads', fontweight='bold')
plt.xticks([r + bar_width for r in range(len(auc_scores))], heads)

# Add counts above the two bar graphs
for i in range(len(r1)):
    plt.text(r1[i], auc_scores[i], str(auc_scores[i]), ha='center', va='bottom')
    plt.text(r2[i], aupr_scores[i], str(aupr_scores[i]), ha='center', va='bottom')

plt.ylim(0.5, 1.2)  # Assuming a similar range as the provided image

# Create legend & title
plt.legend()
plt.title('(a) Effect of the Number of Heads on Dataset1')


# plt.savefig('topk0.pdf', dpi=600, format='pdf')
# plt.savefig('topk0.eps',dpi=600,format='eps')
# Show plot
plt.show()
