import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Set page configuration
st.set_page_config(
    page_title="Crimes Against Women in India",
    page_icon="🚺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF4B4B;
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(90deg, #FFE5E5 0%, #FFB3B3 100%);
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.8rem;
        color: #721c24;
        padding: 1rem;
        background-color: #f8d7da;
        border-radius: 5px;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
        border-left: 5px solid #dc3545;
    }
    .stButton>button {
        background-color: #dc3545;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Create sample dataset (replace with actual data loading)
@st.cache_data
def load_data():
    """
    Sample crime data against women in India (2001-2021)
    Replace this with actual data loading from CSV/API
    """
    np.random.seed(42)
    
    states = ['Uttar Pradesh', 'Maharashtra', 'West Bengal', 'Madhya Pradesh', 
              'Rajasthan', 'Bihar', 'Tamil Nadu', 'Karnataka', 'Assam', 
              'Odisha', 'Gujarat', 'Telangana', 'Andhra Pradesh', 'Haryana', 
              'Delhi', 'Punjab', 'Jharkhand', 'Chhattisgarh', 'Kerala']
    
    years = list(range(2001, 2022))
    
    crime_types = ['Rape', 'Kidnapping & Abduction', 'Dowry Deaths', 
                   'Assault on Women', 'Insult to Modesty', 'Cruelty by Husband',
                   'Trafficking', 'Cyber Crimes Against Women']
    
    data = []
    
    for year in years:
        for state in states:
            for crime in crime_types:
                # Generate realistic data patterns
                if state in ['Uttar Pradesh', 'Maharashtra', 'West Bengal']:
                    base_rate = 500 + (year - 2001) * 20
                elif state in ['Bihar', 'Madhya Pradesh', 'Rajasthan']:
                    base_rate = 400 + (year - 2001) * 15
                else:
                    base_rate = 300 + (year - 2001) * 10
                
                # Crime-specific multipliers
                crime_multiplier = {
                    'Rape': 0.8,
                    'Kidnapping & Abduction': 1.2,
                    'Dowry Deaths': 0.4,
                    'Assault on Women': 1.5,
                    'Insult to Modesty': 0.6,
                    'Cruelty by Husband': 1.8,
                    'Trafficking': 0.3,
                    'Cyber Crimes Against Women': 0.1 + (year - 2001) * 0.05
                }
                
                cases = int(base_rate * crime_multiplier[crime] * (1 + np.random.randn() * 0.2))
                
                data.append({
                    'Year': year,
                    'State': state,
                    'Crime Type': crime,
                    'Cases': max(0, cases)
                })
    
    return pd.DataFrame(data)

# Load data
df = load_data()

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/india.png", width=100)
    st.title("Crime Analytics")
    st.markdown("---")
    
    # Filters
    st.header("Filter Data")
    
    selected_years = st.slider("Select Year Range", 
                               min_value=int(df['Year'].min()),
                               max_value=int(df['Year'].max()),
                               value=(2010, 2021))
    
    selected_states = st.multiselect("Select States",
                                     options=sorted(df['State'].unique()),
                                     default=['Uttar Pradesh', 'Maharashtra', 'Delhi', 'West Bengal'])
    
    selected_crimes = st.multiselect("Select Crime Types",
                                     options=sorted(df['Crime Type'].unique()),
                                     default=['Rape', 'Kidnapping & Abduction', 'Dowry Deaths'])
    
    chart_theme = st.selectbox("Chart Theme", 
                              ['darkgrid', 'whitegrid', 'dark', 'white', 'ticks'])
    
    st.markdown("---")
    st.markdown("### About")
    st.info("This dashboard provides insights into crimes against women in India using data from 2001-2021.")
    
    if st.button("🔄 Refresh Data"):
        st.cache_data.clear()
        st.experimental_rerun()

# Filter data based on selections
filtered_df = df[
    (df['Year'].between(selected_years[0], selected_years[1])) &
    (df['State'].isin(selected_states)) &
    (df['Crime Type'].isin(selected_crimes))
]

# Main content
st.markdown('<h1 class="main-header">🚺 Crimes Against Women in India: Comprehensive Analysis</h1>', 
            unsafe_allow_html=True)

# Key Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_cases = filtered_df['Cases'].sum()
    st.markdown(f'''
    <div class="metric-card">
        <h3 style="color: #6c757d;">Total Cases</h3>
        <h2 style="color: #dc3545;">{total_cases:,.0f}</h2>
        <p>Reported Incidents</p>
    </div>
    ''', unsafe_allow_html=True)

with col2:
    avg_cases = filtered_df['Cases'].mean()
    st.markdown(f'''
    <div class="metric-card">
        <h3 style="color: #6c757d;">Average Cases</h3>
        <h2 style="color: #dc3545;">{avg_cases:,.0f}</h2>
        <p>Per Year per Crime</p>
    </div>
    ''', unsafe_allow_html=True)

with col3:
    worst_state = filtered_df.groupby('State')['Cases'].sum().idxmax()
    st.markdown(f'''
    <div class="metric-card">
        <h3 style="color: #6c757d;">Worst Affected</h3>
        <h2 style="color: #dc3545;">{worst_state}</h2>
        <p>State/UT</p>
    </div>
    ''', unsafe_allow_html=True)

with col4:
    worst_crime = filtered_df.groupby('Crime Type')['Cases'].sum().idxmax()
    st.markdown(f'''
    <div class="metric-card">
        <h3 style="color: #6c757d;">Most Common Crime</h3>
        <h2 style="color: #dc3545;">{worst_crime}</h2>
        <p>Type</p>
    </div>
    ''', unsafe_allow_html=True)

st.markdown("---")

# Tabs for different visualizations
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Time Series Analysis", 
    "🗺️ State-wise Analysis", 
    "📊 Crime Type Distribution",
    "🔥 Heatmap & Correlations",
    "📉 Comparative Analysis"
])

