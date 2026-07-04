import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
# Load the unemployment data
df = pd.read_csv('youth_unemployment_global.csv')

# Display the first few rows of the dataset
st.write(df.head())

st.write(df.info())

st.write("\nMissing values in each column:")
st.write(df.isnull().sum())

# Basic statistics of the dataset
st.write("\nBasic statistics of the dataset:")
st.write(df.describe())

df.columns = df.columns.str.strip()  # Remove leading/trailing whitespace from column names
# Rename dataset column to match plotting code
if 'YouthUnemployment' in df.columns:
	df.rename(columns={'YouthUnemployment': 'Unemployment Rate'}, inplace=True)
# Ensure the unemployment rate column is numeric
if 'Unemployment Rate' in df.columns:
	df['Unemployment Rate'] = pd.to_numeric(df['Unemployment Rate'], errors='coerce')

# plot 1
plt.figure(figsize=(8, 5))
sns.histplot(df['Unemployment Rate'], bins=20, kde=True)
plt.title('Distribution of Youth Unemployment Rates')
plt.xlabel('Unemployment Rate (%)')
plt.ylabel('Frequency')
st.pyplot(plt.gcf())

# plot 2

plt.figure(figsize=(8, 5))  
sns.boxplot(x=df['Unemployment Rate'])
plt.title('Box Plot of Youth Unemployment Rates')
plt.xlabel('Unemployment Rate (%)')
st.pyplot(plt.gcf())

# plot 3
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Year', y='Unemployment Rate', data=df)
plt.title('Youth Unemployment Rate Over Time')
plt.xlabel('Year')
plt.ylabel('Unemployment Rate (%)')
st.pyplot(plt.gcf())

#plot 4
plt.figure(figsize=(12, 8))
sns.lineplot(x='Year', y='Unemployment Rate', hue='Country', data=df)
plt.title('Youth Unemployment Rate Over Time by Country')
plt.xlabel('Year')
plt.ylabel('Unemployment Rate (%)')
plt.legend(title='Country', bbox_to_anchor=(1.05, 1), loc='upper left')
st.pyplot(plt.gcf())

#plot 5
plt.figure(figsize=(12, 8)) 
sns.barplot(x='Country', y='Unemployment Rate', data=df)
plt.title('Average Youth Unemployment Rate by Country')

plt.xlabel('Country')
plt.ylabel('Average Unemployment Rate (%)')
plt.xticks(rotation=45)
st.pyplot(plt.gcf())

#plot 6
plt.figure(figsize=(12, 8)) 
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap of Unemployment Data')   
st.pyplot(plt.gcf())
#plot 7
plt.figure(figsize=(12, 8)) 
sns.violinplot(x='Country', y='Unemployment Rate', data=df)
plt.title('Violin Plot of Youth Unemployment Rates by Country')
plt.xlabel('Country')
plt.ylabel('Unemployment Rate (%)')
plt.xticks(rotation=45)
st.pyplot(plt.gcf())