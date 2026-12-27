---
description: "Create a Telegram bot with BotFather: choose a name, get a token, add an avatar, and connect it to Tellem."
---

<span id="telegram-"></span>

# Creating a Telegram bot { #creating-a-telegram-bot }

Customers use the bot to open the catalog, sign in to the app, and receive notifications. You create the bot in Telegram itself, then [connect it to the CRM](bot-setup.md).

!!! info "Already have a bot?"
    You do not need a new one. Copy its token: in [@BotFather](https://t.me/BotFather), send `/mybots`, select the bot, and click **API Token**. You do not need to regenerate the token. Then [connect the bot](bot-setup.md).

<span id="1-botfather"></span>

## 1. Open BotFather { #1-open-botfather }

1. Sign in to Telegram with the account that should own the bot.
2. Open [@BotFather](https://t.me/BotFather). If you use search, check the exact name **@BotFather** and the verification badge.
3. Click **Start**, if shown.

<figure markdown="span">
[![Searching for BotFather in Telegram: the official chat with the verification badge is highlighted.](../media/telegram/botfather-search.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-search.png)
</figure>

<span id="2-username"></span>

## 2. Choose a name and username { #2-choose-a-name-and-username }

1. Send the `/newbot` command.
2. Send the name customers will see. For example: **My Store | Catalog and Orders**.
3. Send a username, the bot's name for search and links. For example, **my_shop_order_bot** gives you the link `https://t.me/my_shop_order_bot`.

<figure markdown="span">
[![A chat with BotFather: the /newbot command is highlighted, followed by two questions, for the name and for a unique username. The owner’s answer is hidden.](../media/telegram/botfather-newbot.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-newbot.png)
</figure>

[Under Telegram's rules](https://core.telegram.org/bots/features#creating-a-new-bot), a username has 5 to 32 characters: Latin letters, digits, and underscores. It ends in **bot**. If the name is taken, send another one.

!!! warning "Choose a permanent username"
    You cannot change it later through BotFather, and it is part of the bot's link. You can change the display name at any time.

<span id="3"></span>

## 3. Copy the token { #3-copy-the-token }

BotFather sends the message **“Done! Congratulations on your new bot”**. Copy the token from it: the entire line below **“Use this token to access the HTTP API”**, with the digits, the colon, and the characters after it, without spaces.

<figure markdown="span">
[![The BotFather message about the new bot: the place of the token under “Use this token to access the HTTP API” is highlighted. The bot name and the token are hidden.](../media/telegram/botfather-token.png){ width="1280" height="720" loading=lazy }](../media/telegram/botfather-token.png)
</figure>

!!! warning "Treat the token like a password"
    It allows control of the bot. Do not publish it in chats or screenshots.

<span id="4"></span>

## 4. Add an avatar and description { #4-add-an-avatar-and-description }

This step is optional. Send BotFather a command, select the bot, and follow the prompts:

- `/setuserpic` — the bot's avatar, such as a logo.
- `/setdescription` — the description shown before the bot is started. For example: “My Store catalog and orders. Press Start to begin.”

Next: [connect the bot to the CRM and set up the welcome message](bot-setup.md).
