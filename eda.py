import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("Netflix_Cleaned.csv")

# Count Movies and TV Shows
content_counts = df["type"].value_counts()

print("--- CONTENT DISTRIBUTION ---")
print(content_counts)

# Calculate percentages
content_percentage = df["type"].value_counts(normalize=True) * 100

print("\n--- CONTENT PERCENTAGE ---")
print(content_percentage.round(2))

# Create bar chart
plt.figure(figsize=(8, 5))

ax = content_counts.plot(
    kind="bar",
    color=["#E50914", "#221F1F"],
    width=0.6
)

# Add data labels
ax.bar_label(
    ax.containers[0],
    fmt="%.0f",
    padding=5,
    fontsize=11,
    fontweight="bold"
)

plt.title("Netflix Content Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

# Country-wise Content Analysis

country_counts = df["country"].dropna().str.split(", ").explode().value_counts()

print("\n--- TOP 10 COUNTRIES BY CONTENT ---")
print(country_counts.head(10))

# Top 10 Countries Bar Chart

top_10_countries = country_counts.head(10)

plt.figure(figsize=(10, 6))

ax = top_10_countries.plot(
    kind="bar",
    color="#E50914",
    width=0.7
)

# Add data labels
ax.bar_label(
    ax.containers[0],
    labels=[f"{int(bar.get_height()):,}" for bar in ax.containers[0]],
    padding=4,
    fontsize=10,
    fontweight="bold"
)

plt.title("Top 10 Countries by Netflix Content",
          fontsize=14, fontweight="bold")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
# Release Year Analysis

year_counts = df["release_year"].value_counts().sort_index()

print("\n--- TOP 10 RELEASE YEARS ---")
print(year_counts.sort_values(ascending=False).head(10))
# Release Year Trend Chart

plt.figure(figsize=(12, 6))

year_counts.plot(
    kind="line",
    color="#E50914",
    linewidth=2,
    marker="o",
    markersize=4
)

plt.title("Netflix Content Release Year Trend",
          fontsize=14, fontweight="bold")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()
# Rating Analysis

rating_counts = df["rating"].value_counts()

print("\n--- CONTENT BY RATING ---")
print(rating_counts)
# Rating Distribution Chart

plt.figure(figsize=(11, 6))

ax = rating_counts.plot(
    kind="bar",
    color="#E50914",
    width=0.7
)

# Add data labels
ax.bar_label(
    ax.containers[0],
    labels=[f"{int(bar.get_height()):,}" for bar in ax.containers[0]],
    padding=3,
    fontsize=9
)

plt.title("Netflix Content Distribution by Rating",
          fontsize=14, fontweight="bold")
plt.xlabel("Content Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()

# Genre Analysis

genre_counts = df["listed_in"].dropna().str.split(", ").explode().value_counts()

print("\n--- TOP 10 NETFLIX GENRES ---")
print(genre_counts.head(10))

# Top 10 Genres Bar Chart

top_10_genres = genre_counts.head(10)

plt.figure(figsize=(12, 6))

ax = top_10_genres.plot(
    kind="bar",
    color="#E50914",
    width=0.7
)

# Add data labels
ax.bar_label(
    ax.containers[0],
    labels=[f"{int(bar.get_height()):,}" for bar in ax.containers[0]],
    padding=4,
    fontsize=9,
    fontweight="bold"
)
plt.title("Top 10 Netflix Genres",
          fontsize=14, fontweight="bold")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()
# FINAL BUSINESS INSIGHTS

print("\n========== NETFLIX BUSINESS INSIGHTS ==========")

print("\n1. CONTENT DISTRIBUTION")
print("Movies: 6,126")
print("TV Shows: 2,664")
print("Movies dominate the Netflix catalogue.")

print("\n2. TOP CONTENT-PRODUCING COUNTRY")
print("United States leads with 3,240 country-wise title appearances.")
print("India ranks second with 1,057.")

print("\n3. MOST ACTIVE RELEASE YEAR")
print("2018 recorded the highest number of titles with 1,146.")

print("\n4. MOST COMMON CONTENT RATING")
print("TV-MA is the leading rating with 3,205 titles.")

print("\n5. MOST POPULAR GENRE")
print("International Movies leads with 2,752 genre appearances.")

print("\n========== END OF REPORT ==========")