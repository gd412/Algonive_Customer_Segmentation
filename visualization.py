import matplotlib.pyplot as plt
import seaborn as sns

def plot_clusters(rfm):
    plt.figure(figsize=(8,6))
    sns.scatterplot(
        x='Frequency',
        y='Monetary',
        hue='Cluster',
        data=rfm,
        palette='Set2'
    )
    plt.title("Customer Segments")
    plt.show()