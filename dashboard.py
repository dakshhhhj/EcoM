
"""
Australian Metropolitan Freight Network Analysis Platform
Professional analytical dashboard for freight prediction research
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Freight Network Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# PROFESSIONAL STYLING
# ============================================================================
st.markdown("""
    <style>
    /* Import professional fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global styling */
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main content area - neutral background */
    .main {
        background-color: #0f0f0f;
        padding: 2rem;
    }

    /* Sidebar - matching neutral background */
    [data-testid="stSidebar"] {
        background-color: #0f0f0f;
        padding: 2rem 1rem;
        border-right: 1px solid #2d2d2d;
    }

    [data-testid="stSidebar"] > div:first-child {
        background-color: #0f0f0f;
    }

    /* Sidebar title */
    [data-testid="stSidebar"] h1 {
        font-size: 1.5rem;
        color: #f5f5f5;
        font-weight: 600;
    }

    /* Sidebar text */
    [data-testid="stSidebar"] .css-1d391kg, 
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #d0d0d0;
    }

    /* Radio buttons */
    [data-testid="stSidebar"] [data-testid="stRadio"] > label {
        color: #f5f5f5;
        font-weight: 500;
    }

    /* Headers */
    h1 {
        color: #f5f5f5;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }

    h2 {
        color: #e5e5e5;
        font-weight: 600;
        font-size: 1.75rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #3d3d3d;
        padding-bottom: 0.5rem;
    }

    h3 {
        color: #d0d0d0;
        font-weight: 600;
        font-size: 1.25rem;
        margin-top: 1.5rem;
    }

    h4 {
        color: #d0d0d0;
        font-weight: 600;
        font-size: 1.1rem;
    }

    /* Content cards - white background */
    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        background-color: #1a1a1a;
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.5);
    }

    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 600;
        color: #f5f5f5;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.9rem;
        font-weight: 500;
        color: #a0a0a0;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* DataFrames */
    .dataframe {
        font-size: 0.9rem;
        border: 1px solid #3d3d3d;
        background-color: #1a1a1a;
    }

    .dataframe th {
        background-color: #252525;
        color: #e5e5e5;
        font-weight: 600;
        text-align: left;
        padding: 12px;
    }

    .dataframe td {
        padding: 10px 12px;
        border-bottom: 1px solid #2d2d2d;
        background-color: #1a1a1a;
        color: #d0d0d0;
    }

    /* Info/Warning/Success boxes */
    .stAlert {
        border-radius: 8px;
        padding: 1rem 1.25rem;
        margin: 1rem 0;
        border-left: 4px solid;
        background-color: #1a1a1a;
    }

    /* Success box */
    div[data-baseweb="notification"][kind="success"] {
        background-color: #0d2e1a;
        border-left-color: #22c55e;
        color: #86efac;
    }

    /* Info box */
    div[data-baseweb="notification"][kind="info"] {
        background-color: #0c1f3a;
        border-left-color: #3b82f6;
        color: #93c5fd;
    }

    /* Warning box */
    div[data-baseweb="notification"][kind="warning"] {
        background-color: #3a2f0b;
        border-left-color: #f59e0b;
        color: #fbbf24;
    }

    /* Error box */
    div[data-baseweb="notification"][kind="error"] {
        background-color: #3a0f0f;
        border-left-color: #ef4444;
        color: #fca5a5;
    }

    /* Buttons */
    .stButton > button {
        background-color: #3b82f6;
        color: #f5f5f5;
        border: none;
        border-radius: 6px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
        transition: all 0.2s;
    }

    .stButton > button:hover {
        background-color: #2563eb;
        box-shadow: 0 4px 6px rgba(0,0,0,0.4);
    }

    /* Select boxes */
    [data-baseweb="select"] {
        background-color: #1a1a1a;
        border-radius: 6px;
    }

    /* Dividers */
    hr {
        margin: 2rem 0;
        border: none;
        border-top: 1px solid #3d3d3d;
    }

    /* Block container */
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
        background-color: #0f0f0f;
    }

    /* Plotly charts background */
    .js-plotly-plot {
        background-color: #0f0f0f;
        border-radius: 8px;
        padding: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING
# ============================================================================
@st.cache_data
def load_data():
    try:
        nowcast_summary = pd.read_csv('all_cities_nowcast_summary.csv')
        forecast_summary = pd.read_csv('big3_forecast_summary.csv')

        sydney_nowcast = pd.read_csv('sydney_nowcast_predictions.csv')
        sydney_nowcast['Date'] = pd.to_datetime(sydney_nowcast['Date'])

        melbourne_nowcast = pd.read_csv('melbourne_nowcast_predictions.csv')
        melbourne_nowcast['Date'] = pd.to_datetime(melbourne_nowcast['Date'])

        brisbane_nowcast = pd.read_csv('brisbane_nowcast_predictions.csv')
        brisbane_nowcast['Date'] = pd.to_datetime(brisbane_nowcast['Date'])

        sydney_forecast = pd.read_csv('sydney_forecast_1Q_predictions.csv')
        sydney_forecast['Date'] = pd.to_datetime(sydney_forecast['Date'])

        melbourne_forecast = pd.read_csv('melbourne_forecast_1Q_predictions.csv')
        melbourne_forecast['Date'] = pd.to_datetime(melbourne_forecast['Date'])

        brisbane_forecast = pd.read_csv('brisbane_forecast_1Q_predictions.csv')
        brisbane_forecast['Date'] = pd.to_datetime(brisbane_forecast['Date'])

        return {
            'nowcast_summary': nowcast_summary,
            'forecast_summary': forecast_summary,
            'nowcast_preds': {
                'Sydney': sydney_nowcast,
                'Melbourne': melbourne_nowcast,
                'Brisbane': brisbane_nowcast
            },
            'forecast_preds': {
                'Sydney': sydney_forecast,
                'Melbourne': melbourne_forecast,
                'Brisbane': brisbane_forecast
            }
        }
    except FileNotFoundError as e:
        st.error(f"Data file not found: {e}")
        st.info("Please ensure all CSV files are in the same directory as this script.")
        return None

data = load_data()

if data is None:
    st.stop()

# ============================================================================
# NAVIGATION
# ============================================================================
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select View",
    ["Overview", "Nowcasting Analysis", "Forecasting Analysis", "Research Findings"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Study Information")
st.sidebar.markdown("""
**Dataset**: Australian BITRE  
**Period**: 2001-2018 (72 quarters)  
**Cities**: 8 capital cities  
**Test Period**: 2015-2018 (15 quarters)
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### Model Types")
st.sidebar.markdown("""
**Nowcasting**: Same-quarter freight estimation using interstate patterns

**Forecasting**: Next-quarter prediction using lagged features
""")

st.sidebar.markdown("---")
st.sidebar.markdown("### Technical Details")
st.sidebar.markdown("""
**Algorithm**: Ridge Regression  
**Regularization**: α = 10.0  
**Feature Selection**: Top 5 by correlation  
**Validation**: Time series split
""")

# ============================================================================
# PAGE: OVERVIEW
# ============================================================================
if page == "Overview":
    st.title("Australian Metropolitan Freight Network Analysis")
    st.markdown("### Comparative Study: Nowcasting vs Forecasting Approaches")

    st.markdown("---")

    # Key performance metrics
    st.markdown("## Performance Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Best Nowcasting",
            value="Sydney",
            delta="R² = 0.870"
        )

    with col2:
        st.metric(
            label="Cities Analyzed",
            value="8",
            delta="All capitals"
        )

    with col3:
        st.metric(
            label="Nowcast Success Rate",
            value="37.5%",
            delta="3 of 8 cities"
        )

    with col4:
        st.metric(
            label="Forecast Success Rate",
            value="33.3%",
            delta="1 of 3 cities"
        )

    st.markdown("---")

    # Comparative tables
    st.markdown("## Model Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Nowcasting Performance")

        nowcast_df = data['nowcast_summary'].copy()
        nowcast_df['Status'] = nowcast_df['Test_R2'].apply(
            lambda x: 'Excellent' if x > 0.7 else 'Good' if x > 0.3 else 'Failed'
        )

        display_df = nowcast_df[['City', 'Population_M', 'Test_R2', 'Test_MAPE', 'Status']].copy()
        display_df = display_df.sort_values('Population_M', ascending=False)
        display_df.columns = ['City', 'Population (M)', 'R² Score', 'MAPE (%)', 'Status']
        display_df['R² Score'] = display_df['R² Score'].apply(lambda x: f"{x:.4f}" if x > -10 else "N/A")
        display_df['MAPE (%)'] = display_df['MAPE (%)'].apply(lambda x: f"{x:.2f}")

        st.dataframe(display_df, use_container_width=True, height=350, hide_index=True)

    with col2:
        st.markdown("#### Forecasting Performance (1Q Ahead)")

        forecast_df = data['forecast_summary'].copy()
        forecast_1q = forecast_df[forecast_df['Horizon'] == '1Q'].copy()

        forecast_1q['Status'] = forecast_1q['Test_R2'].apply(
            lambda x: 'Good' if x > 0.5 else 'Moderate' if x > 0 else 'Failed'
        )

        display_fc = forecast_1q[['City', 'Test_R2', 'Test_MAPE', 'Status']].copy()
        display_fc.columns = ['City', 'R² Score', 'MAPE (%)', 'Status']
        display_fc['R² Score'] = display_fc['R² Score'].apply(lambda x: f"{x:.4f}")
        display_fc['MAPE (%)'] = display_fc['MAPE (%)'].apply(lambda x: f"{x:.2f}")

        st.dataframe(display_fc, use_container_width=True, height=350, hide_index=True)

    st.markdown("---")

    # Key findings
    st.markdown("## Primary Findings")

    col1, col2 = st.columns(2)

    with col1:
        st.success("""
        **Nowcasting Success**

        Three major cities demonstrate strong spatial network integration:
        - Sydney: R² = 0.870 (excellent)
        - Brisbane: R² = 0.602 (good)
        - Melbourne: R² = 0.359 (moderate)

        Population threshold identified: > 2.6M required for predictability
        """)

    with col2:
        st.warning("""
        **Forecasting Mixed Results**

        Temporal predictability varies significantly by city:
        - Brisbane: R² = 0.657 (successful)
        - Sydney: R² = -0.298 (failed)
        - Melbourne: R² = -3.094 (failed)

        Finding: Spatial coupling ≠ temporal predictability
        """)

# ============================================================================
# PAGE: NOWCASTING
# ============================================================================
elif page == "Nowcasting Analysis":
    st.title("Nowcasting Analysis")
    st.markdown("### Same-Quarter Freight Estimation Using Interstate Patterns")

    st.markdown("---")

    city = st.selectbox("Select City for Detailed Analysis", ["Sydney", "Melbourne", "Brisbane"])

    city_nowcast = data['nowcast_summary'][data['nowcast_summary']['City'] == city].iloc[0]
    predictions = data['nowcast_preds'][city]

    # Performance metrics
    st.markdown("## Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Population", f"{city_nowcast['Population_M']:.1f}M")

    with col2:
        r2_val = city_nowcast['Test_R2']
        status = "Excellent" if r2_val > 0.7 else "Good" if r2_val > 0.3 else "Poor"
        st.metric("Test R²", f"{r2_val:.4f}", delta=status)

    with col3:
        st.metric("MAPE", f"{city_nowcast['Test_MAPE']:.2f}%")

    with col4:
        st.metric("MAE", f"{city_nowcast['Test_MAE']:.4f}")

    st.markdown("---")

    # Visualization
    st.markdown("## Prediction Accuracy")

    col1, col2 = st.columns([2.5, 1])

    with col1:
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=predictions['Date'],
            y=predictions['Actual'],
            mode='lines+markers',
            name='Actual',
            line=dict(color='#2563eb', width=2.5),
            marker=dict(size=7)
        ))

        fig.add_trace(go.Scatter(
            x=predictions['Date'],
            y=predictions['Predicted'],
            mode='lines+markers',
            name='Predicted',
            line=dict(color='#dc2626', width=2.5, dash='dash'),
            marker=dict(size=7)
        ))

        fig.update_layout(
            title=f"{city} Freight Volume: Actual vs Predicted",
            xaxis_title='Quarter',
            yaxis_title='Freight Volume (billion tonne-km)',
            hovermode='x unified',
            height=450,
            plot_bgcolor='#0f0f0f',
            paper_bgcolor='#0f0f0f',
            font=dict(family='Inter', size=12, color='#d0d0d0'),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )

        fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#2d2d2d')
        fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#2d2d2d')

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### Accuracy Statistics")

        within_1 = (predictions['Pct_Error'] < 1).sum()
        within_2 = (predictions['Pct_Error'] < 2).sum()
        within_5 = (predictions['Pct_Error'] < 5).sum()
        total = len(predictions)

        st.info(f"""
        **Prediction Accuracy**

        Within ±1%: {within_1}/{total} ({within_1/total*100:.0f}%)

        Within ±2%: {within_2}/{total} ({within_2/total*100:.0f}%)

        Within ±5%: {within_5}/{total} ({within_5/total*100:.0f}%)

        **Error Statistics**

        Maximum: {predictions['Error'].max():.4f}

        Mean: {predictions['Error'].mean():.4f}

        Std Dev: {predictions['Error'].std():.4f}
        """)

    # Detailed results table
    st.markdown("---")
    st.markdown("## Detailed Predictions")

    display_preds = predictions.copy()
    display_preds['Date'] = display_preds['Date'].dt.strftime('%Y-Q%q')
    display_preds.columns = ['Quarter', 'Actual', 'Predicted', 'Absolute Error', 'Percentage Error']
    display_preds['Actual'] = display_preds['Actual'].apply(lambda x: f"{x:.4f}")
    display_preds['Predicted'] = display_preds['Predicted'].apply(lambda x: f"{x:.4f}")
    display_preds['Absolute Error'] = display_preds['Absolute Error'].apply(lambda x: f"{x:.4f}")
    display_preds['Percentage Error'] = display_preds['Percentage Error'].apply(lambda x: f"{x:.2f}%")

    st.dataframe(display_preds, use_container_width=True, height=400, hide_index=True)

# ============================================================================
# PAGE: FORECASTING
# ============================================================================
elif page == "Forecasting Analysis":
    st.title("Forecasting Analysis")
    st.markdown("### Next-Quarter Prediction Using Lagged Features")

    st.markdown("---")

    # Performance overview
    st.markdown("## Comparative Performance")

    forecast_1q = data['forecast_summary'][data['forecast_summary']['Horizon'] == '1Q']

    fig = go.Figure()

    colors = ['#22c55e' if r2 > 0.5 else '#f59e0b' if r2 > 0 else '#ef4444' 
              for r2 in forecast_1q['Test_R2']]

    fig.add_trace(go.Bar(
        x=forecast_1q['City'],
        y=forecast_1q['Test_R2'],
        marker_color=colors,
        text=forecast_1q['Test_R2'].apply(lambda x: f"{x:.3f}"),
        textposition='outside',
        textfont=dict(size=13, family='Inter')
    ))

    fig.add_hline(y=0, line_dash="solid", line_color='#6b7280', line_width=1.5, 
                  annotation_text="Baseline", annotation_position="right")
    fig.add_hline(y=0.5, line_dash="dash", line_color='#22c55e', line_width=1.5,
                  annotation_text="Good Performance (0.5)", annotation_position="right")

    fig.update_layout(
        title="1-Quarter Ahead Forecasting Performance",
        xaxis_title='City',
        yaxis_title='R² Score',
        height=450,
        plot_bgcolor='#0f0f0f',
        paper_bgcolor='#0f0f0f',
        font=dict(family='Inter', size=12, color='#d0d0d0'),
        showlegend=False
    )

    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#2d2d2d', zeroline=True)

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # City-specific analysis
    st.markdown("## Detailed City Analysis")

    city = st.selectbox("Select City", ["Brisbane", "Sydney", "Melbourne"])

    city_forecast = data['forecast_preds'][city]
    city_metrics = forecast_1q[forecast_1q['City'] == city].iloc[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("1Q Forecast R²", f"{city_metrics['Test_R2']:.4f}")

    with col2:
        st.metric("MAPE", f"{city_metrics['Test_MAPE']:.2f}%")

    with col3:
        status = "Success" if city_metrics['Test_R2'] > 0 else "Failed"
        st.metric("Classification", status)

    if city_metrics['Test_R2'] > 0:
        st.success(f"""
        **{city} Forecasting: Successful**

        The model achieves R² = {city_metrics['Test_R2']:.4f}, indicating that {city_metrics['Test_R2']*100:.1f}% 
        of variance in next-quarter freight can be explained by current-quarter interstate patterns.

        This enables proactive logistics planning with reliable 1-quarter lead time.
        """)
    else:
        st.error(f"""
        **{city} Forecasting: Unsuccessful**

        Negative R² = {city_metrics['Test_R2']:.4f} indicates that simple lagged regression fails to 
        capture {city}'s temporal dynamics.

        **Technical Explanation**: This suggests strong autocorrelation in {city}'s freight time series. 
        The freight volume in quarter N+1 depends heavily on quarter N's own value, not just on 
        interstate patterns from quarter N.

        **Recommendation**: Employ city-specific time series models (ARIMA, SARIMA, or VAR) that 
        explicitly model autocorrelation structure.
        """)

    st.markdown("---")

    # Predictions table
    st.markdown("### Forecast Predictions")

    display_fc = city_forecast.copy()
    display_fc['Date'] = display_fc['Date'].dt.strftime('%Y-Q%q')
    display_fc.columns = ['Quarter', 'Actual', 'Predicted', 'Absolute Error', 'Percentage Error']
    display_fc['Actual'] = display_fc['Actual'].apply(lambda x: f"{x:.4f}")
    display_fc['Predicted'] = display_fc['Predicted'].apply(lambda x: f"{x:.4f}")
    display_fc['Absolute Error'] = display_fc['Absolute Error'].apply(lambda x: f"{x:.4f}")
    display_fc['Percentage Error'] = display_fc['Percentage Error'].apply(lambda x: f"{x:.2f}%")

    st.dataframe(display_fc, use_container_width=True, height=400, hide_index=True)

# ============================================================================
# PAGE: RESEARCH FINDINGS
# ============================================================================
elif page == "Research Findings":
    st.title("Research Findings")
    st.markdown("### Key Insights and Implications")

    st.markdown("---")

    # Finding 1: Population threshold
    st.markdown("## Finding 1: Population Threshold Effect in Nowcasting")

    nowcast_df = data['nowcast_summary']

    # Clean data for visualization
    plot_df = nowcast_df[nowcast_df['Test_R2'] > -10].copy()

    fig = px.scatter(
        plot_df,
        x='Population_M',
        y='Test_R2',
        size='Population_M',
        color='Test_R2',
        hover_data=['City'],
        text='City',
        color_continuous_scale='RdYlGn',
        labels={'Population_M': 'Population (Millions)', 'Test_R2': 'Nowcasting R²'}
    )

    fig.add_hline(y=0.3, line_dash="dash", line_color='#3b82f6', line_width=2,
                  annotation_text="Performance Threshold (R² = 0.3)", 
                  annotation_position="top right")
    fig.add_vline(x=2.6, line_dash="dash", line_color='#3b82f6', line_width=2,
                  annotation_text="Population Threshold (2.6M)",
                  annotation_position="top right")

    fig.update_traces(textposition='top center', textfont=dict(size=11, family='Inter'))
    fig.update_layout(
        title="Population vs Nowcasting Performance",
        height=500,
        plot_bgcolor='#0f0f0f',
        paper_bgcolor='#0f0f0f',
        font=dict(family='Inter', size=12, color='#d0d0d0'),
        showlegend=False
    )

    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#2d2d2d')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#2d2d2d', range=[-0.5, 1])

    st.plotly_chart(fig, use_container_width=True)

    st.success("""
    **Primary Finding**: Cities above 2.6M population demonstrate predictable freight patterns in nowcasting, 
    while smaller cities show no predictable relationship (R² < 0).

    **Interpretation**: Freight network integration requires sufficient economic scale. Only major metropolitan 
    areas (Sydney, Brisbane, Melbourne) participate in systemic interstate freight coupling. Smaller cities 
    operate independently with local factors dominating freight movements.
    """)

    st.markdown("---")

    # Finding 2: Differential predictability
    st.markdown("## Finding 2: Differential Temporal Predictability")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Brisbane: Success Case")
        st.metric("Forecast R²", "0.657", delta="Good")

        st.info("""
        **Characteristics**:
        - Stable quarterly freight cycles
        - Predictable interstate coupling
        - Less volatile freight patterns

        **Hypothesis**:
        Brisbane's freight composition (agriculture, mining, resource exports) 
        follows more predictable seasonal and quarterly patterns compared to 
        service-oriented economies.
        """)

    with col2:
        st.markdown("### Sydney & Melbourne: Failure Cases")
        st.metric("Sydney R²", "-0.298", delta="Failed")
        st.metric("Melbourne R²", "-3.094", delta="Failed")

        st.warning("""
        **Characteristics**:
        - High temporal volatility
        - Strong autocorrelation
        - Event-driven fluctuations

        **Explanation**:
        Negative R² indicates model performs worse than mean prediction. 
        This reveals strong dependence on previous own values (autocorrelation) 
        rather than interstate patterns.
        """)

    st.markdown("---")

    # Finding 3: Spatial vs temporal
    st.markdown("## Finding 3: Spatial vs Temporal Integration")

    comparison_data = []
    forecast_1q = data['forecast_summary'][data['forecast_summary']['Horizon'] == '1Q']

    for city in ['Sydney', 'Melbourne', 'Brisbane']:
        nowcast_r2 = nowcast_df[nowcast_df['City'] == city]['Test_R2'].values[0]
        forecast_r2 = forecast_1q[forecast_1q['City'] == city]['Test_R2'].values[0]

        comparison_data.append({
            'City': city,
            'Nowcasting R²': f"{nowcast_r2:.4f}",
            'Forecasting R²': f"{forecast_r2:.4f}",
            'Difference': f"{nowcast_r2 - forecast_r2:.4f}"
        })

    comparison_df = pd.DataFrame(comparison_data)

    st.dataframe(comparison_df, use_container_width=True, hide_index=True)

    st.info("""
    **Key Insight**: Spatial integration (cross-city correlation in same time period) is substantially 
    stronger than temporal predictability (forecasting future from past) for Sydney and Melbourne.

    **Implications**:
    1. Cities are tightly coupled contemporaneously (same-quarter freight moves together)
    2. Future quarters depend more on city-specific temporal dynamics than interstate patterns
    3. Different modeling approaches required: spatial models (nowcast) vs time series models (forecast)

    **Theoretical Contribution**: This demonstrates that freight network integration operates 
    differently across spatial and temporal dimensions, challenging assumptions of unified 
    spatio-temporal predictability.
    """)

    st.markdown("---")

    # Methodology evaluation
    st.markdown("## Methodological Evaluation")

    col1, col2 = st.columns(2)

    with col1:
        st.success("""
        **Strengths**

        - Comprehensive scope (8 cities, 72 quarters)
        - Dual modeling approach (nowcast + forecast)
        - Rigorous time series validation (15-quarter holdout)
        - Honest evaluation (reported negative results)
        - Novel finding (scale-dependent integration)
        - Clear population threshold (2.6M)
        - Excellent nowcasting performance (Sydney R² = 0.87)
        """)

    with col2:
        st.warning("""
        **Limitations & Future Directions**

        - Simple lagged regression insufficient for Sydney/Melbourne forecasting
        - Missing autocorrelation modeling
        - No seasonal decomposition
        - Lack of confidence intervals
        - Static feature selection (top 5 by correlation)

        **Recommendations**:
        - Implement ARIMA/SARIMA for city-specific forecasting
        - Test Vector Autoregression (VAR) for multivariate dependencies
        - Add confidence intervals using bootstrap
        - Incorporate external factors (fuel prices, economic indicators)
        """)