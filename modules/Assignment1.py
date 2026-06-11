from sklearn.datasets import load_boston
import pandas as pd
boston_dataset = load_boston()
X = pd.DataFrame(boston_dataset.data, columns=boston_dataset.feature_names)
y = boston_dataset.target
X.head()

names = boston_dataset.feature_names
print("Column Names in Data", names)
print("the shape of sample data", X.shape)

# shape of sample data = (506, 13)
# Data-preprocessing: Standardizing the data
from sklearn.preprocessing import StandardScaler
standardized_data = StandardScaler().fit_transform(X)
print(standardized_data.shape)

df_standardized = pd.DataFrame(standardized_data, columns=boston_dataset.feature_names)
print(df_standardized.head())
print("Standardized data shape:", df_standardized.shape)
