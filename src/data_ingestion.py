# sqoop import --connect jdbc:postgresql://localhost/challenge1 --username postgres --password Password --table menu --target-dir /user/hive/warehouse/menu --check-column product_id --incremental append --last-value 3 -m 1
# sqoop import --connect jdbc:postgresql://localhost/challenge1 --username postgres --password Password --table menu --target-dir /user/hive/warehouse/menu -m 1

"""
SELECT id, COUNT(*) FROM tip GROUP BY id HAVING COUNT(*) > 1;
"""
"""
CREATE EXTERNAL TABLE tip (
    id string,
    install_ts string,
    user_id string,
    business_id string,
    text string,
    `date` string,
    compliment_count string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/hive/warehouse/tip'
tblproperties ('serialization.last.column.takes.rest'='true');
"""

"""
SELECT id, COUNT(*) FROM users GROUP BY id HAVING COUNT(*) > 1;

CREATE EXTERNAL TABLE users (
    id int,
    install_ts string,
    user_id string,
    name string,
    review_count int,
    yelping_since string,
    useful int,
    funny int,
    cool int,
    fans int,
    average_stars float,
    compliment_hot int,
    compliment_more int,
    compliment_profile int,
    compliment_cute int,
    compliment_list int,
    compliment_note int,
    compliment_plain int,
    compliment_cool int,
    compliment_funny int,
    compliment_writer int,
    compliment_photos int
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/hive/warehouse/user'
tblproperties ('serialization.last.column.takes.rest'='true');
"""

"""
SELECT id, COUNT(*) FROM business GROUP BY id HAVING COUNT(*) > 1;

CREATE EXTERNAL TABLE business (
    id int,
    install_ts string,
    business_id string,
    name string,
    address string,
    city string,
    state string,
    postal_code string,
    latitude double,
    longitude double,
    stars float,
    review_count int,
    is_open int,
    categories string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/hive/warehouse/business'
tblproperties ('serialization.last.column.takes.rest'='true');
"""

"""
SELECT id, COUNT(*) FROM review GROUP BY id HAVING COUNT(*) > 1;

CREATE EXTERNAL TABLE review (
    id int,
    install_ts string,
    review_id string,
    user_id string,
    business_id string,
    stars float,
    useful int,
    funny int,
    cool int,
    text string,
    `date` string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/hive/warehouse/review'
tblproperties ('serialization.last.column.takes.rest'='true');
"""

import os
from time import time


def data_ingestion():
    tables = ['tip', 'user', 'business', 'review']
    for table in tables:
        st = time()
        os.system(
            f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_{table} --target-dir /user/raw_data/{table} --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
        )
        os.system(f"hdfs dfs -cat /user/raw_data/{table}/part-m-00000 | head -n 10")
        et = time()
        print("Total time - {}".format(et - st))


data_ingestion()
