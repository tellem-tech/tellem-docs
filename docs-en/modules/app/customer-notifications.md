---
description: "Connect Tellem notifications in Telegram, VK, email, and on your device, grant permissions, and manage newsletters."
---

<span id="_1"></span>

# Customer notifications { #customer-notifications }

Connect order and bonus messages under **Profile → Notifications**. You can also check an order's status in [My orders](checkout.md#orders).

## Where to send { #channels }

To connect a channel, select the action in its row:

- **Telegram:** **Connect**, then **Open bot**. [Confirm linking in the bot chat](#telegram).
- **VK:** **Connect** to link your account, or **Allow** to grant message permission. [Connect community messages](#vk).
- **Email:** **Add** if no address is set, or **Verify**. **Personal data** opens, where you [confirm the address with a code](#email).

Only channels offered by the store are visible. [Push notifications on your device](#push) are enabled separately.

Messages go to every enabled channel; a disabled channel is not replaced by another. You cannot disable the last enabled channel: enable another first. If the store offers only one channel, it has no switch.

??? example "Example: the Notifications screen"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The notifications sheet: the where-to-send block with its only channel, email (anna@example.com), is highlighted; the mailings switch is above it.](../../media/app/app-notification-channels.png){ width="1280" height="720" loading=lazy }](../../media/app/app-notification-channels.png)
    </figure>

## Telegram { #telegram }

1. Open the store in a browser, go to **Profile → Notifications**, and select **Connect** in the Telegram row.
2. Select **Open bot** and [link Telegram](account.md#link-telegram). Before confirming, compare the account number in the bot with the number in the app.
3. Return to the app. If it offers to merge accounts, first read [what is kept](account.md#merge-accounts).

If the row shows **Bot not started**, select **Connect**, then **Open bot**, and start the bot.

If you open the store inside Telegram, your account connects by itself. If the row shows **Tap Start in the bot chat**, open the bot chat and tap the button.

## VK { #vk }

<span id="vk_1"></span>

### Sign in or link VK { #sign-in-or-link-vk }

Choose **VK ID** on **Sign in or sign up**. If you already have a store account, sign in as usual first, then click **Link** next to VK in your profile or **Connect** under **Profile → Notifications**. This associates messages with your orders. If you connect from **Notifications**, you return to that screen afterwards.

Screenshots show the Russian interface.

<figure markdown="span">
[![The “Вход или регистрация” (Sign in or register) screen: the VK ID button above the email sign-in is highlighted, with the Yandex button to its right.](../../media/vk-setup/customer-login.png){ width="1280" height="720" loading=lazy }](../../media/vk-setup/customer-login.png)
</figure>

<span id="_2"></span>

### Allow messages { #allow-messages }

1. After sign-in or linking, allow messages using the VK button in **VK notifications**. Use the same VK account linked to the store.
2. Wait for connection to finish. If permission is already granted, click **Connect notifications**.

<figure markdown="span">
[![The “Уведомления в VK” (Notifications in VK) dialog when messages are already allowed: the “Подключить уведомления” (Connect notifications) button is highlighted, with “Позже” (Later) below it.](../../media/vk-setup/customer-connect.png){ width="1280" height="720" loading=lazy }](../../media/vk-setup/customer-connect.png)
</figure>

The permission covers private community messages about orders and bonus points, plus newsletters if you enable them. It does not join the community or subscribe you to its posts.

**Later** closes the offer; sign-in and ordering remain available. Return using **Allow** in the VK row under **Notifications**, without signing in again.

<span id="_3"></span>

### If it does not work { #if-it-does-not-work }

| Message | What to do |
|---|---|
| **The widget uses a different VK account** | Switch VK to the account linked to the store |
| **VK hasn't allowed community messages yet** | Allow messages using the VK button in **VK notifications** or in the community chat |
| **The VK widget is unavailable** | Click **Retry** or **Open VK**, allow messages in the community chat, then return to **Connect notifications** |
| **Couldn't connect notifications** | Try **Connect notifications** again; you do not need to grant permission again |

To stop messages, disable VK under **Where to send** or block messages in the community chat. VK ID sign-in and purchases remain available.

After you block messages in VK, the channel row updates on the next attempt to send a message and shows **Allow**. To resume delivery, click this button in the store app. Linking VK again or granting permission only in VK does not resume delivery.

<span id="e-mail"></span>

## Email { #email }

Signing in with an emailed code already confirms your address. If the address is not verified:

1. Select **Verify** in the email row. **Personal data** opens.
2. Click **Verify email**. If you entered a new address, the button is called **Send confirmation code**.
3. Enter the code from the email and click **Confirm**.

Emails arrive if the store has set up email delivery and you have enabled this channel. The switch does not disable sign-in emails or emails sent manually by the store.

<span id="push-notifications-on-your-device"></span>

## Push notifications on your device { #push }

1. After signing in, open **Profile → Notifications** and enable **Push notifications**.
2. Allow notifications in the browser prompt.

Push notifications report order status changes on this device; tapping one opens the order. Newsletters and bonus messages do not arrive by push.

If you cannot enable push:

- **Only work in the installed app.** On iPhone and iPad, [add the app to your Home Screen](account.md#installation), sign in there, and enable push in it.
- **Blocked in browser settings.** Allow notifications in the browser or system settings.
- **There is no push card.** The browser or store does not support push, or the store is open inside Telegram.

Signing out disables push on this device; enable it again after your next sign-in. **Log out of other devices** stops push on the other devices until their next sign-in.

<span id="_4"></span>

<span id="order-notifications-and-mailings"></span>

## Order notifications and mailings { #mailings }

The **Newsletters** switch at the top of the screen controls informational store messages: news and useful information, rather than advertising. It does not affect order and bonus messages, including bonus expiry reminders.

Newsletters arrive only in the channels enabled under [Where to send](#channels).

!!! info "For store owners"
    Connect a [VK community](../crm/vk.md) or [Telegram bot](../../getting-started/bot-setup.md). Create informational messages under [Mailings](../crm/mass-mailings.md). [CRM notification settings](../crm/crm-notifications.md) are for employees; customers connect channels in their app.
