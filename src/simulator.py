import pandas as pd
import numpy as np
from src.config import SimConfig

class GameEconomySimulator:
    def __init__(self, config: SimConfig):
        self.cfg = config

    def generate_data(self) -> pd.DataFrame:
        """
        Simulates player behavior.
        Confounder: 'is_hardcore' (affects both Wealth and Retention).
        Treatment: 'high_resource_economy' (Multiplier on Sources).
        Outcome: 'retention_day_30'.
        """
        np.random.seed(42)
        n = self.cfg.N_USERS

        # 1. User Attributes (Confounders)
        is_hardcore = np.random.binomial(1, self.cfg.HARDCORE_RATIO, n)
        
        # 2. Assignment (Randomized or biased observational data)
        # In a perfect A/B test, this is random. In observational data, 
        # hardcore players might seek out 'high resource' farming spots.
        # Let's simulate a randomized A/B test for 'Economy Balancing'
        treatment = np.random.binomial(1, self.cfg.TREATMENT_ALLOCATION, n)

        # 3. Economy Simulation (Sources & Sinks)
        # Sources: Earnings
        skill_multiplier = 1.5 * is_hardcore + 1.0  # Hardcore earn more
        economy_multiplier = 1.5 * treatment + 1.0  # Treatment gives more resources
        
        sources = np.random.normal(self.cfg.GAMEPLAY_REWARD_MEAN, 10, n) * skill_multiplier * economy_multiplier * self.cfg.DAYS
        
        # Sinks: Spending
        # Hardcore players spend more efficiently/frequently
        spend_prob = 0.4 + (0.3 * is_hardcore)
        sinks = sources * np.random.beta(5, 2, n) * spend_prob
        
        net_wealth = sources - sinks

        # 4. Outcome Generation (Retention)
        # Retention is driven by:
        # a) Being hardcore (baseline high retention)
        # b) Having 'enough' resources (Treatment effect)
        # c) Noise
        base_logit = -1.5 + (2.0 * is_hardcore) + (0.8 * treatment) 
        prob_retention = 1 / (1 + np.exp(-base_logit))
        retention = np.random.binomial(1, prob_retention)

        return pd.DataFrame({
            "user_id": range(n),
            "is_hardcore": is_hardcore,
            "treatment_high_abundance": treatment,
            "total_sources_coins": sources,
            "total_sinks_coins": sinks,
            "net_wealth": net_wealth,
            "retained_d30": retention
        })