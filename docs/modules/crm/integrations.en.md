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

Disabling Telegram or VK stops messages to that channel and hides its switch in customer profiles. Another channel is not enabled automatically: check the [notifications available to customers](../app/customer-notifications.md).

## AI { #ai }

1. In **Integrations → AI**, enable **AI integration**, choose a model, and paste an API key from your OpenAI account. Keep the key secret.
2. Click **Check connection**. Settings save immediately.
3. Reload the page: **AI chats**, marked with a magic wand, appears in the CRM header. **Write with AI** becomes available in mailings.

The CRM does not show a saved key. To replace it, paste a new key into the same field. To delete the key, click **Remove key** and confirm: AI does not work without a key.

Review responses before using them. Chats are deleted after two weeks.


In **AI chats**, store owners can ask which audience to contact, how segment sizes changed over a period,
or how past campaigns compare. Specify a location and dates, for example:
“Compare last month’s campaigns for this location and suggest a mailing for loyal customers.”
The assistant gives advice and can estimate an eligible audience after consent, channel, and frequency checks.
Create campaigns and segments yourself in [Mailings](mass-mailings.md).

Check the location, period, and calculation dates in the answer. Missing history means insufficient data.
Changes in segment sizes do not show which customers moved between segments. Purchases by a campaign
 audience alone do not prove that the mailing caused them or paid for itself.

## Addresses { #addresses }

With suggestions, customers type the start of a delivery address in their profile or at checkout and select a match from the list. Suggestions cover only addresses in Russia: if [general settings](general-settings.md#general) use another country, there is no search.

If the app has no **Address search** field or shows few suggestions, connect DaData:

1. Get an API key in your [DaData](https://dadata.ru/) account. DaData is an address suggestion service. Keep the key secret.
2. In **Integrations → Addresses**, paste the key into **DaData API key**. The key saves immediately.
3. Reopen the app and add an address in the profile: **Address search** is the first field in the address form. [How customers use the search](../app/account.md#addresses-and-bonus-points).

If **Address search** appears but shows no suggestions, check the key and the remaining request limit in your DaData account.

The CRM does not show a saved key. To replace it, paste a new key into the same field. To turn DaData off, click **Remove key** and confirm.

## Custom { #пользовательские }

The Tellem team configures actions that run when an order enters selected statuses. These actions may send order data to external systems. Store owners can check the result through **REST request history** for the selected integration.

!!! warning "Running an action again"
    **Run again** repeats the action in the external system. Check the first attempt's result before repeating it. If the integration issues digital codes, check the order's **System attributes**: you can send a saved code to the customer manually without issuing a second one.
