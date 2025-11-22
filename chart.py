import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generate synthetic data
np.random.seed(42)
data = {
    'Channel': np.random.choice(['Email', 'Phone', 'Chat'], size=300),
    'Response Time (Minutes)': np.random.lognormal(mean=2.5, sigma=0.8, size=300)
}
df = pd.DataFrame(data)

# Set professional style
sns.set_style("whitegrid")
sns.set_context("talk")

# Create violinplot
plt.figure(figsize=(8.05, 8.87))
ax = sns.violinplot(x='Channel', y='Response Time (Minutes)', data=df, palette='muted')

# Style the chart
ax.set_title('Response Time Distribution by Support Channel', fontsize=20, weight='bold')
ax.set_xlabel('Support Channel', fontsize=16)
ax.set_ylabel('Response Time (Minutes)', fontsize=16)

# Save the chart
plt.savefig('chart.png', dpi=64, bbox_inches='tight')
