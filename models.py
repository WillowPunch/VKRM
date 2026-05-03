from pydantic import BaseModel


class TestLog(BaseModel):
    deterministic: bool
    gameAgentID: str
    testScenarioID: str
    userID: str

    totalReward: float
    averageReward: float
    expExp: float
    regret: float
    successRate: float
    gameScene: float