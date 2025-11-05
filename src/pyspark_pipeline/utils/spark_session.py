from pyspark.sql import SparkSession
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)


class SparkSessionManager:
    """Factory class for creating and managing SparkSession"""
    
    _instance: Optional[SparkSession] = None
    
    @classmethod
    def get_spark_session(
        cls,
        app_name: str = "PySpark Pipeline",
        master: str = "local[*]",
        configs: Optional[Dict[str, str]] = None
    ) -> SparkSession:
        """
        Get or create a SparkSession with specified configurations.
        
        Args:
            app_name: Name of the Spark application
            master: Spark master URL
            configs: Additional Spark configurations
            
        Returns:
            SparkSession instance
        """
        if cls._instance is None:
            logger.info(f"Creating new SparkSession: {app_name}")
            
            builder = SparkSession.builder \
                .appName(app_name) \
                .master(master)
            
            # Default configurations
            default_configs = {
                "spark.sql.adaptive.enabled": "true",
                "spark.sql.adaptive.coalescePartitions.enabled": "true",
                "spark.sql.shuffle.partitions": "200",
                "spark.sql.legacy.timeParserPolicy": "CORRECTED",
            }
            
            # Merge with user configs
            if configs:
                default_configs.update(configs)
            
            # Apply configurations
            for key, value in default_configs.items():
                builder = builder.config(key, value)
            
            cls._instance = builder.getOrCreate()
            
            # Set log level
            cls._instance.sparkContext.setLogLevel("WARN")
            
            logger.info(f"SparkSession created successfully. Version: {cls._instance.version}")
        
        return cls._instance
    
    @classmethod
    def stop_spark_session(cls):
        """Stop the SparkSession if it exists"""
        if cls._instance is not None:
            logger.info("Stopping SparkSession")
            cls._instance.stop()
            cls._instance = None