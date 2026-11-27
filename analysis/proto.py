
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# load the data and have a quick look at it
df = pd.read_csv('googleplaystore.csv')

print(df.head())
print("\ndata info:")
print(df.info())

# remove rows without ratings and check that ratings are valid
df = df.dropna(subset=['Rating'])
df = df[df['Rating'].between(1, 5)]

# clean up installs and convert them into numbers
df['Installs'] = df['Installs'].str.replace(',', '', regex=False)
df['Installs'] = df['Installs'].str.replace('+', '', regex=False)
df['Installs'] = pd.to_numeric(df['Installs'], errors='coerce')

# clean up prices
df['Price'] = df['Price'].str.replace('$', '', regex=False)
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# convert app sizes into MB
# some sizes are in KB, some in MB and some aren't specified
def fix_size(size):
    s = str(size)

    if 'M' in s:
        return float(s.replace('M', ''))
    elif 'k' in s:
        return float(s.replace('k', '')) / 1000
    else:
        return np.nan

df['Size_MB'] = df['Size'].apply(fix_size)

# remove rows where the values needed for our analysis are missing
df = df.dropna(subset=['Size_MB', 'Installs', 'Price'])

print("\ncleaned data shape:", df.shape)


# 1. average ratings across categories

cat_ratings = df.groupby('Category')['Rating'].agg(['mean', 'count'])
cat_ratings = cat_ratings.sort_values('mean', ascending=False)

print("\ncategory ratings:")
print(cat_ratings)

plt.figure(figsize=(10, 6))
plt.bar(cat_ratings.index, cat_ratings['mean'], color='skyblue')
plt.title('average rating by category')
plt.ylabel('average rating')
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()


# 2. comparing paid and free apps

type_ratings = df.groupby('Type')['Rating'].agg(['mean', 'count'])

print("\naverage ratings by type:")
print(type_ratings)

plt.figure(figsize=(6, 4))
plt.bar(type_ratings.index, type_ratings['mean'],
        color=['green', 'orange'])
plt.title('paid vs free app ratings')
plt.ylabel('average rating')
plt.ylim(3.5, 4.5)
plt.tight_layout()
plt.show()


# 3. checking whether app size and ratings are related

plt.figure(figsize=(8, 5))
plt.scatter(df['Size_MB'], df['Rating'],
            alpha=0.3, s=15, color='purple')
plt.title('app size vs rating')
plt.xlabel('size (MB)')
plt.ylabel('rating')
plt.tight_layout()
plt.show()

corr = df['Size_MB'].corr(df['Rating'])

print("\ncorrelation between app size and rating:", round(corr, 3))


# 4. which categories have the most installs?

cat_installs = df.groupby('Category')['Installs'].sum()
cat_installs = cat_installs.sort_values(ascending=False)

print("\ntotal installs by category:")
print(cat_installs)

plt.figure(figsize=(10, 6))
plt.bar(cat_installs.index, cat_installs.values,
        color='lightgreen')
plt.title('total installs by category')
plt.ylabel('total installs')
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()
