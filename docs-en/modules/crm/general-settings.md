---
description: "Configure Tellem general settings, support contacts, profile sections, and the installed app name and icon."
---

<span id="general-settings-support-and-pwa"></span>

<span id="pwa"></span>

# General settings, support, and PWA { #general-settings }

Most changes on the **General** and **PWA** screens save immediately.

<span id="_1"></span>

## General { #general }

Open **Settings → General**.

!!! warning "Check the country before you start"
    You cannot change it after creating the first store or order.

| Setting | What changes |
| --- | --- |
| **Automatically create assortment** | A new product immediately appears in every store with zero quantity. |
| **Assortment with zero quantity** | Whether customers see sold-out products. See the [inventory guide](inventory.md#remove-a-product-from-sale) for details. |
| **Product reservation** | A product in the cart is held for the customer. If they are inactive for longer than the set time, the reservation is released and the quantity in the cart becomes zero. |
| **Reserve items instead of buying** | Customers place orders without paying: the choice of payment method disappears for all orders, and the button is called **Reserve**. |
| **Adult warning** | Customers confirm their age when opening the app. |
| **Multi-language editor** | You can enter names and descriptions in each app language. Without it, all customers see the same text. If you turn it off and then edit a text, its translations are deleted. |

<span id="store-customer-notice"></span>

<span id="_2"></span>

### Store alert { #customer-notice }

Create a message, such as an order delay notice, select a chain, and turn on **Active**. All customers of that chain see it on the app's home page, signed in or not. A chain has one active alert: a new one turns off the previous one.

??? example "Example: an order preparation time notice"

    Example with demo data. The images show the Russian interface.

    <figure markdown="span">
    [![The store customer notice section in Settings, General: the demo chain has a 40-minute preparation notice and its Active switch is on and highlighted.](../../media/crm/crm-customer-notice.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-customer-notice.png)
    </figure>

    <figure markdown="span">
    [![The app home screen: the preparation notice is highlighted below the Catalog and Favorites buttons.](../../media/app/app-customer-notice.png){ width="1280" height="720" loading=lazy }](../../media/app/app-customer-notice.png)
    </figure>

<span id="additional-information-in-the-customer-profile"></span>

<span id="_3"></span>

### Additional information for users { #profile-sections }

Add a section with a name and content, such as store rules. It appears in the profile of signed-in customers. To show it to guests as well, turn on **Public section**. On a computer, the sections are also at the bottom of the home page and the catalog.

<span id="_4"></span>

## Support { #support }

Add an employee customers can write to:

1. Ask the employee to sign in to the app so that they have an account.
2. Open **Settings → Support** and click **Add contact**.
3. In **Customer**, select their account and enter a display name and description.

In their profile and orders, customers see the name, the description, and Telegram and email icons if the employee has them. The phone number is not shown. Until you add a contact, signed-in customers do not see the **Support** item. On a computer, guests always see the **Support** link at the bottom of the page: it asks them to sign in.

???+ example "Example: a support contact"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Adding a support contact: in Settings, Support the staff member's account is chosen in Customer, the display name and description are entered and saved; in the app, the Support row in Profile opens the contact card.](../../media/crm/crm-support-contact.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-support-contact.gif)
    </figure>

A support contact receives no service messages. Add the people who should get new orders and iiko errors to the [notification recipients](crm-notifications.md#seller-recipients).

<span id="pwa_1"></span>

## PWA { #pwa-settings }

A PWA is an app customers [install from their browser](../app/account.md#installation). Under **Settings → PWA**, set:

- **App name**: up to 64 characters. If empty, the store address without `.tellem.store` is used.
- **Icon**: a square PNG of at least 512×512 pixels, up to 2 MB.

Names and icons on devices where the app is already installed take time to update.
