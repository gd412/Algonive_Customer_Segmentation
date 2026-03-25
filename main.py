from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import create_rfm
from src.clustering import perform_clustering
from src.visualization import plot_clusters

# Load & clean
df = load_data(r"C:\Users\laptech\OneDrive\Desktop\customer-segmentation\data\Online Retail.xlsx")
df = clean_data(df)

# Feature engineering
rfm = create_rfm(df)

# Clustering
rfm, model = perform_clustering(rfm)

# Visualization
plot_clusters(rfm)

print(rfm.head())