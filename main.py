from fastapi import FastAPI, HTTPException
from models import MetricsBatch, TestLog
from influx import write_metrics, write_test_log, query_test_logs

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Backend is running"}


@app.post("/test-log")
def create_test_log(log: TestLog):
    
    try:
        write_test_log(log)
        return {"status": "ok", "message": "Test log created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error writing to InfluxDB: {str(e)}")


@app.post("/metrics")
def create_metrics(batch: MetricsBatch):
    try:
        write_metrics(batch)
        return {"status": "ok", "message": "Metrics written successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error writing metrics to InfluxDB: {str(e)}")


@app.get("/test-log")
def get_test_logs(limit: int = 10):
    try:
        logs = query_test_logs(limit)
        return {"status": "ok", "data": logs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error querying InfluxDB: {str(e)}")