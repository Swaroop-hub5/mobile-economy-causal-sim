import streamlit as st
from src.config import SimConfig
from src.simulator import GameEconomySimulator
from src.causal_engine import CausalAnalyzer
import src.visualization as viz

st.set_page_config(page_title="Mobile Games: Economy Sim", layout="wide")

st.title("🎰 Mobile Economy & Causal Inference Simulator")
st.markdown("### Portfolio Project: Analyzing Resource Abundance on Retention")

# --- Sidebar ---
st.sidebar.header("🕹️ Simulation Controls")
n_users = st.sidebar.slider("DAU (Daily Active Users)", 1000, 20000, 5000)
hardcore_skew = st.sidebar.slider("Hardcore Player % (Confounder)", 0.05, 0.5, 0.2)
st.sidebar.info("Adjusting the 'Hardcore' ratio introduces confounding bias, requiring Causal Inference to solve.")

# --- Run Sim ---
config = SimConfig(N_USERS=n_users, HARDCORE_RATIO=hardcore_skew)
sim = GameEconomySimulator(config)
df = sim.generate_data()
analyzer = CausalAnalyzer(df)

# --- Tab Layout ---
tab1, tab2, tab3 = st.tabs(["📊 Economy Overview", "🧠 Causal Deep Dive", "💡 Strategic Recommendations"])

# --- TAB 1: Overview ---
with tab1:
    col1, col2 = st.columns([2, 1])
    with col1:
        st.plotly_chart(viz.plot_wealth_distribution(df), use_container_width=True)
    with col2:
        st.subheader("Quick Stats")
        avg_wealth = df['net_wealth'].mean()
        churn_rate = 1 - df['retained_d30'].mean()
        st.metric("Avg Net Wealth", f"{avg_wealth:,.0f} Coins")
        st.metric("Global Churn Rate", f"{churn_rate:.1%}")
        st.metric("Hardcore/Casual Gap", f"{df.groupby('is_hardcore')['net_wealth'].mean().diff().iloc[-1]:,.0f} Coins")

# --- TAB 2: Causal Analysis ---
with tab2:
    bayes_stats = analyzer.bayesian_uplift_prob()
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        # Plot 1: The Bayesian Posterior
        st.plotly_chart(viz.plot_bayesian_posterior(
            bayes_stats['uplift_dist'], 
            bayes_stats['mean_uplift'],
            bayes_stats['ci_lower'],
            bayes_stats['ci_upper']
        ), use_container_width=True)
        
        st.info(f"""
        **Bayesian Interpretation:** There is a **{bayes_stats['prob_positive']:.1%}** probability that the treatment improves retention.
        We are 95% confident the true uplift is between **{bayes_stats['ci_lower']:.2%}** and **{bayes_stats['ci_upper']:.2%}**.
        """)

    with col_b:
        # Plot 2: The Logistic Curve
        x_curve, y_curve = analyzer.get_retention_curve()
        st.plotly_chart(viz.plot_retention_curve(df, x_curve, y_curve), use_container_width=True)
        st.markdown("""
        **Product Insight:**
        This Logistic Regression curve reveals the "Safety Threshold." 
        Players crossing **3,000 Coins** in wealth see a sharp 
        increase in retention probability (S-Curve inflection).
        """)

# --- TAB 3: Recommendations ---
with tab3:
    st.subheader("🚀 Automated Strategic Recommendations")
    
    # Dynamic Logic for Recommendations
    uplift = bayes_stats['mean_uplift']
    hardcore_wealth = df[df['is_hardcore']==1]['net_wealth'].median()
    
    # Rec 1: Rollout Decision
    if uplift > 0.05 and bayes_stats['prob_positive'] > 0.95:
        st.success(f"✅ **Rollout Recommended:** The High Abundance economy delivers a +{uplift:.1%} lift in retention with high confidence.")
    else:
        st.warning("⚠️ **Hold Rollout:** The retention lift is statistically insignificant or too small to justify economy inflation.")
        
    # Rec 2: Inflation Warning
    if hardcore_wealth > 6000:
        st.error(f"🛑 **Inflation Alert:** Hardcore players have Median Wealth of {hardcore_wealth:,.0f}. Introducing new Sinks (e.g., Cosmetic Guild Items) is critical before rollout to prevent Mudflation.")
    else:
        st.info("Economy Balance looks healthy. No immediate inflation risk.")