---
description: "Configure Tellem employee notifications: recipients, stores, channels, and customer message text."
---

<span id="_1"></span>

# Notifications { #notifications }

Choose which staff members receive messages about orders, stock, and store performance, and add your own text to customer notifications.

Where: **Settings → Notifications**. Set up staff on the **Staff** tab and customer text on the **Customers** tab.

<span id="for-sellers"></span>

<span id="_2"></span>

## For staff { #seller-notifications }

| Notification | When it is sent |
|---|---|
| Low stock | Every time stock changes while it is under the **Stock below** value; archived products are excluded |
| New order | An order is created as **New** or **Awaiting payment**, before payment |
| Order cancellation | A customer or staff member cancels an order |
| Overdue payment | An unpaid order is canceled or enters **Payment error** because the deadline expired or payment was declined |
| Unread orders | At the configured interval while **New** orders remain; **Repeat after** sets the interval in minutes |
| iiko errors | An order, status update, or stop list could not be transferred; the message includes [next steps](iiko-errors.md) |
| Daily digest | Every day at 12:00 Moscow time (09:00 UTC, Coordinated Universal Time), reporting yesterday |
| Weekly digest | Mondays at 12:00 Moscow time, reporting the previous calendar week |
| Monthly digest | The first day at 12:00 Moscow time, reporting the previous calendar month |

**Next delivery** shows the digest time in your own time zone. Set the payment deadline in the [payment method](payment-providers.md).

<span id="recipients"></span>

<span id="_3"></span>

## Recipients { #seller-recipients }

1. On the **Staff** tab, choose an **Event**: each event has its own recipients.
2. Under **Recipients**, click **Add** and select the staff member's account from the customer list.
3. In **Send via**, keep the channels you need. At first, CRM selects the channels available to the staff member, or **Automatic** if there are none.
4. In **Stores**, choose the staff member's stores. Without a store, messages will not arrive. Low stock does not have this field.

On a computer, changes save immediately. On a phone, open **Settings** next to the recipient, choose channels and stores, and tap **Save**.

???+ example "Example: choosing notification channels"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Adding a staff member as a recipient of the New order event: finding and selecting the account, keeping only Email under Send via and choosing the demo store; after a page refresh the settings remain.](../../media/crm/crm-staff-notifications.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-staff-notifications.gif)
    </figure>

**What each channel needs**

- **Telegram**: the staff member has linked their account and has not stopped the bot, and the [bot integration](../../getting-started/bot-setup.md) is enabled in CRM.
- **VK**: the [store community](vk.md) is connected, and the staff member has linked VK and [allowed community messages](../app/customer-notifications.md#vk).
- **Email**: the address is in the customer record, and mail delivery is configured on the platform.
- **Automatic**: the message goes through one available channel: Telegram, then VK, then email. If sending fails, it does not move to another channel.

If a channel is unavailable, a warning appears at **Send via**. Notification and mailing switches in the staff member's profile do not affect these messages.

**Pause or remove a recipient**

To pause messages, clear **Send via**: the recipient and their stores stay saved. To remove a recipient, click the trash icon in their row on a computer, or tap **Settings → Remove** on a phone. The staff member stops receiving only the selected event.

**What to keep in mind**

- **Unread orders** arrive as one list for all stores: a staff member also sees orders from other stores in it.
- **iiko errors** is available while at least one iiko connection is saved. It shares recipients with the **Notifications** step of the connection wizard; without them, nobody learns about an error. When the venue is unknown, all of them receive the message.

## Manager digests { #store-digests }

Add recipients for the digest you need and choose stores. Each store gets a separate block: revenue, completed orders, average order, new buyers, and a comparison with the previous period.

How to read the numbers:

- a new buyer is someone who completed their first purchase across the whole network;
- cancellations, returns, and payment errors do not count towards revenue;
- unprocessed orders are shown as of sending time, while payment errors and cancellations cover the period;
- changes for the **At risk** and **Need attention** groups appear once history has accumulated.

See [analytics](analytics.md) for metric definitions.

<span id="for-customers"></span>

<span id="_4"></span>

## For customers { #customer-status }

Customers receive **Order's status change** messages through all [available channels they have enabled](../app/customer-notifications.md#channels). You can add your own text to the system message:

1. On the **Customers** tab, click **Create**, choose a **Status**, and enter a **Message**.
2. Check **Result message** and save.

Each status can have one message: to change the text, edit the existing one. The text arrives in Telegram, VK, and email, but not in push. Only the main text is sent, without translations: all customers receive it in the same language.

If your [custom integration](integrations.md#пользовательские) writes data to the order, such as a pass number, you can insert it into the text. The format is shown under the **Message** field.
