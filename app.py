from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, min, max, count
from pyspark.sql.types import *
spark = SparkSession.builder.appName("TP Streaming").getOrCreate()
schema_capteurs = StructType([
StructField("id", IntegerType(), True),
StructField("timestamp", TimestampType(), True),
StructField("capteur", StringType(), True),
StructField("valeur", DoubleType(), True),
StructField("unite", StringType(), True)
])
source_path="hdfs://namenode:8020/streaming/capteurs"
checkpoint_stats="hdfs://namenode:8020/streaming/checkpoints/capteurs_stats"
checkpoint_alertes="hdfs://namenode:8020/streaming/checkpoints/capteurs_alertes"
