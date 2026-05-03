# Use Python 3.11 slim image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Set InfluxDB environment variables (these will be overridden by docker-compose if needed)
ENV INFLUX_URL=http://influxdb3-core:8181
ENV INFLUX_TOKEN=apiv3_NWgZ5TesBO0veHEuGeqX2Cd1B4jiRg0uBKmAFFAGVVg1C86gMR8sCOQY1ky_Jm-3f2pxzfHVaYlc3Q67ujXhpA
ENV INFLUX_DATABASE=Unity

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose port 8000
EXPOSE 8000

# Run the FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
