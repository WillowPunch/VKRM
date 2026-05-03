from influxdb_client_3 import InfluxDBClient3, Point, WritePrecision
from datetime import datetime
import os

INFLUX_URL = os.getenv("INFLUX_URL")
INFLUX_TOKEN = os.getenv("INFLUX_TOKEN")
INFLUX_DATABASE = os.getenv("INFLUX_DATABASE")

# Initialize as None, connect on first use
client = None


def get_client():
    global client
    if client is None:
        client = InfluxDBClient3(
            host=INFLUX_URL,
            token=INFLUX_TOKEN,
            database=INFLUX_DATABASE
        )
        print("Connected to InfluxDB3")
    return client


def write_test_log(data):
    write_api = get_client()
    point = (
        Point("testlog1")
        .tag("deterministic", str(data.deterministic))
        .tag("gameagentid", data.gameAgentID)
        .tag("testscenarioid", data.testScenarioID)
        .tag("userid", data.userID)
        .field("totalreward", data.totalReward)
        .field("averagereward", data.averageReward)
        .field("expexp", data.expExp)
        .field("regret", data.regret)
        .field("successrate", data.successRate)
        .field("gamescene", data.gameScene)
        .time(datetime.utcnow(), WritePrecision.NS)
    )

    write_api.write(database=INFLUX_DATABASE, record=point)


def query_test_logs(limit: int = 10):
    """
    Query test logs from InfluxDB3
    """
    client = get_client()

    # InfluxDB3 query - adjust based on your exact schema
    try:
        query = "select * from testlog1"
        table = client.query(query=query, language="sql")
        return table.to_pandas().to_markdown()
    except Exception as e:
        print(f"Query error: {e}")
        # Return mock data as fallback
