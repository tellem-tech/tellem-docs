---
description: "Sign up for Tellem, pay for and renew your subscription, sign in to the CRM, and complete the welcome wizard."
---

<span id="_1"></span>

# Sign-up, sign-in, and subscription { #connection-and-first-sign-in }

Sign up, pay for a subscription, and sign in to the CRM. Then follow the [store launch checklist](../modules/crm/getting-started.md).

<span id="_2"></span>

## Personal account { #personal-account }

1. Open [tellem.tech/lk](https://tellem.tech/lk) and sign in with VK ID or Yandex. To register by email, click **Don't have an account? Sign up**, fill in the form, and enter the code from the email.
2. Under **Subscriptions**, click **Add subscription** and choose a plan.
3. Choose a **Store address** in Latin letters. For example, `myshop` gives you `myshop.tellem.store`. It becomes part of your store's links and QR codes, and you cannot change it yourself later.
4. Click **Continue**, then the payment button. Pay for the subscription in the new tab.
5. Return to your personal account and click **Refresh status** until **Open CRM** and **Open store** appear on the card. The card does not update by itself.

If you closed the tab before paying, do not create a second subscription: click the payment button on the card marked **Awaiting payment**.

<span id="crm"></span>

## Signing in to the CRM { #signing-in-to-the-crm }

1. Click **Open CRM** in your personal account, or open `https://<store address>.tellem.store/crm`.
2. Enter your CRM **Username** and **Password** and click **Log in**.

!!! note "Your personal account password does not work here"
    The CRM needs a separate username and password. The password from the registration email opens only your personal account. If you have no CRM access or have lost your password, contact [Tellem support](https://t.me/tellem_tech_bot): the CRM has no password recovery button.

To change your password, open **the user menu in the header → Profile → Password**, enter the new password and confirmation, and click **Save**. To add employees, contact support.

<span id="_3"></span>

## Welcome configuration wizard { #welcome-configuration-wizard }

On your first sign-in, answer the wizard's questions and click **Finish**. Until it is finished, the wizard opens on every CRM page load for every employee.

Choose the business type carefully: once finished, the wizard does not open again. If you chose the wrong type, contact [Tellem support](https://t.me/tellem_tech_bot). The type affects:

- store addresses: with **Online shop**, the app does not show them;
- the [Telegram bot's button label](bot-setup.md#2-write-a-welcome-message).

The other answers do not configure the store.

???+ example "Example: welcome configuration wizard"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![The four steps of the welcome configuration wizard: the restaurant or café business type, features, number of seats and payment methods; after Finish the home page opens.](../media/crm/crm-welcome-wizard.en.gif){ width="960" height="540" loading=lazy }](../media/crm/crm-welcome-wizard.en.gif)
    </figure>

Next: [store launch checklist](../modules/crm/getting-started.md).

## Renew your subscription { #renewal }

1. Open your [personal account](https://tellem.tech/lk). From the CRM, choose **the user menu in the header → Personal account**.
2. On the store's card, click **Renew**. If the subscription has already expired, the button is called **Resume**.
3. Click the payment button that appears and pay in the new tab.
4. Return to your personal account and click **Refresh status**.

A few days before the subscription ends, you get a reminder by email, and also on Telegram if it is linked in your personal account.

!!! warning "Without payment, the store does not accept orders"
    Once the subscription has expired, customers cannot place new orders. The CRM still opens, and you can process existing orders. A red **Limited access** button appears in the CRM header; on a phone, only a warning sign is shown. Click it to read the reason and open your personal account. After payment, ordering resumes automatically, usually within a few minutes.
