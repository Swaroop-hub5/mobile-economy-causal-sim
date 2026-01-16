# Mobile Economy & Causal Inference Simulator 📱🎰

### Portfolio Project: Causal Impact of Resource Abundance on Retention

**Tech Stack:** Python, Streamlit, Scikit-Learn, Plotly, SciPy (Bayesian Stats)


## 🎯 Mission Statement
In mobile gaming, a critical economic question often arises: **"Does being generous with in-game resources improve player retention, or does it simply devalue the currency (inflation)?"**

Correlational data is often misleading because "Hardcore" players naturally accrue more wealth *and* have higher retention rates, creating a confounding bias.

This project is a **production-grade simulation engine** designed to:
1.  **Simulate** a complex game economy with distinct Sources (faucets) and Sinks (drains).
2.  **Generate** synthetic player behavior data with hidden confounders (Player Skill/Hardcore status).
3.  **Apply Causal Inference** (Inverse Propensity Weighting & Bayesian Modeling) to isolate the *true* effect of resource abundance on retention.
4.  **Operationalize** insights via an interactive UI for stakeholders.


## 📊 Visual Analysis & Insights

### 1. Economy Health & Simulation Validation
This module validates that our "Treatment" (High Resource Abundance) successfully shifted the economic reality of the player base without breaking the game mechanics.

![Economy Overview](SS1.png)

* **The Data Story:** The histogram shows the distribution of **Net Wealth** (Sources - Sinks).
* **The Shift:** The **Red distribution (Control)** is right-skewed, indicating a "resource-starved" economy where most players are poor. The **Blue distribution (Treatment)** successfully shifts the median wealth rightward.
* **The Insight:** We have successfully created two distinct economic cohorts. The overlap represents the "equilibrium" zone where player behavior (skill) outweighs economic settings.

### 2. Causal Deep Dive & Bayesian Decision Engine
This is the core of the analysis, moving beyond simple averages to probabilistic risk assessment and behavioral thresholds.

![Causal Deep Dive](SS2.png)

#### **A. Bayesian Posterior Distribution (Left Chart)**
Instead of a simple "14% lift" point estimate, we use **Beta-Bernoulli Conjugate Priors** to model the uncertainty of the uplift.
* **Why this matters:** In small cohorts or early-stage A/B tests, point estimates can be noisy.
* **Interpretation:** The entire green distribution is to the right of the "Zero Uplift" line.
* **Business Verdict:** We have **100% probability** that the treatment is superior, with a 95% Confidence Interval between **10.9% and 16.0%**. This validates the rollout decision with statistical rigor.

#### **B. Behavioral Threshold S-Curve (Right Chart)**
We fit a **Logistic Regression** model to map Net Wealth directly to the Probability of Retention.
* **The "Safety Threshold":** The S-curve reveals an inflection point at approximately **3,000 Coins**.
* **Strategic Action:** Players below this wealth level are at high risk of churn. The product team should design "Starter Packs" or "Early Achievement Rewards" to boost new users over the 3,000-coin threshold within their first session to maximize LTV.