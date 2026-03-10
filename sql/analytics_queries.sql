SELECT title, avg_rating, rating_count
FROM movie_summary
ORDER BY avg_rating DESC, rating_count DESC
LIMIT 10;

SELECT userId, total_ratings, avg_user_rating
FROM user_summary
ORDER BY total_ratings DESC
LIMIT 10;

SELECT genres, avg_genre_rating, total_ratings, unique_movies, unique_users
FROM genre_summary
ORDER BY total_ratings DESC
LIMIT 10;