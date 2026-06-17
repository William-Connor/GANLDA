import matplotlib.pyplot as plt


hop = ['1', '2', '3', '4','5','6','7','8']
auc_scores = [0.936, 0.946, 0.949,0.944, 0.937, 0.944, 0.945, 0.945]
aupr_scores = [0.933, 0.946, 0.947,0.943, 0.933, 0.944, 0.942, 0.942]









# Set the width of the bars
bar_width = 0.6

# Set position of bar on X axis
r1 = range(len(hop))
r2 = [x + bar_width for x in r1]

# Make the plot
plt.bar(r1, auc_scores, color='blue', width=bar_width, edgecolor='grey', label='AUC')
plt.bar(r2, aupr_scores, color='green', width=bar_width, edgecolor='grey', label='AUPR')

# Add xticks on the middle of the group bars
plt.xlabel('Number of hop', fontweight='bold')
plt.xticks([r + bar_width for r in range(len(auc_scores))], hop)

# Add counts above the two bar graphs
for i in range(len(r1)):
    plt.text(r1[i], auc_scores[i], str(auc_scores[i]), ha='center', va='bottom')
    plt.text(r2[i], aupr_scores[i], str(aupr_scores[i]), ha='center', va='bottom')

plt.ylim(0.5, 1.1)  # Assuming a similar range as the provided image

# Create legend & title
plt.legend()
# plt.title('(a) Effect of the Number of hop')
plt.title('Effect of the Number of hop')

plt.savefig('hop.pdf', dpi=600, format='pdf')
plt.savefig('hop.eps',dpi=600,format='eps')
# plt.savefig('head.emf',dpi=600,format='emf')
# Show plot
plt.show()
