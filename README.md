# tgmsgbot: Docker Telegram Notifier

A "fire-and-forget" Docker container to send notifications to your Telegram account.

**Project Structure**

Ensure your directory contains the following files before building:
```
.
├── Dockerfile
├── notify.py
└── .env             # Optional (for Option B)
```


### 1. Prerequisites (Get your Credentials)

**Get a Bot Token:**

Open Telegram and search for @BotFather.

Send `/newbot`, give it a name and a username.

Copy the HTTP API Token (e.g., `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`).

**Get your Chat ID:**

Search for your new bot in Telegram and click Start.

Send a dummy message (e.g., "Hello") to your bot.

Visit this URL in your browser (replace `<YOUR_BOT_TOKEN>`):

`https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`

Look for `"chat":{"id": 123456789 ...}` inside the JSON response. That number is your `CHAT_ID`.

### 2. Build the Image

Run this command in the folder containing the Dockerfile and notify.py:

`docker build -t tgmsgbot .`


### 3. How to Run

There are two ways to run this.

**Option A: Inline Environment Variables (One-off)**

This is safer as secrets aren't saved in files.
```
docker run --rm \
  -e BOT_TOKEN="YOUR_TOKEN_HERE" \
  -e CHAT_ID="YOUR_CHAT_ID_HERE" \
  tgmsgbot -s "The backup job is finished!"
```

**Option B: Using an Environment File (Convenient)**

Create a file named .env in your directory:

```
BOT_TOKEN=123456:ABC-DEF...
CHAT_ID=987654321
```

Run the command pointing to that file:

```
docker run --rm --env-file .env tgmsgbot -s "The XXX program is done"
```

**Option C: Alias (The "Pro" Setup)**

If you want to type notify -s "msg" directly in your terminal, add this alias to your shell profile (.bashrc or .zshrc):
```
alias notify='docker run --rm --env-file /absolute/path/to/.env tgmsgbot'
```

Now you can just type:
```
notify -s "My server update is complete"
```

### 4. Troubleshooting

If the bot isn't working, check the following:

**1. "Chat not found" or 400 Error:**

Cause: The bot cannot initiate a conversation; you must message it first.

Fix: Open your bot in Telegram and ensure you have clicked Start or sent it a message before running the script.

**2. "Unauthorized" or 401 Error:**

Cause: Your `BOT_TOKEN` is incorrect.

Fix: Copy the token again from `@BotFather`. Ensure there are no extra spaces.

**3. "Server response" issues:**

The script prints the raw error from Telegram. If you see specific error codes, Google "Telegram API [error message]" for deta