---
description: "Sign in to the Tellem app, manage personal details and bonus points, merge accounts, review sessions, and install the app."
---

<span id="_1"></span>

# Account, installation, and notifications { #account-installation-and-notifications }

Sign in to place orders, save addresses, and connect bonus points. Without signing in, you can [browse products and build a cart](ui-and-pages.md).

<span id="_2"></span>

## Profile { #profile }

Open your profile using the button in the home screen header. The card with your name opens **Personal data**; **My orders**, **Delivery addresses**, and bonus points, if enabled by the store, are nearby. Find store contacts under **Support**; this item appears if the owner added contact details.

??? example "Example: the top of the profile"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The profile sheet: the name card and the 100 bonus points, My orders and Delivery addresses tiles are highlighted; the store card is below.](../../media/app/app-profile-overview.en.png){ width="1280" height="720" loading=lazy }](../../media/app/app-profile-overview.en.png)
    </figure>

Choose your sales area, interface language, and theme in the profile. The language on first opening depends on Telegram or your browser; after sign-in, your choice is saved to your account. **System** theme follows your device; **Light** and **Dark** are manual choices. The app does not inherit Telegram's theme.

<span id="_3"></span>

## Sign-in and registration { #sign-in-and-registration }

Open your profile and click **Log in**. In **Sign in or sign up**, enter your email, click **Get code**, enter the six-digit code from the email, and click **Log in**. Your profile opens after sign-in. A new account is created after code confirmation. If the code expires or stops working after incorrect attempts, request a new one; the screen shows the wait before another request. On your first code sign-in, you receive an email with an automatically generated password.

If the app says your email is unconfirmed, sign in with a linked service. If you cannot sign in, contact the store.

