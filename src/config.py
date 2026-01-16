from dataclasses import dataclass

@dataclass
class SimConfig:
    N_USERS: int = 5000
    DAYS: int = 30
    
    # Economy Parameters
    BASE_DAILY_REWARD: int = 100
    GAMEPLAY_REWARD_MEAN: int = 50
    ITEM_COST: int = 300
    
    # Confounder: "Hardcore Status"
    # Hardcore players play more (earn more) and naturally stay longer.
    HARDCORE_RATIO: float = 0.2
    
    # Treatment: High Resource Abundance (e.g., A/B Test Group B gets 2x rewards)
    TREATMENT_ALLOCATION: float = 0.5