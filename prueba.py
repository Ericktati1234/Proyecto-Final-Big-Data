from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Test") \
    .getOrCreate()

print("SparkSession creado correctamente")

data = [("Erick", 25), ("Ana", 30)]
columns = ["Nombre", "Edad"]

df = spark.createDataFrame(data, columns)
df.show()