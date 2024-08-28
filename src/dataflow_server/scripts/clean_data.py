from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, TimestampType, StringType, FloatType, DoubleType
from pyspark.sql import functions as F

table_schema_map = {
    'tip': StructType(
        [
            StructField("id", IntegerType(), nullable=True),
            StructField("install_ts", TimestampType(), nullable=True),
            StructField("user_id", StringType(), nullable=True),
            StructField("business_id", StringType(), nullable=True),
            StructField("text", StringType(), nullable=True),
            StructField("date", TimestampType(), nullable=True),
            StructField("compliment_count", IntegerType(), nullable=True),
        ]
    ),
    'user': StructType(
        [
            StructField("id", IntegerType(), True),
            StructField("install_ts", TimestampType(), True),
            StructField("user_id", StringType(), True),
            StructField("name", StringType(), True),
            StructField("review_count", IntegerType(), True),
            StructField("yelping_since", TimestampType(), True),
            StructField("useful", IntegerType(), True),
            StructField("funny", IntegerType(), True),
            StructField("cool", IntegerType(), True),
            StructField("fans", IntegerType(), True),
            StructField("average_stars", FloatType(), True),
            StructField("compliment_hot", IntegerType(), True),
            StructField("compliment_more", IntegerType(), True),
            StructField("compliment_profile", IntegerType(), True),
            StructField("compliment_cute", IntegerType(), True),
            StructField("compliment_list", IntegerType(), True),
            StructField("compliment_note", IntegerType(), True),
            StructField("compliment_plain", IntegerType(), True),
            StructField("compliment_cool", IntegerType(), True),
            StructField("compliment_funny", IntegerType(), True),
            StructField("compliment_writer", IntegerType(), True),
            StructField("compliment_photos", IntegerType(), True),
        ]
    ),
    'business': StructType(
        [
            StructField("id", IntegerType(), True),
            StructField("install_ts", TimestampType(), True),
            StructField("business_id", StringType(), True),
            StructField("name", StringType(), True),
            StructField("address", StringType(), True),
            StructField("city", StringType(), True),
            StructField("state", StringType(), True),
            StructField("postal_code", StringType(), True),
            StructField("latitude", DoubleType(), True),
            StructField("longitude", DoubleType(), True),
            StructField("stars", FloatType(), True),
            StructField("review_count", IntegerType(), True),
            StructField("is_open", IntegerType(), True),
            StructField("categories", StringType(), True),
        ]
    ),
    'review': StructType(
        [
            StructField("id", IntegerType(), True),
            StructField("install_ts", TimestampType(), True),
            StructField("review_id", StringType(), True),
            StructField("user_id", StringType(), True),
            StructField("business_id", StringType(), True),
            StructField("stars", FloatType(), True),
            StructField("useful", IntegerType(), True),
            StructField("funny", IntegerType(), True),
            StructField("cool", IntegerType(), True),
            StructField("text", StringType(), True),
            StructField("date", TimestampType(), True),
        ]
    ),
}


def show_entire_null_row(df):
    grouped_df = df.groupBy("id").count()
    filtered_df = grouped_df.filter(F.col("count") > 1)
    print(filtered_df.show())


def read_raw_data(schema, spark, hdfs_path):
    df = spark.read.option("delimiter", "|").schema(schema).csv(hdfs_path, header=True, inferSchema=True)
    show_entire_null_row(df)


def read_and_validate_data(schema, spark, hdfs_path):
    df = (
        spark.read.option("delimiter", "|")
        .option("mode", "DROPMALFORMED")
        .schema(schema)
        .csv(hdfs_path, header=True, inferSchema=True)
    )
    print(df.head(5), df.printSchema, df.dtypes, df.count())
    return df


def drop_null_values(df):
    df_clean = df.dropna()
    print(df_clean.count())
    return df_clean


def clean_data():
    spark = SparkSession.builder.appName("Read HDFS Data").getOrCreate()
    tables = ['tip', 'user', 'business', 'review']
    for table in tables:
        print("\n---------------------------------\n")
        schema = table_schema_map[table]
        hdfs_path = "/user/merged_data/{}/".format(table)
        read_raw_data(schema, spark, hdfs_path)
        df = read_and_validate_data(schema, spark, hdfs_path)
        max_id = df.agg(F.max("id").alias("max_id")).collect()[0]["max_id"]
        print("Max id of table - {} - {}".format(table, max_id))
        show_entire_null_row(df)
        df_clean = drop_null_values(df)
        show_entire_null_row(df_clean)
        df_clean.write.option("delimiter", "|").csv("/user/clean_data/{}/".format(table), header=True)
        print("\n---------------------------------\n")
