from pyspark.sql.types import (
    StructType, StructField, StringType, IntegerType,
    DoubleType, TimestampType, BooleanType, DateType
)


class DataSchemas:
    """Centralized schema definitions for data sources"""
    
    @staticmethod
    def customer_schema() -> StructType:
        """Customer data schema"""
        return StructType([
            StructField("customer_id", IntegerType(), False),
            StructField("first_name", StringType(), True),
            StructField("last_name", StringType(), True),
            StructField("email", StringType(), True),
            StructField("phone", StringType(), True),
            StructField("registration_date", DateType(), True),
            StructField("is_active", BooleanType(), True),
        ])
    
    @staticmethod
    def transaction_schema() -> StructType:
        """Transaction data schema"""
        return StructType([
            StructField("transaction_id", StringType(), False),
            StructField("customer_id", IntegerType(), False),
            StructField("product_id", StringType(), True),
            StructField("amount", DoubleType(), True),
            StructField("quantity", IntegerType(), True),
            StructField("timestamp", TimestampType(), True),
            StructField("payment_method", StringType(), True),
        ])
    
    @staticmethod
    def product_schema() -> StructType:
        """Product data schema"""
        return StructType([
            StructField("product_id", StringType(), False),
            StructField("product_name", StringType(), True),
            StructField("category", StringType(), True),
            StructField("price", DoubleType(), True),
            StructField("stock_quantity", IntegerType(), True),
        ])
