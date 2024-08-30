"""
SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
FROM df_tip
GROUP BY CAST(id AS INT)
HAVING COUNT(*) > 1;

select max(cast(id as int)) from df_tip;

CREATE EXTERNAL TABLE df_tip (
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
LOCATION '/user/clean_data/tip';
"""

"""
SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
FROM df_user
GROUP BY CAST(id AS INT)
HAVING COUNT(*) > 1;

select max(cast(id as int)) from df_user;

CREATE EXTERNAL TABLE df_user (
    id string,
    install_ts string,
    user_id string,
    name string,
    review_count string,
    yelping_since string,
    useful string,
    funny string,
    cool string,
    fans string,
    average_stars string,
    compliment_hot string,
    compliment_more string,
    compliment_profile string,
    compliment_cute string,
    compliment_list string,
    compliment_note string,
    compliment_plain string,
    compliment_cool string,
    compliment_funny string,
    compliment_writer string,
    compliment_photos string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/clean_data/user';
"""

"""
SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
FROM df_business
GROUP BY CAST(id AS INT)
HAVING COUNT(*) > 1;

select max(cast(id as int)) from df_business;

CREATE EXTERNAL TABLE df_business (
    id string,
    install_ts string,
    business_id string,
    name string,
    address string,
    city string,
    state string,
    postal_code string,
    latitude string,
    longitude string,
    stars string,
    review_count string,
    is_open string,
    categories string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/clean_data/business';
"""

"""
SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
FROM df_review
GROUP BY CAST(id AS INT)
HAVING COUNT(*) > 1;

select max(cast(id as int)) from df_review;

CREATE EXTERNAL TABLE df_review (
    id string,
    install_ts string,
    review_id string,
    user_id string,
    business_id string,
    stars string,
    useful string,
    funny string,
    cool string,
    text string,
    review_date string
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '|'
STORED AS TEXTFILE
LOCATION '/user/clean_data/review';
"""

queries = [
    """
    CREATE EXTERNAL TABLE df_tip (
        id string,
        install_ts string,
        user_id string,
        business_id string,
        text string,
        `date` string,
        compliment_count string
    )
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY "|"
    STORED AS TEXTFILE
    LOCATION "/user/clean_data/tip";
    """,
    """select max(cast(id as int)) from df_tip;""",
    """
    SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
    FROM df_tip
    GROUP BY CAST(id AS INT)
    HAVING COUNT(*) > 1;
    """,
    """
    CREATE EXTERNAL TABLE df_user (
        id string,
        install_ts string,
        user_id string,
        name string,
        review_count string,
        yelping_since string,
        useful string,
        funny string,
        cool string,
        fans string,
        average_stars string,
        compliment_hot string,
        compliment_more string,
        compliment_profile string,
        compliment_cute string,
        compliment_list string,
        compliment_note string,
        compliment_plain string,
        compliment_cool string,
        compliment_funny string,
        compliment_writer string,
        compliment_photos string
    )
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY "|"
    STORED AS TEXTFILE
    LOCATION "/user/clean_data/user";
    """,
    """select max(cast(id as int)) from df_user;""",
    """
    SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
    FROM df_user
    GROUP BY CAST(id AS INT)
    HAVING COUNT(*) > 1;
    """,
    """
    CREATE EXTERNAL TABLE df_business (
        id string,
        install_ts string,
        business_id string,
        name string,
        address string,
        city string,
        state string,
        postal_code string,
        latitude string,
        longitude string,
        stars string,
        review_count string,
        is_open string,
        categories string
    )
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY "|"
    STORED AS TEXTFILE
    LOCATION "/user/clean_data/business"
    TBLPROPERTIES ('transactional'='true');
    """,
    """select max(cast(id as int)) from df_business;""",
    """
    SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
    FROM df_business
    GROUP BY CAST(id AS INT)
    HAVING COUNT(*) > 1;
    """,
    """
    CREATE EXTERNAL TABLE df_review (
        id string,
        install_ts string,
        review_id string,
        user_id string,
        business_id string,
        stars string,
        useful string,
        funny string,
        cool string,
        text string,
        review_date string
    )
    ROW FORMAT DELIMITED
    FIELDS TERMINATED BY "|"
    STORED AS TEXTFILE
    LOCATION "/user/clean_data/review";
    """,
    """select max(cast(id as int)) from df_review;""",
    """
    SELECT CAST(id AS INT) AS id_int, COUNT(*) AS count
    FROM df_review
    GROUP BY CAST(id AS INT)
    HAVING COUNT(*) > 1;
    """
]
import os
assert(len(queries) == 12)
for i in range(0, len(queries)):
    os.system("""hive -e '{}' """.format(queries[i]))
os.system("""hive -e 'show tables;'""")