# ============================================================================
# FILE: docker/Dockerfile
# ============================================================================
---
FROM apache/spark:4.0.0-python3

USER root

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt requirements-dev.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Install the package
RUN pip install -e .

# Create necessary directories
RUN mkdir -p /app/data/raw /app/data/processed /app/data/output /app/logs

# Set environment variables
ENV PYTHONPATH=/app/src:$PYTHONPATH
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

# Expose Spark UI port
EXPOSE 4040

# Default command
CMD ["python", "-m", "pyspark_pipeline.jobs.etl_job", "--config", "config/dev.yaml"]