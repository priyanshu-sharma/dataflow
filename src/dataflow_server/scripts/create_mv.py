import os

queries = [
    'SELECT name, cast(review_count as INT) FROM df_business WHERE categories LIKE "%Restaurants%" ORDER BY review_count DESC;',
    'SELECT name, cast(review_count as INT) FROM df_user ORDER BY review_count DESC;',
    'SELECT b.city, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.city ORDER BY average_rating DESC;',
    'SELECT b.name, SUM(cast(r.useful as INT)) AS total_useful FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.name ORDER BY total_useful DESC;',
    'SELECT u.user_id, u.name, COUNT(DISTINCT b.state) AS state_count FROM df_review r JOIN df_business b ON r.business_id = b.business_id JOIN df_user u ON r.user_id = u.user_id GROUP BY u.user_id, u.name HAVING COUNT(DISTINCT b.state) > 1 ORDER BY state_count DESC;',
    'SELECT b.state, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.state ORDER BY average_rating DESC;',
    'SELECT b.name, COUNT(t.id) AS tip_count FROM df_tip t JOIN df_business b ON t.business_id = b.business_id GROUP BY b.name ORDER BY tip_count DESC;',
    'SELECT b.city, b.name, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.city, b.name HAVING COUNT(r.review_id) > 10  ORDER BY b.city, average_rating DESC;',
    'SELECT SUM(cast(compliment_hot as INT)) AS hot, SUM(cast(compliment_more as INT)) AS `more`, SUM(cast(compliment_profile as INT)) AS profile, SUM(cast(compliment_cute as INT)) AS cute, SUM(cast(compliment_list as INT)) AS list, SUM(cast(compliment_note as INT)) AS note, SUM(cast(compliment_plain as INT)) AS plain, SUM(cast(compliment_cool as INT)) AS cool, SUM(cast(compliment_funny as INT)) AS funny, SUM(cast(compliment_writer as INT)) AS writer, SUM(cast(compliment_photos as INT)) AS photos FROM df_user;',
    'SELECT u.user_id, u.name, u.review_count, COUNT(cast(t.id as INT)) AS tip_count, (cast(u.review_count as INT) + COUNT(cast(t.id as INT))) AS total_activity FROM df_user u LEFT JOIN df_tip t ON u.user_id = t.user_id GROUP BY u.user_id, u.name, u.review_count ORDER BY total_activity DESC;',
]


"""
most_reviewed_business - b
users_with_most_review - u
average_business_star_rating_by_city - r
business_with_most_useful_review - b
users_with_most_review_with_multiple_business - u
average_business_star_rating_by_state - r
top_business_with_most_tips - t
business_with_highest_rating_city_wise - b
user_common_compliments - u
active_users - u
"""
names = [
    "most_reviewed_business",
    "users_with_most_review",
    "average_business_star_rating_by_city",
    "business_with_most_useful_review",
    "users_with_most_review_with_multiple_business",
    "average_business_star_rating_by_state",
    "top_business_with_most_tips",
    "business_with_highest_rating_city_wise",
    "user_common_compliments",
    "active_users",
]

assert(len(queries) == len(names))
for i in range(0, len(queries)):
    os.system("""hive -e 'CREATE VIEW {} AS {}' """.format(names[i], queries[i]))
    os.system(
        """hive -e 'set hive.cli.print.header=true; INSERT OVERWRITE DIRECTORY "/user/curated_data/{}" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" STORED AS TEXTFILE SELECT * FROM {};' """.format(names[i], names[i])
    )
    os.system("""hdfs dfs -copyToLocal /user/curated_data/{} /home/priyanshu/dataflow/output/""".format(names[i]))
os.system("""hive -e 'show tables;'""")