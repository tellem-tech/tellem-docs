---
description: "Connect AI, address suggestions, Telegram, VK, iiko, and custom actions on order status changes in Tellem."
---

<span id="_1"></span>

# Integrations { #integrations }

Open **Integrations** and choose the service your store needs.

| Service | Task |
|---|---|
| AI | CRM chat assistant and [drafting a mailing](mass-mailings.md) |
| Addresses | [Address suggestions](#addresses) for customers in the app |
| Telegram | [Connect a bot, sign-in, and Mini App](../../getting-started/bot-setup.md) |
| VK | [Notifications and mailings from your store community](vk.md) |
| iiko | [Order transfer, tables, and stop lists](iiko.md) |
| Custom | Actions on order status changes, configured by the Tellem team |

Disabling Telegram or VK stops messages to that channel and hides its switch in customer profiles. Another channel is not enabled automatically: check the [notifications available to customers](../app/customer-notifications.md#channels).

## AI { #ai }

1. In **Integrations → AI**, turn on **AI Integration**, choose a model, and paste an API key from your OpenAI account. Settings are saved immediately. Keep the key secret.
2. Click **Test connection**.
3. Reload the page. A magic wand icon appears in the CRM header: this is **AI Chats**. The [**Write with AI**](mass-mailings.md#ai) button appears in mailings.

CRM does not show a saved key. To replace it, paste a new key into the same field. To delete the key, click **Remove key** and confirm: AI does not work without a key.

In **AI Chats**, you can ask whom to write to, how segments changed, and how past mailings performed. Specify a location and dates, for example: “Compare last month's mailings for this location and suggest a new one for loyal customers.” The assistant only gives advice: create [mailings](mass-mailings.md) and [segments](segments.md) yourself.

Before you use an answer, check its location, dates, and figures. Gaps in the history mean that data is missing, and a change in segment size does not show which customers moved into it. More purchases after a mailing do not mean that the mailing caused them: [how to evaluate the result](mass-mailings.md#campaign-result).

A chat is deleted two weeks after it is created, even if you are still using it. Save the answers you need elsewhere.

## Addresses { #addresses }

With suggestions, customers type the start of a delivery address in their profile or at checkout and select a match from the list. Suggestions cover only addresses in Russia: if [general settings](general-settings.md#general) use another country, there is no search.

If the app has no **Address search** field or shows few suggestions, connect DaData:

1. Get an API key in your [DaData](https://dadata.ru/) account. DaData is an address suggestion service. Keep the key secret.
2. In **Integrations → Addresses**, paste the key into **DaData API key**. The key saves immediately.
3. Reopen the app and add an address in the profile: **Address search** is the first field in the address form. [How customers use the search](../app/account.md#addresses-and-bonus-points).

If **Address search** appears but shows no suggestions, check the key and the remaining request limit in your DaData account.

CRM does not show a saved key. To replace it, paste a new key into the same field. To turn DaData off, click **Remove key** and confirm.

## Custom { #пользовательские }

The Tellem team configures actions that run when an order enters selected statuses. These actions may send order data to external systems. Store owners can check the result through **REST request history** for the selected integration.

!!! warning "Running an action again"
    **Retry** repeats the action in the external system. Check the first attempt's result before repeating it. If the integration issues digital codes, check the order's **System attributes**: you can send a saved code to the customer manually without issuing a second one.