with tab1:
    st.markdown('<h2 class="sub-header">Temporal Trends in Crimes Against Women</h2>', 
                unsafe_allow_html=True)
    
    # Time series plot
    fig, ax = plt.subplots(figsize=(14, 6))
    sns.set_theme(style=chart_theme)
    
    yearly_data = filtered_df.groupby(['Year', 'Crime Type'])['Cases'].sum().reset_index()
    
    for crime in selected_crimes:
        crime_data = yearly_data[yearly_data['Crime Type'] == crime]
        ax.plot(crime_data['Year'], crime_data['Cases'], marker='o', linewidth=2, 
                markersize=6, label=crime)
    
    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('Number of Cases', fontsize=12)
    ax.set_title('Crime Trends Over Time', fontsize=16, fontweight='bold')
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Year-over-year growth
    st.markdown("### 📊 Year-over-Year Growth Analysis")
    yearly_total = filtered_df.groupby('Year')['Cases'].sum().reset_index()
    yearly_total['Growth'] = yearly_total['Cases'].pct_change() * 100
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig2, ax2 = plt.subplots(figsize=(10, 5))
        bars = ax2.bar(yearly_total['Year'], yearly_total['Cases'], color='#FF6B6B')
        ax2.set_xlabel('Year')
        ax2.set_ylabel('Total Cases')
        ax2.set_title('Yearly Total Cases')
        ax2.tick_params(axis='x', rotation=45)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height):,}', ha='center', va='bottom')
        
        plt.tight_layout()
        st.pyplot(fig2)
    
    with col2:
        fig3, ax3 = plt.subplots(figsize=(10, 5))
        ax3.plot(yearly_total['Year'][1:], yearly_total['Growth'][1:], 
                marker='s', linewidth=2, markersize=8, color='#4ECDC4')
        ax3.axhline(y=0, color='red', linestyle='--', alpha=0.7)
        ax3.fill_between(yearly_total['Year'][1:], yearly_total['Growth'][1:], 0,
                        where=(yearly_total['Growth'][1:] >= 0), color='green', alpha=0.3)
        ax3.fill_between(yearly_total['Year'][1:], yearly_total['Growth'][1:], 0,
                        where=(yearly_total['Growth'][1:] < 0), color='red', alpha=0.3)
        ax3.set_xlabel('Year')
        ax3.set_ylabel('Growth Rate (%)')
        ax3.set_title('Year-over-Year Growth Rate')
        ax3.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        st.pyplot(fig3)

