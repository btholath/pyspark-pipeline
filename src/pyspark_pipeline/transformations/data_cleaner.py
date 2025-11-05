from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col, when, trim, lower, regexp_replace,
    coalesce, lit, isnan, isnull
)
import logging

logger = logging.getLogger(__name__)


class DataCleaner:
    """Data cleaning transformations"""
    
    @staticmethod
    def remove_duplicates(df: DataFrame, subset: list = None) -> DataFrame:
        """
        Remove duplicate rows from DataFrame.
        
        Args:
            df: Input DataFrame
            subset: Columns to consider for duplicates
            
        Returns:
            DataFrame without duplicates
        """
        initial_count = df.count()
        df_clean = df.dropDuplicates(subset=subset)
        final_count = df_clean.count()
        
        removed = initial_count - final_count
        logger.info(f"Removed {removed} duplicate rows")
        
        return df_clean
    
    @staticmethod
    def handle_null_values(
        df: DataFrame,
        strategy: str = "drop",
        fill_values: dict = None
    ) -> DataFrame:
        """
        Handle null values in DataFrame.
        
        Args:
            df: Input DataFrame
            strategy: 'drop', 'fill', or 'flag'
            fill_values: Dict of column: fill_value for fill strategy
            
        Returns:
            DataFrame with handled nulls
        """
        if strategy == "drop":
            return df.dropna()
        elif strategy == "fill":
            return df.fillna(fill_values or {})
        elif strategy == "flag":
            # Add flag columns for null values
            for column in df.columns:
                df = df.withColumn(
                    f"{column}_is_null",
                    when(col(column).isNull(), True).otherwise(False)
                )
            return df
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
    
    @staticmethod
    def clean_string_columns(
        df: DataFrame,
        columns: list = None
    ) -> DataFrame:
        """
        Clean string columns (trim, lowercase, remove special chars).
        
        Args:
            df: Input DataFrame
            columns: List of columns to clean (None = all string columns)
            
        Returns:
            DataFrame with cleaned strings
        """
        if columns is None:
            columns = [
                field.name for field in df.schema.fields
                if str(field.dataType) == "StringType()"
            ]
        
        for column in columns:
            df = df.withColumn(
                column,
                trim(lower(regexp_replace(col(column), r"[^\w\s]", "")))
            )
        
        logger.info(f"Cleaned {len(columns)} string columns")
        return df
    
    @staticmethod
    def remove_outliers(
        df: DataFrame,
        column: str,
        method: str = "iqr",
        threshold: float = 1.5
    ) -> DataFrame:
        """
        Remove outliers from numerical column.
        
        Args:
            df: Input DataFrame
            column: Column name
            method: 'iqr' or 'zscore'
            threshold: IQR multiplier or z-score threshold
            
        Returns:
            DataFrame without outliers
        """
        if method == "iqr":
            quantiles = df.approxQuantile(column, [0.25, 0.75], 0.05)
            q1, q3 = quantiles[0], quantiles[1]
            iqr = q3 - q1
            lower_bound = q1 - (threshold * iqr)
            upper_bound = q3 + (threshold * iqr)
            
            df_clean = df.filter(
                (col(column) >= lower_bound) & (col(column) <= upper_bound)
            )
            
            removed = df.count() - df_clean.count()
            logger.info(f"Removed {removed} outliers from {column}")
            
            return df_clean
        else:
            raise NotImplementedError(f"Method {method} not implemented")