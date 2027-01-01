---
description: "Sign in to the Tellem app, manage personal details and bonus points, merge accounts, review sessions, and install the app."
---

<span id="_1"></span>

# Account and app installation { #account-installation-and-notifications }

Sign in to place orders, save addresses, and connect bonus points. Without signing in, you can [browse products and build a cart](ui-and-pages.md).

<span id="_3"></span>

## Sign-in and registration { #sign-in-and-registration }

1. Open your profile using the button in the home screen header and click **Log in**. On a computer, **Log in** is right in the header.
2. Enter your email and click **Get code**.
3. Enter the six-digit code from the email and click **Log in**.

If you have no account yet, it is created after you enter the code, and an automatically generated password arrives by email.

???+ example "Example: signing in with an email code"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![In the profile, the customer clicks Войти (Log in), enters an email, clicks Получить код (Get code), enters the six-digit code from the email and clicks Войти. The signed-in profile then shows the customer's details.](../../media/app/app-sign-in-email.gif){ width="960" height="540" loading=lazy }](../../media/app/app-sign-in-email.gif)
    </figure>

**Receive informational newsletters from the store** is selected by default and applies only when creating an account. Later, change your subscription in [notification settings](customer-notifications.md#mailings).

Other sign-in methods:

- **By password.** Click **Sign in with password** and enter your email and password. **Forgot password?** sends a reset code; a new request invalidates the previous code. Resetting the password ends all previous sessions.
- **Through Telegram.** Click the Telegram button above the form, start the store bot, tap **Confirm sign-in**, and return to the app.
- **Through VK ID or Yandex.** Click the service button above the form.

The sales area you selected before sign-in replaces the one saved in your account if it is still available.

If the store is open inside Telegram, you sign in with your Telegram account. Passwords, **Active sessions**, **Sign out**, Telegram linking, and push notifications are absent there. To manage them, open the store link in a browser and sign in with the Telegram button.

### If you cannot sign in { #sign-in-problems }

- **The code expired or is not accepted.** Request a new one when the countdown on the screen ends.
- **The app says your email is unconfirmed.** Sign in through a linked Telegram, VK ID, or Yandex account.
- **Telegram did not open.** Click **Telegram didn't open? Open the link**.
- **The time to confirm in Telegram ran out.** Start sign-in again.
- **Nothing helped.** Contact the store.

<span id="_2"></span>

## Profile { #profile }

Without signing in, you can choose the language and theme and install the app in the profile; choose a sales area [in the home screen header](ui-and-pages.md#home-screen). On a computer, the language, the theme and the app installation are at the bottom of the home page and the catalog.

After sign-in, the profile also shows your personal data, orders, addresses, sales area, and bonus points, if the store uses them. Store contacts are under **Support** if the owner added them.

??? example "Example: the top of the profile"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The profile sheet: the name card and the 100 bonus points, My orders and Delivery addresses tiles are highlighted; the store card is below.](../../media/app/app-profile-overview.png){ width="1280" height="720" loading=lazy }](../../media/app/app-profile-overview.png)
    </figure>

The language on first opening depends on Telegram or your browser; after sign-in, your choice is saved to your account. The **System** theme follows your device; Telegram's theme does not affect the app.

<span id="_4"></span>

## Personal details and sign-in methods { #personal-details-and-sign-in-methods }

Open **Profile → your name card**, change your first name, last name, or phone, and click **Save**.

**Save** does not change your email. To change it:

1. Enter the new address in **E-mail** and click **Send confirmation code**.
2. Enter the code from the email and click **Confirm**.

The store notifies your previous verified address of the change.

If the email does not change:

- **Another account of yours already uses the address.** The app offers to [merge the accounts](#merge-accounts). If you declined or the offer expired, request a new code.
- **The second account's address is unverified.** Sign in to the second account through a linked service, click **Verify email** in its personal data, and enter the code. Then change the email in the first account again. If the button is unavailable or you cannot access that inbox, contact the store.

**Change password** requires the current password and ends sessions on other devices. If you have no password of your own yet, for example after signing in only through an external service, use **Set password**.

When you sign in or link a service, the app fills in empty first name, last name, and phone fields if the service supplies them. Linking Yandex or VK ID also fills in an empty email if no other customer uses the address. Values you edited or cleared manually are preserved.

Profile details are filled in at [checkout](checkout.md) until you edit the recipient's details in the order itself.

### Birthday { #birthday }

Enter the date in advance: for gift points, before your birthday; for a discount, before it starts, which can be several days before your birthday. If you save the date later, you get no gift for this birthday.

In your personal data, choose the day and month and click **Save**. If the store offers a gift, its amount and validity period appear under the date. To clear the date, click **Remove date**, then **Save**.

Gift points require a [bonus account](#addresses-and-bonus-points). You can connect it on the birthday itself if you saved the date in advance.

??? example "Example: birthday discount in the profile"

    Example with demo data: a **10%** discount applies for **3 days before, on the birthday, and 3 days after**, or 7 days in total. For a birthday on December 28, that is December 25 through December 31. Your store's terms may differ. The images show the Russian interface.

    <figure markdown="span">
    [![Profile: the Birthday not set card is highlighted; its text offers a 10% discount on products if you enter your birthday in advance. The Anna Petrova card is above it.](../../media/app/app-birthday-card.png){ width="1280" height="720" loading=lazy }](../../media/app/app-birthday-card.png)
    </figure>

    <figure markdown="span">
    [![Personal data: the Birthday card is highlighted, with day 28, month 12, a line saying the 10% discount on products applies from 25.12 through 31.12 inclusive, and the Remove date button.](../../media/app/app-birthday.png){ width="1280" height="720" loading=lazy }](../../media/app/app-birthday.png)
    </figure>

<span id="_5"></span>

## Addresses and bonus points { #addresses-and-bonus-points }

Open **Profile → Delivery addresses → Add address**, fill in the address, and click **Save**. You can select the saved address at [checkout](checkout.md).

If the form has an **Address search** field, enter at least three characters, such as the city and street, and select a suggestion. It fills in the address down to the house number and the postal code; enter the entrance, floor, and apartment yourself. If the app asks for a house number, add it in the search or in **House**.

??? example "Example: saving a delivery address"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Adding a demo address: entering the country, region, city, street, and house number, saving, and checking the new card in the address list.](../../media/app/app-delivery-address.gif){ width="960" height="540" loading=lazy }](../../media/app/app-delivery-address.gif)
    </figure>

If the store has enabled its bonus program and you have no bonus account, **Join the bonus program** opens after sign-in. Enter your phone number in +7 format and click **Register**. The number is saved to your profile; you cannot use another customer's number. The window does not appear while you are making a purchase. If you close it, it will not open by itself for a month, but you can join on any day: click **Connect bonus system** in your profile.

Points accumulate only after you connect the account. Welcome points, if the store offers them, are awarded immediately. See your balance, the rules, validity, and history under **Bonuses**.

<span id="_7"></span>

## Installation { #installation }

The installed app appears on your home screen and opens in a separate window. You do not need to sign in to install it.

=== "Android and computer"

    Select **Install app** in your profile and confirm the installation. On a computer, the link is also at the bottom of the home page.

    If the item is absent, reload the page. If it does not appear, the app is already installed or the browser does not support installation.

=== "iPhone and iPad"

    Open the store in Safari and select **Share → Add to Home Screen**.

    Open the app from your Home Screen and sign in again: your sign-in and a cart built without signing in do not carry over from Safari. Enable [push notifications](customer-notifications.md#push) in the installed app too.

=== "Telegram"

    You cannot install the app inside Telegram. Open the store link in a browser and follow the instructions for your device.

??? example "Example: “Install app” in the profile"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The lower part of the profile without signing in: the Install app row below the interface language block is highlighted, with legal document links under it.](../../media/app/app-install.png){ width="1280" height="720" loading=lazy }](../../media/app/app-install.png)
    </figure>

