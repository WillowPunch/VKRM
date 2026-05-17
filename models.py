from pydantic import BaseModel
from typing import Dict, List, Optional, Union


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


class MetricPoint(BaseModel):
    measurement: str
    tags: Dict[str, str]
    fields: Dict[str, Union[int, float, str]]
    step: int
    timestamp_ns: Optional[int] = None


class MetricsBatch(BaseModel):
    metrics: List[MetricPoint]
