---
description: "Connect a VK community to Tellem: access key, messaging permission, notifications, and mailings."
---

<span id="vk-connect-a-community"></span>

# VK: connect a community { #vk }

Your store's community sends order status messages and mailings to customers in their VK private messages.

Open **Integrations → VK** as the CRM owner or a full administrator. The screenshots below show the Russian interface.

<span id="1-prepare-the-community"></span>

<span id="1"></span>

## 1. Prepare the community { #prepare-community }

If you do not have a community, create one first. Then open VK in a browser, signed in as a community administrator.

1. In the community, select **Manage → Messages**.
2. Enable **Community messages** and save the change.
3. Go to **Manage → Advanced → API usage → Access keys**. The location of **API usage** in the VK menu may differ.

    <figure markdown="span">
    [![API settings of a VK community: the “Ключи доступа” (Access keys) tab is open and the “Создать ключ” (Create key) button is highlighted.](../../media/vk-setup/vk-access-keys.png){ width="1280" height="720" loading=lazy }](../../media/vk-setup/vk-access-keys.png)
    </figure>

4. Click **Create key**. Select only **Allow the application to access community messages**, then click **Create**. Complete any confirmation requested by VK.

    <figure markdown="span">
    [![Permissions of a new VK key: of the seven permissions, only “Разрешить приложению доступ к сообщениям сообщества” (access to community messages) is selected.](../../media/vk-setup/vk-key-permissions.png){ width="1280" height="720" loading=lazy }](../../media/vk-setup/vk-key-permissions.png)
    </figure>

5. Return to the key list, click **Show**, and copy the entire new key.

!!! warning "Keep the key secret"
    Paste it only into CRM. Do not send it to customers or publish it in screenshots.

<span id="2-connect-it-in-crm"></span>

<span id="2-crm"></span>

## 2. Connect it in CRM { #connect-crm }

1. In **Integrations → VK**, enable the switch beside **VK community**.
2. Paste the key into **Community access key** and leave the field. Settings save by themselves; there is no **Save** button.

    <figure markdown="span">
    [![The “Интеграция VK” (VK integration) screen before a connection: the “Сообщество VK” switch is on, the empty “Ключ доступа сообщества” field is highlighted, and the “Проверить подключение” button is inactive.](../../media/crm/crm-vk-connect.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-vk-connect.png)
    </figure>

3. Wait for **Connected: …** and check the community name.

**Check connection** repeats the check and does not send messages to customers.

!!! warning "Do not change the community unless you need to"
    If you paste a key from another community, VK messages stop for all customers until each of them allows messages again. A new key from the same community keeps their permissions.

The key is used only for messages. VK ID sign-in is configured separately.

<span id="3-enable-customer-notifications"></span>

<span id="3"></span>

## 3. Enable customer notifications { #customer-notifications }

The key lets the store send messages, but each customer must allow messages from the community themselves. After signing in with VK ID or linking VK, the application offers **VK notifications**, and the customer gives permission in that window. Share the [connection guide with screenshots](../app/customer-notifications.md#vk). Customers do not need to follow the community's news.

To receive [mailings](mass-mailings.md) too, a customer must have the **Mailings** switch enabled.

Staff can also receive messages in VK: [choose this channel in notifications](crm-notifications.md#seller-recipients).

<span id="if-the-connection-fails"></span>

<span id="_1"></span>

## If the connection fails { #connection-errors }

If CRM does not accept the key, it shows the reason. A new key from the same community with the **Community messages** permission usually helps.

| What you see | What to do |
|---|---|
| The customer does not see the prompt | Check the connection in CRM and whether VK is linked to their store account; the prompt appears after linking or signing in again |
| The customer receives no messages | Check message permission in VK and whether VK notifications are enabled in the app profile; for mailings, also check that the customer has not opted out |