<span id="_6"></span>

## Active sessions { #active-sessions }

Open **Profile → Active sessions** to check which devices are signed in. After confirmation, **Log out of other devices** ends sessions on the other devices; the current device stays signed in.

## Linking and merging accounts { #linking-and-merging-accounts }

Sign-in services are at the bottom of the profile. To link VK or Yandex, click **Link** next to the service and confirm sign-in there.

### Link Telegram { #link-telegram }

1. Open your store profile in a browser and click **Link** next to Telegram.
2. Click **Open bot**. If Telegram did not open, click the button again.
3. In the bot chat, tap **Start**, then **I requested this on the website**.
4. Compare the account number in the bot's message with the number in the app.
5. If the numbers match, tap **Confirm linking** and return to the app.

!!! warning "Do not confirm linking from someone else's link"
    If someone else sent you the bot link, close the chat: otherwise your Telegram will be linked to their account.

### Unlink a service { #unlink-service }

Before unlinking, make sure another sign-in method remains: a verified email or another linked service. Unlinking Telegram or VK also requires another enabled channel under [Where to send](customer-notifications.md#channels).

### Merge accounts { #merge-accounts }

If the service you are linking or your new email already belongs to another account of yours at this store, the **Merge accounts** window opens. Check which account will remain and the warnings about bonus points and sign-in methods, then click **Merge**.

!!! warning "Merging cannot be undone"
    If only one account has orders, that account remains. If both have orders or neither does, you choose the account. You also choose when the second account's email is unverified.

| Data | What happens |
|---|---|
| Orders, addresses, cart, favorites | Move to the remaining account |
| Bonus points | If both accounts have a bonus account, only the remaining account's balance is kept. If only one does, its balance is kept. The transaction history is kept in any case |
| Sign-in through the same service in both | The remaining account keeps its sign-in; the other account's sign-in is disconnected |
| Email sign-in | One address remains. After an email change, it is the address you verified with the code. After linking a service, it is the verified address of the remaining account or, if it has none, of the other account. Signing in with a code sent to a different address creates a new account |
| Newsletters | An opt-out in either account stays in effect |
| Notification channels | A channel disabled in either account stays disabled if another enabled channel remains. Check [Where to send](customer-notifications.md#channels) |

<span id="push"></span>

## Notifications { #channels }

Manage Telegram, VK, email, push, and newsletters under **Profile → Notifications**: [how to connect and disable channels](customer-notifications.md#channels).

!!! info "For store owners"
    App name and icon, support contacts, and profile information sections: [store settings](../crm/general-settings.md). Birthday gifts: [promotions](../crm/promo-codes.md#birthday) and [bonus rules](../crm/bonus-system.md#birthday). For Telegram sign-in, [connect a bot](../../getting-started/bot-setup.md). Address suggestions: [Integrations → Addresses](../crm/integrations.md#addresses).
