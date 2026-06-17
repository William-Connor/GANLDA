import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Define model colors
model_colors = {
    'MGSALDA': 'red',
    'GAMCLDA': 'blue',
    'SDLDA': 'green',
    'DMFLDA': 'purple',
    'GANLDA': 'orange',
    'SIMCLDA': 'brown',
    'BiwalkLDA': 'pink',
}

# List of model files
model_files = [
    'MGSALDA.xlsx',
    'GAMCLDA.xlsx',
    'SDLDA.xlsx',
    'DMFLDA.xlsx',
    'GANLDA.xlsx',
    'SIMCLDA.xlsx',
    'BiwalkLDA.xlsx'
]

# Function to calculate recall
def calculate_recall(df, top_n):
    true_labels = df.iloc[:, 0]
    predictions = df.iloc[:, 1]
    sorted_indices = predictions.argsort()[::-1]
    top_n_recall = true_labels.iloc[sorted_indices[:top_n]].sum() / top_n
    return top_n_recall

# Define topN values
# top_n_values = [30, 60, 90, 120, 150, 180]
top_n_values = [100, 200, 300, 400, 500, 600,700]
# Dictionary to store recall values
recalls = {}

# Read each model's file and compute recall
for file_name in model_files:
    df = pd.read_excel(file_name)
    model_name = os.path.splitext(os.path.basename(file_name))[0]
    model_name = model_name.split('_AUC')[0]
    recalls[model_name] = []
    for top_n in top_n_values:
        recall = calculate_recall(df, top_n)
        recalls[model_name].append(recall)

# Combine all recalls into a single DataFrame for saving to Excel
recall_df = pd.DataFrame(recalls, index=[f'Top{val}' for val in top_n_values])

# Save recalls to an Excel file
recall_df.to_excel('recall_values_100.xlsx')
#recall_df.to_excel('recall_values_30.xlsx')
# Plotting the recalls
bar_width = 0.1  # Bar width
index = np.arange(len(top_n_values))  # The x locations for the groups

fig, ax = plt.subplots()

# Plot the recalls for each model using the defined colors
for i, model_name in enumerate(recalls):
    recall_values = recalls[model_name]
    ax.bar(index + i * bar_width, recall_values, bar_width, label=model_name, color=model_colors[model_name])

# Set labels and title
ax.set_ylabel('Recall')
ax.set_xticks(index + bar_width * (len(recalls) / 2))
ax.set_xticklabels([f'Top{val}' for val in top_n_values])
ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=4)

plt.show()