???+ example "Example: signing in with an email code"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![In the profile, the customer clicks Войти (Log in), enters an email, clicks Получить код (Get code), enters the six-digit code from the email and clicks Войти. The signed-in profile then shows the customer's details.](../../media/app/app-sign-in-email.en.gif){ width="960" height="540" loading=lazy }](../../media/app/app-sign-in-email.en.gif)
    </figure>

**Receive informational store mailings** is selected by default and applies only when creating an account. Later, change your subscription in [notification settings](customer-notifications.md#mailings).

Other sign-in methods:

- **Sign in with password** uses your email and password. **Forgot password?** sends a reset code. Requesting a new code invalidates the previous one. A new password must contain at least 8 characters. Resetting the password ends all previous sessions.
- **Telegram, VK ID, and Yandex**: select an available button above the form. For Telegram, start the store bot, tap **Confirm sign-in**, then return to the app. If Telegram does not open, click **Telegram didn't open? Open the link**. If confirmation expires, start sign-in again.

If the sales area selected before sign-in is still available, it replaces the one saved in your profile, including when signing in through VK ID or Yandex.

In the Telegram Mini App, the app running inside Telegram, sign-in uses your Telegram account. Passwords, **Active sessions**, **Sign out**, Telegram linking, and push notifications are unavailable there. To manage them, open the store link in a browser and sign in using the Telegram button.

<span id="_4"></span>

## Personal details and sign-in methods { #personal-details-and-sign-in-methods }

Open **Profile → your name card → Personal data** to change your first name, last name, phone, or email. To change your email, enter the new address in **E-mail**, click **Send confirmation code**, enter the code from the email, and click **Confirm**.

If another account at this store uses the address, the app offers to [merge the accounts](#linking-and-merging-accounts) if the address is verified there or that account has no way to sign in without it. When you merge with an account where the address is unverified, the app always asks you which account to keep. Click **Merge** to keep the address you verified with the code on the merged account. If you cancel the merge or the offer expires, request a new code to try again.

If changing your email or merging accounts removes a verified email address, the store sends a notice to that address.

If the app refuses the merge because the other account has an unverified address, sign in to that account through a linked service. Select **Verify email** in its personal data, enter the code from the email, then try changing the email on the first account again. If the button is unavailable or you cannot access that inbox, contact the store for help.

**Change password** requires the current password and ends sessions on other devices. If you have no password of your own, for example after using only an external sign-in service, use **Set password**.

When you sign in or link a service, the app fills in empty first name, last name, and phone fields if the service supplies them. Values you edited or cleared manually are preserved. Profile details are filled in at [checkout](checkout.md) until you edit the recipient's details in the order itself.

### Birthday discount example { #birthday }

In **Personal data**, choose the day and month of your birthday, without the year, and click **Save**. **Remove date** clears both fields; save that change too. You can enter your birthday even if the store offers no gift.

If the store offers a birthday gift and you have not saved a date yet, the profile shows a **Birthday not set** card with the gift amount. Click it to open **Personal data**. Once you save the date, the card disappears, and the gift amount and validity period appear under the date.

??? example "Example: birthday discount in the profile"

    Example with demo data: a **10%** discount applies for **3 days before, on the birthday, and 3 days after**, or 7 days in total. For a birthday on October 31, that is October 28 through November 3. Your store's terms may differ. The images show the Russian interface.

    <figure markdown="span">
    [![Profile: the Birthday not set card is highlighted; its text offers a 10% discount on products if you enter your birthday in advance. The Anna Petrova card is above it.](../../media/app/app-birthday-card.en.png){ width="1280" height="720" loading=lazy }](../../media/app/app-birthday-card.en.png)
    </figure>

    <figure markdown="span">
    [![Personal data: the Birthday card is highlighted, with day 31, month 10, a line saying the 10% discount on products applies from 28.10 through 03.11 inclusive, and the Remove date link.](../../media/app/app-birthday.en.png){ width="1280" height="720" loading=lazy }](../../media/app/app-birthday.en.png)
    </figure>

For a discount, save the date before the promotion period begins; for gift points, before the birthday starts. Saving it later does not unlock a gift whose period has begun. Bonus points require a connected bonus account; you can connect it on the birthday itself if you saved the date in advance.

### Linking and merging accounts { #linking-and-merging-accounts }

Sign-in methods are at the bottom of the profile. Before unlinking, verify your email or make sure you can sign in with another linked service. Before unlinking your last contact channel, connect another notification channel under [Where to send](customer-notifications.md#channels). A password or another sign-in method alone does not meet this requirement.

If your profile has no email, linking Yandex ID or VK ID fills it with the address the service provides. The field stays empty if the service sends no address or another customer already uses it. Linking keeps any email already in your profile.

To link Telegram, open your store profile in a browser and select **Link** next to Telegram. Select **Open bot**, then tap **Start** and **I requested this on the website** in your private chat with the bot. Compare the account number in the bot’s message with the number on the storefront. If the numbers match and you started the request, tap **Confirm linking**. If Telegram did not open, select **Open bot** again. After confirming, return to the storefront. If Telegram is already linked to another account at the store, confirm the merge on the storefront.

!!! warning "Merging cannot be undone"
    When you merge accounts by linking a service or changing your email, orders, delivery addresses, the cart, and favorites move to the account you keep. After merging by changing your email, use the address you verified with the code to sign in by email. Your previous address can no longer sign you in to the merged account.

If both accounts sign in through the same service, for example with different Telegram or Yandex accounts, the selected account keeps only its own sign-in through that service, and the other account's sign-in is disconnected. The **Merge accounts** dialog shows this sign-in before you confirm.

If both accounts have bonus accounts, the app warns you before merging that only the balance of the account you choose will be kept. If only the other account has a bonus account, it moves with its balance. The bonus transaction history is preserved.

An opt-out from marketing messages on either account remains in effect after merging.

A notification channel disabled in either account stays disabled if at least one enabled channel remains after merging. Otherwise, the selected account's channels are kept. Check [notification settings](customer-notifications.md#channels) after merging.

<span id="_5"></span>

## Addresses and bonus points { #addresses-and-bonus-points }

Open **Profile → Delivery addresses → Add address**. Enter a label, fill in the address, and tap **Save**. You can select the saved address at [checkout](checkout.md).

If the store has address suggestions, **Address search** is the first field in the address form. Enter at least three characters, such as the city and street, and select a suggestion. It replaces the country, region, city, street, house, and postal code, and keeps the label, entrance, floor, and apartment. If the selected suggestion has no house number and the store requires one, the app asks for it: keep typing in the search or fill in **House**. You can edit every field manually. If there are no suggestions, fill in the address fields below the search.

??? example "Example: saving a delivery address"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Adding a demo address: entering the country, region, city, street, and house number, saving, and checking the new card in the address list.](../../media/app/app-delivery-address.en.gif){ width="960" height="540" loading=lazy }](../../media/app/app-delivery-address.en.gif)
    </figure>

If the store has enabled its bonus program and you do not have a bonus account yet, **Join the bonus program** opens after sign-in. Check or enter your phone number in +7 format and tap **Register**. The number is saved to your profile; you cannot use another customer's number. You can close the window with the close icon and return to registration through **Connect bonus system** in your profile.

Points start accumulating after you connect the account; welcome points, if offered by the store, are awarded when you connect. Their amount appears in the invitation and registration card. After registration, the card shows your balance and nearest expiry date. Open **Bonus points** to check the rules, validity, and history.

<span id="_6"></span>

## Active sessions { #active-sessions }

Open **Active sessions** to check which devices are signed in. After confirmation, **Log out of other devices** ends sessions on the other devices; the current device stays signed in.

<span id="_7"></span>

## Installation { #installation }

The installed app appears on your home screen and opens in a separate window. Select **Install app** in your profile; sign-in is not required.

??? example "Example: “Install app” in the profile"

    Example with demo data. The image shows the Russian interface.

    <figure markdown="span">
    [![The lower part of the profile without signing in: the Install app row below the interface language block is highlighted, with legal document links under it.](../../media/app/app-install.en.png){ width="1280" height="720" loading=lazy }](../../media/app/app-install.en.png)
    </figure>

=== "Android and computer"

    In a browser that supports installation, select **Install app** in your profile. This item appears when the browser is ready to offer installation and opens the system dialog. If it is absent after you close the dialog, reload the page.

    Such a browser also shows the **Install the app** banner at the bottom of the screen. The close button or an answer in the system dialog hides the banner in this browser; the profile item stays. A browser knows only its own installations: if you installed the app from another browser, this one offers installation again.

=== "iPhone and iPad"

    Open the store in Safari: **Share → Add to Home Screen**. **Install app** in the profile shows these instructions. Safari cannot tell whether the app is installed, so the item stays after installation: open the app from your Home Screen.

=== "Telegram"

    The installation option is absent inside Telegram. Open the store link in an external browser and follow the instructions for your device.

The installation option is absent in an already installed app and in browsers without installation support.

## Where to send { #channels }

Connect Telegram, VK, and email under **Profile → Notifications → Where to send**. See [connecting channels, disabling messages, and managing mailings](customer-notifications.md#channels).

## Push notifications { #push }

Push notifications report order statuses on your device. See [enabling push and the restrictions on iPhone and iPad](customer-notifications.md#push).

!!! info "For store owners"
    App name and icon, support contacts, and profile information sections: [store settings](../crm/general-settings.md). Birthday gifts: [promotions](../crm/promo-codes.md#birthday) and [bonus rules](../crm/bonus-system.md). For Telegram sign-in, [connect a bot](../../getting-started/bot-setup.md). Address suggestions: [Integrations → Addresses](../crm/integrations.md#addresses).
