import argparse
import json
import requests
import openai
import os

# Function to fetch posts from Reddit API
def fetch_posts(subreddit, headers, limit=1000):
    url = f'https://oauth.reddit.com/r/{subreddit}/new?limit={limit}'
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(response.json())
        return []
    
    return response.json()["data"]["children"]

def fetch_subreddit_description(subreddit, headers):
    url = f'https://oauth.reddit.com/r/{subreddit}/about'
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Error fetching description: {response.status_code}")
        print(response.json())
        return ""

    data = response.json().get("data", {})
    return data.get("public_description", "")

# Function to format the Reddit posts data
def format_posts_data(posts):
    formatted_posts = []
    for post in posts:
        post_data = post["data"]
        formatted_posts.append({
            "title": post_data["title"],
            "selftext": post_data["selftext"][:200]  # Truncate if needed
        })
    return formatted_posts

# Argument parsing setup
def parse_arguments():
    parser = argparse.ArgumentParser(description="Fetch Reddit posts from a subreddit.")
    parser.add_argument("subreddit", type=str, help="The subreddit to fetch posts from.")
    return parser.parse_args()

def get_prompt_with_data(subreddit, sub_description, formatted_posts):
    prompt = (
        f"You are analyzing Reddit posts from the subreddit '{subreddit}', which is described as: {sub_description}\n\n"        
        "Each post consists of a title and text from the user. Your task is to:\n\n"
        "1. Read each post and determine if it mentions or implies a problem, issue, complaint, or difficulty related to the subreddit’s topic (especially technical difficulties).\n"
        "2. Extract a short description of the issue (generalized, not quoting the post).\n"
        "3. Outline possible digital or physical solutions/products to the issues.\n"
        "4. Ignore solutions that involve creating forums or online communities like Reddit.\n"
        "5. Consider the Ideal Customer Profile when suggesting solutions. The target are people using this subreddit.\n\n"
        "Return the result as a JSON array of objects sorted by count in descending order. Each object should have:\n"
        '- "issue": a short generalized label of the problem\n'
        '- "description: a few lines indicating the specific pain points of this issue\n'
        '- "digital-solution: propose a possible digital/SaaS solution if applicable to the problem, otherwise just print not applicable\n'
        '- "physical-solution: propose a possible product/non-digital service as a solution, otherwise just print not applicable\n'
        '- "count": the number of posts that mention this issue\n\n'
        "Posts:\n"
    )

    post_data = json.dumps(formatted_posts, indent=2)
    output = prompt + post_data

    return output

def main():
    # Parse the command-line arguments
    args = parse_arguments()

    # Set up your headers and access token (you can modify as per your setup)
    subreddit = args.subreddit
    user_name = 'PASTE_YOUR_REDDIT_USER_NAME_HERE'
    access_token = 'PASTE_YOUR_ACCESS_TOKEN_HERE'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'User-Agent': 'myscript/0.1 by u/{user_name}'
    }
    print(f"Fetching post data from r/{subreddit}")
    sub_desc = fetch_subreddit_description(subreddit, headers)

    # Fetch the posts from the subreddit provided in the command line argument
    posts = fetch_posts(subreddit, headers)


    os.makedirs(subreddit, exist_ok=True)
    # Save the raw data to a file
    filenameRaw = f"{subreddit}/raw_reddit_data.json"
    print(f"Saving data to file{filenameRaw}...")
    with open(filenameRaw, 'w') as file:
        file.write(json.dumps(posts, indent=2))

    # Format the posts data
    formatted_posts = format_posts_data(posts)
    # print(formatted_json)

    # Save the formatted posts to a file
    prompt = get_prompt_with_data(subreddit, sub_desc, formatted_posts)
    prompt_filename = f"{subreddit}/prompt.txt"
    print(f"Saving prompt to file{prompt_filename}...")
    with open(prompt_filename, 'w', encoding='utf-8') as file:
        file.write(prompt)

    ### OpenAI Call ###
    openai_api_key = 'PASTE_OPENAI_API_KEY_HERE'
    client = openai.OpenAI(api_key=openai_api_key)

    print(f"Executing prompt...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2048
    )
    response_dict = response.to_dict()
    output = response_dict['choices'][0]['message']['content']

    prompt_output_filename = f"{subreddit}/output.txt"
    print(f"Writing prompt output to file{prompt_output_filename}...")
    with open(prompt_output_filename, 'w', encoding='utf-8') as file:
        file.write(output)

    if output.startswith("```json"):
        output = output[len("```json"):].strip()
    if output.endswith("```"):
        output = output[:-len("```")].strip()

    # Read the HTML file
    with open("index_template.html", "r", encoding="utf-8") as f:
        html = f.read()

    # Inject the JSON into the data field
    html = html.replace("const data_to_replace = [];", f"const data = {output};")

    # Write the modified HTML back
    print(f"Creating webpage {subreddit}/index.html")
    with open(f"{subreddit}/index.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("Done!")

# Execute the script
if __name__ == "__main__":
    main()