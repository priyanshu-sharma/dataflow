# Find the Most Reviewed Businesses in a Specific Category:

"""
SELECT name, cast(review_count as INT)
FROM df_business
WHERE categories LIKE '%Restaurants%'
ORDER BY review_count DESC;
"""

# Find Users Who Have Written the Most Reviews:

"""
SELECT name, cast(review_count as INT)
FROM df_user
ORDER BY review_count DESC
LIMIT 10;
"""

# Find the Average Star Rating by City:

"""
SELECT b.city, AVG(cast(r.stars as FLOAT)) AS average_rating
FROM df_review r
JOIN df_business b ON r.business_id = b.business_id
GROUP BY b.city
ORDER BY average_rating DESC LIMIT 20;
"""

# Find Businesses with the Most Useful Reviews:

"""
SELECT b.name, SUM(cast(r.useful as INT)) AS total_useful
FROM df_review r
JOIN df_business b ON r.business_id = b.business_id
GROUP BY b.name
ORDER BY total_useful DESC
LIMIT 10;
"""

# Identify Users Who Wrote Reviews for Multiple Businesses in Different States:

"""
SELECT u.user_id, u.name, COUNT(DISTINCT b.state) AS state_count
FROM df_review r
JOIN df_business b ON r.business_id = b.business_id
JOIN df_user u ON r.user_id = u.user_id
GROUP BY u.user_id, u.name
HAVING COUNT(DISTINCT b.state) > 1
ORDER BY state_count DESC LIMIT 10;
"""

# Find the Average Star Rating by State:

"""
SELECT b.state, AVG(cast(r.stars as FLOAT)) AS average_rating
FROM df_review r
JOIN df_business b ON r.business_id = b.business_id
GROUP BY b.state
ORDER BY average_rating DESC LIMIT 50;
"""

# Find the Top 5 Businesses with the Most Tips:


"""
SELECT b.name, COUNT(t.id) AS tip_count
FROM df_tip t
JOIN df_business b ON t.business_id = b.business_id
GROUP BY b.name
ORDER BY tip_count DESC
LIMIT 10;
"""

# Find 40 Businesses with the Highest Average Rating in Each City:
# -- Consider businesses with more than 10 reviews

"""
SELECT b.city, b.name, AVG(cast(r.stars as FLOAT)) AS average_rating
FROM df_review r
JOIN df_business b ON r.business_id = b.business_id
GROUP BY b.city, b.name
HAVING COUNT(r.review_id) > 10 
ORDER BY b.city, average_rating DESC;
"""

# Find the Most Common Compliments Given to Users:


"""
CREATE MATERIALIZED VIEW common_compliments
AS
SELECT
    SUM(cast(compliment_hot as INT)) AS hot,
    SUM(cast(compliment_more as INT)) AS `more`,
    SUM(cast(compliment_profile as INT)) AS profile,
    SUM(cast(compliment_cute as INT)) AS cute,
    SUM(cast(compliment_list as INT)) AS list,
    SUM(cast(compliment_note as INT)) AS note,
    SUM(cast(compliment_plain as INT)) AS plain,
    SUM(cast(compliment_cool as INT)) AS cool,
    SUM(cast(compliment_funny as INT)) AS funny,
    SUM(cast(compliment_writer as INT)) AS writer,
    SUM(cast(compliment_photos as INT)) AS photos
FROM df_user;
"""
"""
INSERT OVERWRITE DIRECTORY "/user/curated_data/common_compliments"
ROW FORMAT DELIMITED
FIELDS TERMINATED BY "|"
STORED AS TEXTFILE
SELECT * FROM common_compliments;'

"""

# Identify the Top 10 Most Active Users (Based on Number of Tips and Reviews Combined):


"""
SELECT u.user_id, u.name, u.review_count, COUNT(cast(t.id as INT)) AS tip_count, (cast(u.review_count as INT) + COUNT(cast(t.id as INT))) AS total_activity
FROM df_user u
LEFT JOIN df_tip t ON u.user_id = t.user_id
GROUP BY u.user_id, u.name, u.review_count
ORDER BY total_activity DESC
LIMIT 10;
"""

# Identify Trends in Review Sentiment Over Time:


"""
SELECT month, AVG(stars) AS average_rating
FROM (
    SELECT date_format(r.review_date, 'yyyy-MM') AS month, cast(r.stars as FLOAT)
    FROM df_review r where r.review_date is not null
) subquery
GROUP BY month
ORDER BY month ASC;
"""
