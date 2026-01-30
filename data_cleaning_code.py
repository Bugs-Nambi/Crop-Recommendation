import pandas as pd

# 1. Load the dataset
# Assuming the file is in your current directory
df = pd.read_csv('Crop_recommendation.csv')

# 2. Basic Inspection
print("Initial Shape:", df.shape)
print("\nMissing Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

# 3. Data Cleaning Steps

# Remove duplicate rows if any exist
df = df.drop_duplicates()

# Handle missing values (The snippet shows no obvious nulls, but this is a safety step)
# Options: df.dropna() to remove or df.fillna() to impute
df = df.dropna()

# 4. Standardizing Column Names (Optional but recommended)
# This removes leading/trailing spaces and converts to lowercase
df.columns = df.columns.str.strip().str.lower()

# 5. Rounding numerical values for consistency
# Columns like temperature, humidity, ph, and rainfall have many decimal places
cols_to_round = ['temperature', 'humidity', 'ph', 'rainfall']
df[cols_to_round] = df[cols_to_round].round(2)

# 6. Final check of data types
print("\nData Types:\n", df.dtypes)

# 7. Save the cleaned dataset
df.to_csv('Cleaned_Crop_Recommendation.csv', index=False)

print("\nCleaning complete. Saved to 'Cleaned_Crop_Recommendation.csv'.")
