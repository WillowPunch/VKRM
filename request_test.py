import requests

data = {
    "deterministic": True,
    "gameAgentID": "agent123",
    "testScenarioID": "scenario456",
    "userID": "user789", 
    "totalReward": 100.5,
    "averageReward": 10.2,
    "expExp": 0.8,
    "regret": 5.1,
    "successRate": 0.75,
    "gameScene": 1
}

response = requests.post("http://localhost:8000/test-log", json=data)
