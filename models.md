"""
SELECT id, COUNT(*) FROM tip GROUP BY id HAVING COUNT(*) > 1;
"""
"""
CREATE EXTERNAL TABLE tip (
    id string,
    install_ts timestamp,
    user_id string,
    business_id string,
    text string,
    tip_date timestamp,
    compliment_count int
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
    install_ts timestamp,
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
    install_ts timestamp,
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

CREATE TABLE review (
    id int,
    install_ts timestamp,
    review_id string,
    user_id string,
    business_id string,
    stars float,
    useful int,
    funny int,
    cool int,
    text string,
    review_date timestamp
)
"""