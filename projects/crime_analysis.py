from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("Crime Data Analysis") \
    .getOrCreate()

# Load CSV File from HDFS
df = spark.read.csv(
    "hdfs:///crime-data/Crimes.csv",
    header=True,
    inferSchema=True
)

# Show Data
print("FIRST 5 RECORDS")
df.show(5)

# Print Schema
print("SCHEMA")
df.printSchema()

# Count Total Rows
print("TOTAL RECORDS:", df.count())

# Most Common Crimes
print("MOST COMMON CRIMES")
df.groupBy("Primary Type") \
  .count() \
  .orderBy("count", ascending=False) \
  .show()

# Arrest Analysis
print("ARREST ANALYSIS")
df.groupBy("Arrest") \
  .count() \
  .show()

# Crime By Year
print("CRIME BY YEAR")
df.groupBy("Year") \
  .count() \
  .show()

import time

print("Waiting for 60 seconds...")
time.sleep(60)
spark.stop()
