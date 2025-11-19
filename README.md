# RedditData and Insights

This is a script I created to gain insights into various subreddits. This is for generating some business ideas and just general curiosity. 

<h2>How it works</h2> Gets the last 1000 posts in a subreddit. An LLM  is used to find issues/complaints/problems within the post, categorise them and propose a couple of digital/non-digital solutions. The resulting data is returned as a JSON array. This data is then injected into an HTML template file to produce a nicely formatted card view of the data.

<h2>Instructions</h2>

1. Create a personal use script app with your reddit account: https://www.reddit.com/prefs/apps<br>
2. Retreive your access token for the reddit API (commands are also in commands.txt)<br><br>
   Replace `YOUR_REDDIT_USERNAME` with your reddit username<br>
   Replace `YOUR_REDDIT_PASSWORD` with your reddit password<br>
   Replace `CLIENT_ID` with your apps id<br>
   Replace `CLIENT_SECRET` with your apps secret<br>

   There is another way to do this with OAuth2 without sending your reddit credentials but I believe it is more steps (see: https://github.com/reddit-archive/reddit/wiki/OAuth2)<br><br>

    For Command Prompt:<br>
    ```
    curl -X POST https://www.reddit.com/api/v1/access_token -u "CLIENT_ID:SECRET_ID" -H "User-Agent: myscript/0.1 by u/YOUR_REDDIT_USERNAME" -H "Content-Type: application/x-www-form-urlencoded" --data-urlencode           "grant_type=password" --data-urlencode "username=YOUR_REDDIT_USERNAME" --data-urlencode "password=YOUR_REDDIT_PASSWORD"
    ```
    
    For Insomnia:<br>
    ```
    curl -X POST https://www.reddit.com/api/v1/access_token \
      -u CLIENT_ID:SECRET_ID \
      -H "User-Agent: myscript/0.1 by u/YOUR_REDDIT_USERNAME" \
      -H "Content-Type: application/x-www-form-urlencoded" \
      --data-urlencode "grant_type=password" \
      --data-urlencode "username=YOUR_REDDIT_USERNAME" \
      --data-urlencode "password=YOUR_REDDIT_PASSWORD"
    ```

3. Open up get_data.py in your test editor of choice <br><br>
   Replace `PASTE_YOUR_REDDIT_USER_NAME_HERE` with your reddit username <br>
   Replace `PASTE_YOUR_ACCESS_TOKEN_HERE` with the access token from step 2 <br>
   Replace `PASTE_OPENAI_API_KEY_HERE` with your openAI API Key <br>
4. Run the script: py get_data.py guitar <br>
   I used the subreddit `guitar` as an example

<h2>Result</h2>

You should see some output such as:<br><br>
![Alt text](Screenshots/Screenshot1.png)

And inside the folder `guitar` you can open index.html and it will show you the formatted data in a webpage <br><br>
![Alt text](Screenshots/Screenshot2.png)

