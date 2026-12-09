# How to Make a Discord Bot in Python

This folder contains the code for the Real Python tutorial [How to Make a Discord Bot in Python](https://realpython.com/how-to-make-a-discord-bot-python/).

## Setup

You need Python 3.8 or later. The code was tested on Python 3.14 and 3.15.

Create and activate a [virtual environment](https://realpython.com/python-virtual-environments-a-primer/), then install the pinned dependencies:

```sh
$ python -m venv venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

Follow the tutorial to create an application, a bot user, and a guild in the [Discord Developer Portal](https://discord.com/developers/applications). On the bot's *Bot* page, switch on *Server Members Intent* and *Message Content Intent* under *Privileged Gateway Intents*.

Then copy `.env.example` to `.env` and fill in your bot's token and your guild's name:

```sh
(venv) $ cp .env.example .env
```

Never commit your `.env` file, because the token is your bot's password.

## Usage

Each script matches one stage of the tutorial. Run any of them from this folder:

```sh
(venv) $ python 01_connect.py
```

- `01_connect.py`: connects a `Client` to Discord
- `02_guild_info.py`: prints the name and ID of your guild
- `03_guild_members.py`: lists the guild's members (needs the members intent)
- `04_utils_find.py`: finds the guild with `discord.utils.find()`
- `05_utils_get.py`: finds the guild with `discord.utils.get()`
- `06_custom_client.py`: handles `on_ready()` in a `Client` subclass
- `07_welcome_members.py`: sends a direct message to new members
- `08_respond_to_messages.py`: answers `99!` with a Brooklyn Nine-Nine quote
- `09_raise_exception.py`: raises a `DiscordException` when someone types `raise-exception`
- `10_handle_exceptions.py`: writes those errors to `err.log` with a custom `on_error()`
- `11_bot_connect.py`: connects a `commands.Bot` instead of a `Client`
- `12_bot_commands.py`: adds the `!99` and `!roll_dice` commands with converters
- `13_bot_checks.py`: adds `!create-channel`, which requires the `admin` role

Stop a running bot with <kbd>Ctrl</kbd>+<kbd>C</kbd>.
