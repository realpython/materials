from pyspark.sql import SparkSession
from pyspark.sql.functions import lower

spark = SparkSession.builder.getOrCreate()

df = spark.read.text("file:////usr/share/doc/python3/copyright")
print(df.count())

python_lines = df.filter(lower(df.value).contains("python"))
print(python_lines.count())
