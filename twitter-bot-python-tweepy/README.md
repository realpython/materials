# How to Make an X (Twitter) Bot in Python With Tweepy

This folder contains the code for the Real Python tutorial [How to Make an X (Twitter) Bot in Python With Tweepy](https://realpython.com/twitter-bot-python-tweepy/).

## Setup

You need Python 3.9 or later. The code was tested on Python 3.15 with Tweepy 4.17.0.

Create and activate a [virtual environment](https://realpython.com/python-virtual-environments-a-primer/), then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Follow the tutorial to create an app in the [X Developer Console](https://console.x.com). Choose the *Automated App or bot* type, and register `http://127.0.0.1:8000/callback` as the callback URL. Copy the app's **Client ID** and **Client Secret** into `authorize.py`, then run it once to authorize your account:

```sh
(venv) $ python authorize.py
```

The script opens the OAuth 2.0 authorization flow in your browser and writes the access and refresh tokens to `token.json`. Never commit `token.json`, because the tokens are your bot's password. If the refresh token stops working, run `authorize.py` again.

The bots read the app's credentials from two environment variables:

```sh
$ export CLIENT_ID="your-client-id"
$ export CLIENT_SECRET="your-client-secret"
```

The X API is pay-per-use. You need to add credits in the Developer Console before any request goes through.

## Usage

Run the bots from this folder so that they find `token.json`:

```sh
(venv) $ python bots/followfollowers.py
```

- `authorize.py`: one-time OAuth 2.0 authorization that creates `token.json`
- `bots/config.py`: creates a `tweepy.Client` that refreshes its access token before it expires and saves the new refresh token
- `bots/followfollowers.py`: follows back everyone who follows you
- `bots/likerepost.py`: likes and reposts recent posts that mention Python or Tweepy
- `bots/autoreply.py`: replies to mentions that contain the words "help" or "support"

Each bot polls the X API once a minute. Stop it with `Ctrl-C`.

### Docker

The `Dockerfile` packages the Like & Repost bot. Build and run it with the token file mounted into the container, so that refreshed tokens survive a restart:

```sh
$ docker build . -t like-repost-bot
$ docker run -it -e CLIENT_ID="your-client-id" \
 -e CLIENT_SECRET="your-client-secret" \
 -v "$(pwd)/token.json:/bots/token.json" \
 like-repost-bot
```

## Author

- **Miguel Garcia**

## License

Distributed under the MIT license. See `LICENSE` in the root directory of this `materials` repo for more information.
