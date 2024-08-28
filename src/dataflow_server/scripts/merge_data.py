import os


def merge_data():
    tables = ['tip', 'user', 'business', 'review']
    for table in tables:
        os.system(f"rm -rf /home/priyanshu/merge_{table}.txt")
        os.system(f"hadoop fs -getmerge /user/raw_data/{table}/part-* /home/priyanshu/merge_{table}.txt")
        os.system(f"hdfs dfs -mkdir /user/merged_data/{table}/")
        os.system(f"hdfs dfs -chmod 777 /user/merged_data/{table}/")
        os.system(f"hdfs dfs -put /home/priyanshu/merge_{table}.txt /user/merged_data/{table}/")
        os.system(f"hdfs dfs -cat /user/merged_data/{table}/* | head -n 10")
        os.system(f"hdfs dfs -cat /user/merged_data/{table}/* | tail -n 10")
