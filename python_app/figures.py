"""
YatraBuddy - Data Visualization Script
Generates 9 professional figures for project report
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np
from pathlib import Path

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

# Create output directory
output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)

# =============================================================================
# FIGURE 1 - System Architecture Diagram
# =============================================================================
def create_architecture_diagram():
    """Create system architecture diagram using matplotlib"""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    ax.set_title('Travel Recommendation System Architecture', fontsize=16, fontweight='bold', pad=20)

    # Define boxes
    boxes = [
        (5, 5, 'User Preferences\n(Group, Budget, Duration, Interests)', '#3498db'),
        (5, 4, 'Preference Processing\n(Normalization & Scoring)', '#9b59b6'),
        (5, 3, 'Destination Dataset\n(55 Destinations)', '#2ecc71'),
        (5, 2, 'Similarity Engine\n(Category & Feature Matching)', '#e67e22'),
        (5, 1, 'Ranking Algorithm\n(Weighted Scoring)', '#e74c3c'),
        (5, 0, 'Recommended\nDestinations', '#1abc9c'),
    ]

    # Draw arrows and boxes
    for i, (x, y, text, color) in enumerate(boxes):
        # Draw box
        box = mpatches.FancyBboxPatch((3.5, y - 0.3), 3, 0.6, 
                                       boxstyle="round,pad=0.05",
                                       facecolor=color, edgecolor='black', alpha=0.8)
        ax.add_patch(box)
        ax.text(5, y, text, ha='center', va='center', fontsize=10, 
                fontweight='bold', color='white', wrap=True)

        # Draw arrow (except for last box)
        if i < len(boxes) - 1:
            ax.annotate('', xy=(5, boxes[i+1][1] + 0.4), xytext=(5, boxes[i][1] - 0.4),
                       arrowprops=dict(arrowstyle='->', color='black', lw=2))

    plt.tight_layout()
    plt.savefig('figures/figure1_architecture.png', dpi=150, bbox_inches='tight', 
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 1 saved: figure1_architecture.png")


# =============================================================================
# FIGURE 2 - Dataset Overview
# =============================================================================
def create_dataset_overview(df):
    """Print dataset overview - head, info, describe"""
    print("\n" + "="*60)
    print("FIGURE 2 - DATASET OVERVIEW")
    print("="*60)
    
    print("\n--- DataFrame Head ---")
    print(df.head())
    
    print("\n--- DataFrame Info ---")
    print(df.info())
    
    print("\n--- DataFrame Describe ---")
    print(df.describe())
    
    # Create a visual overview
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Dataset Overview', fontsize=16, fontweight='bold')
    
    # Head table
    ax1 = axes[0, 0]
    ax1.axis('off')
    table_data = df.head().values
    table_cols = df.columns.tolist()
    table = ax1.table(cellText=table_data, colLabels=table_cols, 
                      loc='center', cellLoc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(8)
    table.scale(1.2, 1.5)
    ax1.set_title('DataFrame Head (First 5 Rows)', fontweight='bold')
    
    # Numeric summary
    ax2 = axes[0, 1]
    ax2.axis('off')
    desc_data = df.describe().round(2).values
    desc_cols = df.describe().columns.tolist()
    desc_table = ax2.table(cellText=desc_data, colLabels=desc_cols,
                            loc='center', cellLoc='center')
    desc_table.auto_set_font_size(False)
    desc_table.set_fontsize(9)
    desc_table.scale(1.2, 1.5)
    ax2.set_title('Numeric Summary', fontweight='bold')
    
    # Info as text
    ax3 = axes[1, 0]
    ax3.axis('off')
    info_text = f"Total Destinations: {len(df)}\nColumns: {len(df.columns)}\n\n"
    info_text += f"Data Types:\n"
    for col, dtype in df.dtypes.items():
        info_text += f"  - {col}: {dtype}\n"
    info_text += f"\nMissing Values: {df.isnull().sum().sum()}"
    ax3.text(0.1, 0.5, info_text, fontsize=11, verticalalignment='center',
             fontfamily='monospace')
    ax3.set_title('Dataset Information', fontweight='bold')
    
    # Categories info
    ax4 = axes[1, 1]
    all_cats = []
    for cats in df['categories']:
        all_cats.extend(cats)
    cat_counts = pd.Series(all_cats).value_counts()
    colors = plt.cm.Set3(np.linspace(0, 1, len(cat_counts)))
    bars = ax4.bar(cat_counts.index, cat_counts.values, color=colors, edgecolor='black')
    ax4.set_xlabel('Category')
    ax4.set_ylabel('Count')
    ax4.set_title('Category Distribution', fontweight='bold')
    plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig('figures/figure2_dataset_overview.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 2 saved: figure2_dataset_overview.png")


# =============================================================================
# FIGURE 3 - Rating Distribution
# =============================================================================
def create_rating_distribution(df):
    """Histogram of ratings with KDE curve"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot histogram with KDE
    sns.histplot(df['rating'], kde=True, bins=15, color='#3498db', 
                 edgecolor='white', alpha=0.7, ax=ax)
    
    # Add mean line
    mean_rating = df['rating'].mean()
    ax.axvline(mean_rating, color='#e74c3c', linestyle='--', linewidth=2, 
               label=f'Mean: {mean_rating:.2f}')
    
    ax.set_xlabel('Rating')
    ax.set_ylabel('Frequency')
    ax.set_title('Rating Distribution of Destinations', fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    
    # Add stats text
    stats_text = f"Mean: {df['rating'].mean():.2f}\nMedian: {df['rating'].median():.2f}\nStd: {df['rating'].std():.2f}"
    ax.text(0.95, 0.95, stats_text, transform=ax.transAxes, fontsize=10,
            verticalalignment='top', horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('figures/figure3_rating_distribution.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 3 saved: figure3_rating_distribution.png")


# =============================================================================
# FIGURE 4 - Category Distribution
# =============================================================================
def create_category_distribution(df):
    """Bar chart of destination categories"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Count categories
    all_cats = []
    for cats in df['categories']:
        all_cats.extend(cats)
    cat_counts = pd.Series(all_cats).value_counts().sort_values(ascending=True)
    
    # Create bar chart
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(cat_counts)))
    bars = ax.barh(cat_counts.index, cat_counts.values, color=colors, edgecolor='black')
    
    # Add value labels
    for bar, val in zip(bars, cat_counts.values):
        ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, str(val),
                va='center', fontsize=10, fontweight='bold')
    
    ax.set_xlabel('Number of Destinations')
    ax.set_ylabel('Category')
    ax.set_title('Distribution of Destination Categories', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('figures/figure4_category_distribution.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 4 saved: figure4_category_distribution.png")


# =============================================================================
# FIGURE 5 - Hotel Price Distribution
# =============================================================================
def create_price_distribution(df):
    """Histogram of average hotel prices"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot histogram with KDE
    sns.histplot(df['avgHotelPrice'], kde=True, bins=20, color='#2ecc71',
                 edgecolor='white', alpha=0.7, ax=ax)
    
    # Add mean and median lines
    mean_price = df['avgHotelPrice'].mean()
    median_price = df['avgHotelPrice'].median()
    ax.axvline(mean_price, color='#e74c3c', linestyle='--', linewidth=2,
               label=f'Mean: ₹{mean_price:,.0f}')
    ax.axvline(median_price, color='#9b59b6', linestyle='--', linewidth=2,
               label=f'Median: ₹{median_price:,.0f}')
    
    ax.set_xlabel('Average Hotel Price (₹)')
    ax.set_ylabel('Frequency')
    ax.set_title('Distribution of Average Hotel Prices', fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    
    # Add stats text
    stats_text = f"Min: ₹{df['avgHotelPrice'].min():,}\nMax: ₹{df['avgHotelPrice'].max():,}\nMean: ₹{mean_price:,.0f}"
    ax.text(0.95, 0.95, stats_text, transform=ax.transAxes, fontsize=10,
            verticalalignment='top', horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('figures/figure5_price_distribution.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 5 saved: figure5_price_distribution.png")


# =============================================================================
# FIGURE 6 - Correlation Heatmap
# =============================================================================
def create_correlation_heatmap(df):
    """Correlation heatmap of numerical features"""
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Select numerical columns
    numeric_cols = ['rating', 'reviewCount', 'avgHotelPrice', 'kidFriendly', 'safetyScore', 'distanceKm']
    numeric_df = df[numeric_cols].copy()
    
    # Calculate correlation
    corr = numeric_df.corr()
    
    # Create heatmap
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    cmap = sns.diverging_palette(250, 10, as_cmap=True)
    
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap=cmap,
                 center=0, square=True, linewidths=0.5,
                 cbar_kws={"shrink": 0.8}, annot_kws={"size": 11}, ax=ax)
    
    ax.set_title('Correlation Heatmap of Numerical Features', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('figures/figure6_correlation_heatmap.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 6 saved: figure6_correlation_heatmap.png")


# =============================================================================
# FIGURE 7 - Distance vs Rating Scatter Plot
# =============================================================================
def create_distance_vs_rating(df):
    """Scatter plot of distance vs rating"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create scatter plot with size based on review count
    sizes = (df['reviewCount'] / df['reviewCount'].max() * 200) + 50
    
    scatter = ax.scatter(df['distanceKm'], df['rating'], 
                        s=sizes, c=df['avgHotelPrice'], 
                        cmap='viridis', alpha=0.7, edgecolors='black', linewidth=0.5)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Avg Hotel Price (₹)', fontsize=11)
    
    # Add trend line
    z = np.polyfit(df['distanceKm'], df['rating'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(df['distanceKm'].min(), df['distanceKm'].max(), 100)
    ax.plot(x_line, p(x_line), "r--", alpha=0.8, linewidth=2, label='Trend Line')
    
    ax.set_xlabel('Distance (km)')
    ax.set_ylabel('Rating')
    ax.set_title('Distance vs Rating Analysis', fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    
    # Add correlation text
    corr = df['distanceKm'].corr(df['rating'])
    ax.text(0.05, 0.95, f'Correlation: {corr:.3f}', transform=ax.transAxes,
            fontsize=11, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('figures/figure7_distance_vs_rating.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 7 saved: figure7_distance_vs_rating.png")


# =============================================================================
# FIGURE 8 - Top Destinations by Popularity
# =============================================================================
def create_top_popularity(df):
    """Bar chart of top 10 destinations by review count"""
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Get top 10 by review count
    top_10 = df.nlargest(10, 'reviewCount')[['name', 'reviewCount', 'rating']].sort_values('reviewCount')
    
    # Create horizontal bar chart
    colors = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top_10)))
    bars = ax.barh(top_10['name'], top_10['reviewCount'], color=colors, edgecolor='black')
    
    # Add value labels
    for bar, val in zip(bars, top_10['reviewCount']):
        ax.text(val + 200, bar.get_y() + bar.get_height()/2, f'{val:,}',
                va='center', fontsize=10, fontweight='bold')
    
    ax.set_xlabel('Number of Reviews')
    ax.set_ylabel('Destination')
    ax.set_title('Top 10 Most Popular Destinations (by Review Count)', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('figures/figure8_top_popularity.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 8 saved: figure8_top_popularity.png")


# =============================================================================
# FIGURE 9 - Safety vs Kid-Friendly Analysis
# =============================================================================
def create_safety_vs_kidfriendly(df):
    """Scatter plot of safety vs kid-friendliness"""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create scatter plot
    scatter = ax.scatter(df['safetyScore'], df['kidFriendly'],
                        s=df['reviewCount']/50, c=df['rating'],
                        cmap='RdYlGn', alpha=0.7, edgecolors='black', linewidth=0.5)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Rating', fontsize=11)
    
    # Add labels for notable destinations
    notable = df[(df['safetyScore'] >= 9) & (df['kidFriendly'] >= 7)]
    for _, row in notable.iterrows():
        ax.annotate(row['name'], (row['safetyScore'], row['kidFriendly']),
                   xytext=(5, 5), textcoords='offset points', fontsize=8, alpha=0.8)
    
    ax.set_xlabel('Safety Score')
    ax.set_ylabel('Kid-Friendly Score')
    ax.set_title('Safety vs Kid-Friendly Analysis', fontsize=14, fontweight='bold')
    
    # Add quadrant lines
    ax.axhline(y=5, color='gray', linestyle='--', alpha=0.5)
    ax.axvline(x=5, color='gray', linestyle='--', alpha=0.5)
    
    # Add quadrant labels
    ax.text(8.5, 8.5, 'Best for Families', fontsize=9, ha='center', 
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3))
    
    plt.tight_layout()
    plt.savefig('figures/figure9_safety_vs_kidfriendly.png', dpi=150, bbox_inches='tight',
                 facecolor='white', edgecolor='none')
    plt.show()
    print("Figure 9 saved: figure9_safety_vs_kidfriendly.png")


# =============================================================================
# MAIN EXECUTION
# =============================================================================
def main():
    print("="*60)
    print("YatraBuddy - Data Visualization Script")
    print("Generating 9 Figures for Project Report")
    print("="*60)
    
    # Load dataset from the destinations module
    from data.destinations import destinations as dest_list, Destination
    
    # Convert to DataFrame
    data = []
    for d in dest_list:
        data.append({
            'name': d.name,
            'description': d.description,
            'distanceKm': d.distance_km,
            'driveTimeHours': d.drive_time_hours,
            'categories': d.categories,
            'budgetTier': d.budget_tier,
            'bestSeason': d.best_season,
            'rating': d.rating,
            'reviewCount': d.review_count,
            'avgHotelPrice': d.avg_hotel_price,
            'activities': d.activities,
            'kidFriendly': d.kid_friendly,
            'safetyScore': d.safety_score,
            'imageUrl': d.image_url,
            'highlights': d.highlights,
            'state': d.state,
        })
    
    df = pd.DataFrame(data)
    
    print(f"\nLoaded {len(df)} destinations into DataFrame")
    
    # Generate all figures
    print("\n" + "="*60)
    print("Generating Figures...")
    print("="*60 + "\n")
    
    create_architecture_diagram()
    create_dataset_overview(df)
    create_rating_distribution(df)
    create_category_distribution(df)
    create_price_distribution(df)
    create_correlation_heatmap(df)
    create_distance_vs_rating(df)
    create_top_popularity(df)
    create_safety_vs_kidfriendly(df)
    
    print("\n" + "="*60)
    print("ALL FIGURES GENERATED SUCCESSFULLY!")
    print(f"Figures saved in: {output_dir.absolute()}")
    print("="*60)


if __name__ == "__main__":
    main()
