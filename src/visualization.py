import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

def plot_wealth_distribution(df):
    fig = px.histogram(df, x="net_wealth", color="treatment_high_abundance", 
                       barmode="overlay", nbins=50, opacity=0.7,
                       color_discrete_map={0: "#EF553B", 1: "#636EFA"},
                       title="<b>Economy Health:</b> Net Wealth Distribution",
                       labels={"treatment_high_abundance": "Group (0=Control, 1=Treat)"})
    fig.update_layout(template="plotly_dark", xaxis_title="Net Wealth (Coins)", yaxis_title="Player Count")
    return fig

def plot_bayesian_posterior(uplift_dist, mean_val, ci_lower, ci_upper):
    """
    Visualizes the uncertainty. This is the 'Surprise Us' chart.
    """
    fig = px.histogram(x=uplift_dist, nbins=100, 
                       title="<b>Bayesian Decision:</b> Posterior Distribution of Uplift",
                       color_discrete_sequence=["#00CC96"])
    
    # Add vertical line for Mean
    fig.add_vline(x=mean_val, line_dash="dash", line_color="white", annotation_text=f"Mean: {mean_val:.2%}")
    # Add vertical line for 0 (Null Hypothesis)
    fig.add_vline(x=0, line_color="red", annotation_text="Zero Uplift")
    
    # Shading Confidence Interval
    fig.add_vrect(x0=ci_lower, x1=ci_upper, fillcolor="green", opacity=0.1, 
                  annotation_text="95% CI", annotation_position="top left")
    
    fig.update_layout(template="plotly_dark", showlegend=False, 
                      xaxis_title="Estimated Retention Uplift", yaxis_title="Probability Density")
    return fig

def plot_retention_curve(df, x_curve, y_curve):
    """
    Overlays a Logistic Regression curve on top of the raw data.
    """
    fig = go.Figure()
    
    # 1. The Logistic Curve
    fig.add_trace(go.Scatter(x=x_curve, y=y_curve, mode='lines', name='Retention Probability',
                             line=dict(color='#AB63FA', width=4)))
    
    # 2. Rug plot (Raw Data) at bottom (0) and top (1)
    # Downsample for performance if needed
    sample = df.sample(min(1000, len(df)))
    
    fig.add_trace(go.Scatter(x=sample[sample['retained_d30']==0]['net_wealth'], 
                             y=[0]*len(sample[sample['retained_d30']==0]),
                             mode='markers', name='Churned Users',
                             marker=dict(color='#EF553B', symbol='line-ns-open', opacity=0.5)))
                             
    fig.add_trace(go.Scatter(x=sample[sample['retained_d30']==1]['net_wealth'], 
                             y=[1]*len(sample[sample['retained_d30']==1]),
                             mode='markers', name='Retained Users',
                             marker=dict(color='#00CC96', symbol='line-ns-open', opacity=0.5)))

    fig.update_layout(template="plotly_dark", 
                      title="<b>Behavioral Threshold:</b> Wealth vs. Retention Probability",
                      xaxis_title="Net Wealth", yaxis_title="Probability of Retention")
    return fig