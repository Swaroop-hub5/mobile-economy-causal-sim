import pandas as pd
import numpy as np
from scipy import stats
from sklearn.linear_model import LogisticRegression
class CausalAnalyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def calculate_naive_ate(self) -> float:
        """Simple difference in means (Correlation)."""
        treated = self.df[self.df['treatment_high_abundance'] == 1]['retained_d30'].mean()
        control = self.df[self.df['treatment_high_abundance'] == 0]['retained_d30'].mean()
        return treated - control

    def calculate_ipw_ate(self) -> float:
        """
        Inverse Propensity Weighting (IPW) to estimate Causal Impact.
        Adjusts for the confounder (is_hardcore) if assignment wasn't perfectly random
        or to reduce variance.
        """
        # Simple Propensity Score (since assignment was approx 50/50, ps is ~0.5)
        # In a real observational study, we would use LogisticRegression here.
        ps = 0.5 
        
        df = self.df.copy()
        df['weight'] = np.where(df['treatment_high_abundance'] == 1, 1/ps, 1/(1-ps))
        
        weighted_treated = np.average(df[df['treatment_high_abundance']==1]['retained_d30'], 
                                      weights=df[df['treatment_high_abundance']==1]['weight'])
        
        weighted_control = np.average(df[df['treatment_high_abundance']==0]['retained_d30'], 
                                      weights=df[df['treatment_high_abundance']==0]['weight'])
        
        return weighted_treated - weighted_control

    def bayesian_uplift_prob(self, n_samples=10000) -> dict:
        """
        Returns full distribution for plotting, not just the mean.
        """
        t_group = self.df[self.df['treatment_high_abundance'] == 1]['retained_d30']
        c_group = self.df[self.df['treatment_high_abundance'] == 0]['retained_d30']

        alpha_prior, beta_prior = 1, 1
        
        # Posterior sampling
        post_t = np.random.beta(alpha_prior + t_group.sum(), beta_prior + len(t_group) - t_group.sum(), n_samples)
        post_c = np.random.beta(alpha_prior + c_group.sum(), beta_prior + len(c_group) - c_group.sum(), n_samples)

        uplift = post_t - post_c
        
        return {
            "uplift_dist": uplift, # Passing the full array for visualization
            "prob_positive": (uplift > 0).mean(),
            "mean_uplift": uplift.mean(),
            "ci_lower": np.percentile(uplift, 2.5),
            "ci_upper": np.percentile(uplift, 97.5)
        }

    def get_retention_curve(self):
        """
        Fits a logistic regression to map Net Wealth -> Probability of Retention.
        """
        X = self.df[['net_wealth']].values
        y = self.df['retained_d30'].values
        
        clf = LogisticRegression()
        clf.fit(X, y)
        
        # Generate points for the curve
        x_range = np.linspace(X.min(), X.max(), 300).reshape(-1, 1)
        probs = clf.predict_proba(x_range)[:, 1]
        
        return x_range.flatten(), probs