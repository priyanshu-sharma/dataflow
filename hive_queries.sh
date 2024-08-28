#!/bin/bash

hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/review_business/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT name, cast(review_count as INT) FROM df_business WHERE categories LIKE "%Restaurants%" ORDER BY review_count DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/most_review_users/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT name, cast(review_count as INT) FROM df_user ORDER BY review_count DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/average_stars_rating_by_city/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT b.city, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.city ORDER BY average_rating DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/business_with_most_useful_review/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT b.name, SUM(cast(r.useful as INT)) AS total_useful FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.name ORDER BY total_useful DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY " /home/priyanshu/dataflow/results/users_with_multi_business_review/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT u.user_id, u.name, COUNT(DISTINCT b.state) AS state_count FROM df_review r JOIN df_business b ON r.business_id = b.business_id JOIN df_user u ON r.user_id = u.user_id GROUP BY u.user_id, u.name HAVING COUNT(DISTINCT b.state)  > 1 ORDER BY state_count DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/average_star_rating_by_state/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT b.state, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.state ORDER BY average_rating DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/business_with_most_tip/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT b.name, COUNT(t.id) AS tip_count FROM df_tip t JOIN df_business b ON t.business_id = b.business_id GROUP BY b.name ORDER BY tip_count DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/highest_average_rating_business/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT b.city, b.name, AVG(cast(r.stars as FLOAT)) AS average_rating FROM df_review r JOIN df_business b ON r.business_id = b.business_id GROUP BY b.city, b.name HAVING COUNT(r.review_id)  > 10  ORDER BY b.city, average_rating DESC'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/common_compliement_given_to_user/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT SUM(cast(compliment_hot as INT)) AS hot, SUM(cast(compliment_more as INT)) AS `more`, SUM(cast(compliment_profile as INT)) AS profile, SUM(cast(compliment_cute as INT)) AS cute, SUM(cast(compliment_list as INT)) AS list, SUM(cast(compliment_note as INT)) AS note, SUM(cast(compliment_plain as INT)) AS plain, SUM(cast(compliment_cool as INT)) AS cool, SUM(cast(compliment_funny as INT)) AS funny, SUM(cast(compliment_writer as INT)) AS writer, SUM(cast(compliment_photos as INT)) AS photos FROM df_user'


hive -e 'INSERT OVERWRITE LOCAL DIRECTORY "/home/priyanshu/dataflow/results/active_users/" ROW FORMAT DELIMITED FIELDS TERMINATED BY "|" SELECT u.user_id, u.name, u.review_count, COUNT(cast(t.id as INT)) AS tip_count, (cast(u.review_count as INT) + COUNT(cast(t.id as INT))) AS total_activity FROM df_user u LEFT JOIN df_tip t ON u.user_id = t.user_id GROUP BY u.user_id, u.name, u.review_count ORDER BY total_activity DESC'