with tab2:
    st.markdown('<h2 class="sub-header">State-wise Distribution of Crimes</h2>', 
                unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # State-wise total cases
        state_data = filtered_df.groupby('State')['Cases'].sum().sort_values(ascending=True).tail(10)
        
        fig4, ax4 = plt.subplots(figsize=(10, 8))
        colors = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(state_data)))
        bars = ax4.barh(state_data.index, state_data.values, color=colors)
        ax4.set_xlabel('Total Cases', fontsize=12)
        ax4.set_title('Top 10 States with Highest Crime Rate', fontsize=14, fontweight='bold')
        
        # Add value labels
        for i, (bar, val) in enumerate(zip(bars, state_data.values)):
            ax4.text(val, bar.get_y() + bar.get_height()/2, 
                    f'{int(val):,}', ha='left', va='center', fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig4)
    
    with col2:
        # State-wise crime distribution for selected crime types
        pivot_state_crime = filtered_df.groupby(['State', 'Crime Type'])['Cases'].sum().unstack()
        
        fig5, ax5 = plt.subplots(figsize=(12, 8))
        pivot_state_crime.loc[state_data.index[::-1]].plot(kind='barh', ax=ax5, width=0.8)
        ax5.set_xlabel('Number of Cases', fontsize=12)
        ax5.set_title('Crime Type Distribution by State', fontsize=14, fontweight='bold')
        ax5.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        plt.tight_layout()
        st.pyplot(fig5)
    
    # Crime per capita analysis (simulated)
    st.markdown("### 📍 Crime Rate per 100,000 Women (Estimated)")
    
    # Simulated population data
    population_data = {
        'Uttar Pradesh': 20000000, 'Maharashtra': 15000000, 'West Bengal': 12000000,
        'Madhya Pradesh': 10000000, 'Rajasthan': 9000000, 'Bihar': 11000000,
        'Tamil Nadu': 8000000, 'Karnataka': 7500000, 'Assam': 4000000,
        'Odisha': 5000000, 'Gujarat': 7000000, 'Telangana': 4500000,
        'Andhra Pradesh': 5500000, 'Haryana': 3500000, 'Delhi': 2500000,
        'Punjab': 3000000, 'Jharkhand': 4000000, 'Chhattisgarh': 3500000, 'Kerala': 3800000
    }
    
    filtered_df['Population'] = filtered_df['State'].map(population_data)
    filtered_df['Crime_Rate'] = (filtered_df['Cases'] / filtered_df['Population']) * 100000
    
    crime_rate_by_state = filtered_df.groupby('State')['Crime_Rate'].mean().sort_values(ascending=False).head(10)
    
    fig6, ax6 = plt.subplots(figsize=(10, 6))
    ax6.bar(range(len(crime_rate_by_state)), crime_rate_by_state.values, color='#FF9999')
    ax6.set_xticks(range(len(crime_rate_by_state)))
    ax6.set_xticklabels(crime_rate_by_state.index, rotation=45, ha='right')
    ax6.set_xlabel('State')
    ax6.set_ylabel('Crime Rate per 100,000 Women')
    ax6.set_title('Top 10 States by Crime Rate (per 100,000 women)')
    
    plt.tight_layout()
    st.pyplot(fig6)

