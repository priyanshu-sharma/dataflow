#!/bin/bash
cd
jps
start-all.sh
jps
/home/priyanshu/spark-3.5.2-bin-hadoop3/sbin/start-all.sh
jps
hdfs dfs -mkdir /tmp
hdfs dfs -mkdir -p /user/raw_data
hdfs dfs -mkdir -p /user/merged_data
hdfs dfs -mkdir -p /user/clean_data
hdfs dfs -mkdir -p /user/curated_data
hdfs dfs -mkdir -p /user/hive/warehouse
hdfs dfs -chmod 777 /tmp
hdfs dfs -chmod 777 /user/raw_data
hdfs dfs -chmod 777 /user/merged_data
hdfs dfs -chmod 777 /user/clean_data
hdfs dfs -chmod 777 /user/curated_data
hdfs dfs -chmod 777 /user/hive/warehouse
mv metastore_db metastore_db.tmp/
schematool -initSchema -dbType derby