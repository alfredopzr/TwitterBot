# import tweepy
# import datetime

# # Step 1: Set up Twitter API credentials
# # Twitter API credentials
# CONSUMER_KEY = 'OWRHRPxw14GJ0PdUOhXLy2xYp'
# CONSUMER_SECRET = 'cZAKKqp2XX3UIkGHzq67AxDMv352yDdXquMqobShC9NWQbjbsQ'
# ACCESS_TOKEN = '1372425123303686149-60XCUAoiS6RNi6eisaEi0JU1ImwZ5C'
# ACCESS_TOKEN_SECRET = 'tfOvA4yj4MpUWY0fd99hOJGKep0u40iNB4SdFUtYqB8Yd'
# # Authenticate with tweepy
# auth = tweepy.OAuthHandler(CONSUMER_KEY, CONSUMER_SECRET)
# auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)

# api = tweepy.API(auth)

# # Step 2: Search for tweets related to your city
# city_name = "Reynosa"
# since_date = (datetime.datetime.now() - datetime.timedelta(days=7)).strftime('%Y-%m-%d')
# tweets = api.search_tweets(q=city_name, count=100, since=since_date, tweet_mode='extended', lang='en')

# # Step 3: Filter tweets based on engagement metrics
# # Here, we'll sort based on retweet count + favorite count to get tweets with most engagement.
# sorted_tweets = sorted(tweets, key=lambda tweet: tweet.retweet_count + tweet.favorite_count, reverse=True)

# # Step 4: Retrieve the top 10 tweets
# top_10_tweets = sorted_tweets[:10]

# # Displaying the top 10 tweets
# for tweet in top_10_tweets:
#     print(f"User: {tweet.user.screen_name}, Tweet: {tweet.full_text}, Retweets: {tweet.retweet_count}, Favorites: {tweet.favorite_count}\n")
import tweepy
import datetime

# Authenticate with tweepy
auth = tweepy.OAuthHandler(CONSUMER_KEY, CONSUMER_SECRET)
auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)

api = tweepy.API(auth, wait_on_rate_limit=True)

# Step 2: Search for tweets related to your city
city_name = "Reynosa"

tweets = api.search(q=city_name, count=100)

# for tweet in tweepy.Cursor(api.search_tweets, q=city_name, tweet_mode='extended', lang='en').items(1000):  # Increased limit to gather more tweets
#     tweets.append(tweet)

# Manually filter tweets from the last week
one_week_ago = datetime.datetime.now() - datetime.timedelta(days=7)
filtered_tweets = [tweet for tweet in tweets if tweet.created_at > one_week_ago]

# Step 3: Filter tweets based on engagement metrics
sorted_tweets = sorted(filtered_tweets, key=lambda tweet: tweet.retweet_count + tweet.favorite_count, reverse=True)

# Step 4: Retrieve the top 10 tweets
top_10_tweets = sorted_tweets[:10]

# Displaying the top 10 tweets
for tweet in top_10_tweets:
    print(f"User: {tweet.user.screen_name}, Tweet: {tweet.full_text}, Retweets: {tweet.retweet_count}, Favorites: {tweet.favorite_count}\n")
