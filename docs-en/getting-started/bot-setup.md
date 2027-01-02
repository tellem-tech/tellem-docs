---
description: "Connect a Telegram bot to Tellem and set up the welcome message, buttons, and Mini App product links."
---

# Connect a Telegram bot { #telegram }

Once the bot is connected, customers can sign in through Telegram and open your store inside it. The bot also sends [customer messages](../modules/app/customer-notifications.md) and [employee notifications](../modules/crm/crm-notifications.md).

You need the bot's token. If you do not have a bot yet, [create one](telegram-bot.md) first.

<span id="1"></span>

## 1. Connect the bot { #1-connect-the-bot }

1. Open **Integrations → Telegram**.
2. Turn on **Telegram integration**.
3. Paste the token into **Bot token** and press **Tab** or click outside the field.

There is no **Save** button here: each change is saved after you enter it. Telegram sign-in starts working by itself and needs no separate setup.

!!! warning "Do not turn the integration off unless you need to"
    While it is off, the bot does not reply and customers cannot sign in through Telegram.

???+ example "Example: connect a bot, add a welcome message and a link"

    Example with demo data; the token in the recording is a placeholder. The recording shows the Russian interface.

    <figure markdown="span">
    [![Turning on the Telegram integration, entering the bot token, writing the welcome message and adding a link button; after a page refresh the settings remain.](../media/crm/crm-telegram-setup.gif){ width="960" height="540" loading=lazy }](../media/crm/crm-telegram-setup.gif)
    </figure>

<span id="2"></span>

## 2. Write a welcome message { #2-write-a-welcome-message }

Under **Welcome message**, replace “Welcome!” with your own text. Customers receive it when they start the bot. For example:

```text
Welcome to My Store!
Browse our catalog and place an order here.
Press the button below to start shopping.
```

The bot adds the button that opens the app by itself. Its label depends on the business type chosen in the [first sign-in wizard](registration.md#welcome-configuration-wizard):

| Business type | Button label |
| --- | --- |
| **Offline shop / retail chain** | **Open Shop** |
| **Online shop** | **Open catalog** |
| **Restaurant / cafe** | **Open menu** |

If **Multi-language editor** is on in the [general settings](../modules/crm/general-settings.md#general), fill in the welcome message and the labels of [your buttons](#4-add-links-optional) in every language you use.

<span id="6"></span>

## 3. Check the bot { #6-check-the-customer-experience }

1. Open your bot in Telegram on a phone and press **Start** or send `/start`.
2. Check the welcome text.
3. Press the button below it. Your store's app should open.

After checking, you can give customers the link to the bot.

### If the bot does not reply { #bot-does-not-reply }

1. Check that **Telegram integration** is on and that the token belongs to this bot and is pasted in full, without spaces.
2. If the welcome message has an image, remove it and send `/start` again. If the reply arrives, the image or its text [does not suit Telegram](#3-add-an-image-optional).

If this does not help or the app does not open, contact [Tellem support](https://t.me/tellem_tech_bot). Attach your store address and a screenshot of the error, with the token hidden.

## Optional { #optional }

<span id="3"></span>

### Image in the welcome message { #3-add-an-image-optional }

Under **Welcome message**, click **Load image** and choose a PNG or JPG file up to 10 MB. The cross next to the file removes the image.

!!! warning "With an image, the text can have up to 1024 characters"
    This is a [Telegram limit](https://core.telegram.org/bots/api#sendphoto). If the text is longer, customers receive neither the message nor the button, and the CRM does not warn you. After uploading an image, send `/start` to the bot and check the reply.

<span id="4"></span>

### Link buttons { #4-add-links-optional }

1. Click **Functional buttons**, then **Create**.
2. Enter a label in **Text**, such as “Our website”. In the field below, enter the page address without `https://`.
3. Click **Save**.

The buttons appear below the welcome message, before the button that opens the app.

### Product links { #4-mini-app }

When a customer presses **Share** on a product page in the store opened in Telegram, they get a Telegram link. For it to open the product rather than the bot chat, create a Mini App, an app inside Telegram, for your bot:

1. Choose **Go to app** in the CRM user menu and copy the store address from the browser's address bar.
2. In [@BotFather](https://t.me/BotFather), send `/newapp` and select your bot.
3. Answer BotFather's questions. Enter the store address and the short name **app**: links do not work with any other name.
4. Open the store in Telegram, press **Share** on a product, and check the link.

To open the store from the menu button in the bot chat as well, send `/mybots` to BotFather, select the bot, open **Bot Settings → Menu Button**, and enter the store address.