with tab3:
    st.markdown('<h2 class="sub-header">Crime Type Analysis and Distribution</h2>', 
                unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart for crime distribution
        crime_distribution = filtered_df.groupby('Crime Type')['Cases'].sum()
        
        fig7, ax7 = plt.subplots(figsize=(10, 8))
        colors = plt.cm.Set3(np.linspace(0, 1, len(crime_distribution)))
        wedges, texts, autotexts = ax7.pie(crime_distribution.values, 
                                           labels=crime_distribution.index,
                                           autopct=lambda pct: f'{pct:.1f}%\n({int(pct*sum(crime_distribution.values)/100):,})',
                                           colors=colors,
                                           textprops={'fontsize': 10})
        ax7.set_title('Distribution of Crime Types', fontsize=16, fontweight='bold')
        
        plt.setp(autotexts, size=9, weight="bold", color="white")
        plt.setp(texts, size=10)
        
        st.pyplot(fig7)
    
    with col2:
        # Box plot for crime distribution
        fig8, ax8 = plt.subplots(figsize=(12, 6))
        sns.boxplot(data=filtered_df, x='Crime Type', y='Cases', ax=ax8, palette='Set2')
        ax8.set_xlabel('Crime Type', fontsize=12)
        ax8.set_ylabel('Number of Cases', fontsize=12)
        ax8.set_title('Distribution of Cases by Crime Type', fontsize=14, fontweight='bold')
        ax8.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        st.pyplot(fig8)
    
    # Crime severity index
    st.markdown("### 📊 Crime Severity Index")
    
    crime_stats = filtered_df.groupby('Crime Type').agg({
        'Cases': ['mean', 'std', 'max', 'min', 'count']
    }).round(2)
    
    crime_stats.columns = ['Average Cases', 'Std Dev', 'Maximum', 'Minimum', 'Count']
    crime_stats = crime_stats.reset_index()
    
    st.dataframe(crime_stats, use_container_width=True)

with tab4:
    st.markdown('<h2 class="sub-header">Correlation Analysis and Heatmaps</h2>', 
                unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Heatmap of crimes by state and year
        heatmap_data = filtered_df.groupby(['Year', 'State'])['Cases'].sum().unstack()
        
        fig9, ax9 = plt.subplots(figsize=(14, 8))
        sns.heatmap(heatmap_data.T, cmap='YlOrRd', annot=False, fmt='g', 
                   cbar_kws={'label': 'Number of Cases'}, ax=ax9)
        ax9.set_title('Crime Intensity Heatmap: States vs Years', fontsize=14, fontweight='bold')
        ax9.set_xlabel('Year')
        ax9.set_ylabel('State')
        
        plt.tight_layout()
        st.pyplot(fig9)
    
    with col2:
        # Correlation matrix for different crime types
        crime_corr = filtered_df.pivot_table(index=['Year', 'State'], 
                                            columns='Crime Type', 
                                            values='Cases').corr()
        
        fig10, ax10 = plt.subplots(figsize=(10, 8))
        sns.heatmap(crime_corr, annot=True, fmt='.2f', cmap='RdBu_r', 
                   center=0, square=True, ax=ax10,
                   cbar_kws={'label': 'Correlation Coefficient'})
        ax10.set_title('Correlation Between Different Crime Types', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        st.pyplot(fig10)
    
    # Year-wise crime composition
    st.markdown("### 📈 Crime Composition Over Years")
    
    year_crime_comp = filtered_df.groupby(['Year', 'Crime Type'])['Cases'].sum().unstack()
    year_crime_comp_pct = year_crime_comp.div(year_crime_comp.sum(axis=1), axis=0) * 100
    
    fig11, ax11 = plt.subplots(figsize=(14, 6))
    year_crime_comp_pct.plot(kind='area', stacked=True, ax=ax11, alpha=0.8, colormap='Set3')
    ax11.set_xlabel('Year')
    ax11.set_ylabel('Percentage (%)')
    ax11.set_title('Crime Type Composition Over Years (%)')
    ax11.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax11.set_ylim(0, 100)
    
    plt.tight_layout()
    st.pyplot(fig11)

with tab5:
    st.markdown('<h2 class="sub-header">Comparative and Trend Analysis</h2>', 
                unsafe_allow_html=True)
    
    # Decadal comparison
    st.markdown("### 📅 Decadal Comparison")
    
    df['Decade'] = pd.cut(df['Year'], bins=[2000, 2010, 2020], 
                         labels=['2001-2010', '2011-2020'])
    
    # Filter for selected states and crimes
    df_filtered = df[
        (df['State'].isin(selected_states)) &
        (df['Crime Type'].isin(selected_crimes))
    ]
    
    decadal_data = df_filtered.groupby(['Decade', 'Crime Type'])['Cases'].mean().unstack()
    
    fig12, ax12 = plt.subplots(figsize=(12, 6))
    decadal_data.plot(kind='bar', ax=ax12, width=0.8, colormap='Set2')
    ax12.set_xlabel('Decade')
    ax12.set_ylabel('Average Cases')
    ax12.set_title('Decadal Comparison of Crime Types')
    ax12.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax12.tick_params(axis='x', rotation=0)
    
    # Add value labels
    for container in ax12.containers:
        ax12.bar_label(container, fmt='%.0f', padding=3)
    
    plt.tight_layout()
    st.pyplot(fig12)
    
    # Top crime hotspots
    st.markdown("### 🔴 Crime Hotspots Analysis")
    
    hotspots = filtered_df.groupby('State').agg({
        'Cases': 'sum',
        'Crime_Rate': 'mean'
    }).sort_values('Cases', ascending=False).head(8)
    
    fig13, ax13 = plt.subplots(figsize=(12, 6))
    scatter = ax13.scatter(range(len(hotspots)), hotspots['Cases'], 
                          s=hotspots['Crime_Rate']*20, c=hotspots['Crime_Rate'], 
                          cmap='RdYlGn_r', alpha=0.6, edgecolors='black', linewidth=2)
    
    ax13.set_xticks(range(len(hotspots)))
    ax13.set_xticklabels(hotspots.index, rotation=45, ha='right')
    ax13.set_xlabel('State')
    ax13.set_ylabel('Total Cases')
    ax13.set_title('Crime Hotspots: Total Cases vs Crime Rate')
    
    # Add colorbar
    cbar = plt.colorbar(scatter)
    cbar.set_label('Crime Rate per 100,000 Women')
    
    # Add size legend
    for rate in [50, 100, 150, 200]:
        ax13.scatter([], [], s=rate*20, c='gray', alpha=0.5, 
                    label=f'Rate: {rate}')
    ax13.legend(scatterpoints=1, frameon=True, labelspacing=1, 
               title='Crime Rate', loc='upper right')
    
    plt.tight_layout()
    st.pyplot(fig13)

# Download data option
st.markdown("---")
st.markdown("### 📥 Download Filtered Data")

col1, col2 = st.columns([1, 3])
with col1:
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="Download as CSV",
        data=csv,
        file_name="crimes_against_women_india_filtered.csv",
        mime="text/csv",
    )

with col2:
    st.info("Download the filtered dataset for further analysis in Excel, SPSS, or other statistical software.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; padding: 1rem;'>
    <p>Data Source: National Crime Records Bureau (NCRB) | Sample Data for Demonstration</p>
    <p>Dashboard created with Streamlit, Matplotlib, and Seaborn</p>
    <p>⚠️ This dashboard uses sample data. Replace with official NCRB data for accurate analysis.</p>
</div>
""", unsafe_allow_html=True)
