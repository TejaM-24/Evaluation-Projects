from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, sum
Spark = SparkSession.builder.appName("ETL").getOrCreate()

df = Spark.read.csv(r"C:\Users\tejar\Downloads\student_dataset.csv", header=True, inferSchema=True)
df.show()

df_select = df("column id", "column name")

df_filter = df_select.filter(col("column id") > 100)

df_filter.show()

Spark.stop()