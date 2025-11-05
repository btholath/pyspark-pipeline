# ============================================================================
# FILE: scripts/submit_job.sh
# ============================================================================
---
#!/bin/bash
# Spark job submission script

set -e

# Configuration
ENV=${1:-dev}
JOB_NAME=${2:-etl_job}
CONFIG_FILE="config/${ENV}.yaml"

echo "========================================="
echo "Submitting PySpark Job"
echo "Environment: ${ENV}"
echo "Job: ${JOB_NAME}"
echo "Config: ${CONFIG_FILE}"
echo "========================================="

# Spark configuration
SPARK_MASTER=${SPARK_MASTER:-"local[*]"}
EXECUTOR_MEMORY=${EXECUTOR_MEMORY:-"4g"}
DRIVER_MEMORY=${DRIVER_MEMORY:-"2g"}
EXECUTOR_CORES=${EXECUTOR_CORES:-"2"}
NUM_EXECUTORS=${NUM_EXECUTORS:-"2"}

# Submit the job
spark-submit \
    --master ${SPARK_MASTER} \
    --deploy-mode client \
    --driver-memory ${DRIVER_MEMORY} \
    --executor-memory ${EXECUTOR_MEMORY} \
    --executor-cores ${EXECUTOR_CORES} \
    --num-executors ${NUM_EXECUTORS} \
    --conf spark.sql.adaptive.enabled=true \
    --conf spark.sql.adaptive.coalescePartitions.enabled=true \
    --conf spark.sql.shuffle.partitions=200 \
    --conf spark.serializer=org.apache.spark.serializer.KryoSerializer \
    --conf spark.kryoserializer.buffer.max=512m \
    --conf spark.sql.files.maxPartitionBytes=128MB \
    --py-files src/pyspark_pipeline.zip \
    src/pyspark_pipeline/jobs/${JOB_NAME}.py \
    --config ${CONFIG_FILE}

echo "========================================="
echo "Job submission completed"
echo "========================================="