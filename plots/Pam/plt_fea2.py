import matplotlib.pyplot as plt

# Data
hop = ['1', '2', '3', '4', '5', '6', '7', '8']
auc_scores = [0.936, 0.946, 0.949, 0.944, 0.937, 0.944, 0.945, 0.945]
aupr_scores = [0.933, 0.946, 0.947, 0.943, 0.933, 0.944, 0.942, 0.942]

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(hop, auc_scores, label='AUC', marker='o', color='red')  # AUC in red
plt.plot(hop, aupr_scores, label='AUPR', marker='s', color='blue')
plt.title('Effect of the Number of hop')
plt.xlabel('Number of hop')
# plt.ylabel('Scores')
plt.legend()
plt.grid(True)
plt.savefig('hop.pdf', dpi=600, format='pdf')
plt.savefig('hop.eps',dpi=600,format='eps')
plt.show()
