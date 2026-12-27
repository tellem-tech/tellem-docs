---
description: "Prepare and send Tellem mailings, choose an audience, check available channels, and review the result."
---

<span id="_1"></span>

# Campaigns and mailings { #mailings }

Write to selected customers in Telegram, VK, or by email, now or at a scheduled time.

Where: **Marketing → Mailings**. On a phone, all commands are under **“Actions”**.

<span id="create-a-mailing"></span>

<span id="_4"></span>

## Create and send { #create-and-send }

Before you start, check [whom you can contact](#recipients): advertising requires the customer's separate consent.

1. Click **“Create”**.
2. Under **“Audience and goal”**, set the name, location (**“Point”**), and goal.
3. In **“Segments”**, select up to 20 groups: **“Standard”** ([RFM segments](analytics.md#rfm)) or **“Saved”** ([your segments](segments.md)).
4. Under **“Message”**, select a channel and enter the text. Check the [channel requirements](#email-behavior).
5. Check the preview, the recipient count, and the reasons under **“Excluded”**.
6. Under **“Schedule”**, set a date at least two minutes ahead and an **“Observation window”** of 7, 14, or 30 days. CRM calculates the [campaign result](#campaign-result) over this period.
7. Click **“Schedule campaign”**, check the audience and channel, and confirm.

Sending starts within a minute after the scheduled time. To send without waiting, select the campaign in the list, click **More → Send now**, and confirm.

You can edit or cancel a campaign only while its status is “Await”.

??? example "Example: create a campaign"

    Demo data: RFM segment selection, text, preview, and scheduling. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a campaign: name and RFM segment, goal, text, recipients and exclusion reasons, date, confirmation, and the scheduled status.](../../media/crm/campaign-creation.gif){ width="960" height="540" loading=lazy }](../../media/crm/campaign-creation.gif)
    </figure>

<span id="email"></span>

<span id="_5"></span>

### Text, image, and email { #email-behavior }

| Channel | Image | Formatting | Without text |
| --- | --- | --- | --- |
| Telegram | Arrives with the text | Markdown or HTML | You can send an image alone |
| VK | Does not arrive | Plain text and links only | Not sent |
| Email | Does not arrive | HTML; Markdown arrives without conversion | Not sent |

- Text: up to 4,000 characters, or 9,000 for the separate VK channel. Image: up to 10 MB.
- If you added an image, remove it before selecting the separate VK channel; otherwise the campaign cannot be saved.
- The first line of an email becomes its subject (up to 100 characters) and stays in the text. Tellem adds the layout and footer.
- For “Auto” and “All channels”, the **“Message appearance”** switch changes only the preview, not the sending channel.

<span id="_2"></span>

## Recipients and channels { #recipients }

Mailings go to customers who have mailings and at least one available channel enabled in their [profile](../app/customer-notifications.md#channels). When a channel is available:

- Telegram: the integration is enabled, and the customer has started the bot and has not blocked it;
- VK: the [store community is connected](vk.md), and the customer has linked VK ID and allowed messages;
- email: the address is verified, and email sending is available to the store.

**“Auto”** (“Automatic” in the mailing list and the confirmation) and **“All channels”** work the same way: the message goes to every available channel of the customer, who may receive it several times. To avoid this, select one channel. Mailings do not use push.

Who joins the audience:

- A customer from several selected segments counts once.
- In seven days, a customer can take part in only one campaign per location, whatever its channel. Canceled and “Failed” campaigns do not count.
- Standard segments cover purchases for all time. The analytics report period does not affect them.
- CRM selects participants at launch, so their number may differ from the one in the form.
- Changing the location clears saved segments of another location: check your selection again.

!!! warning "Advertising requires separate consent"
    The mailing switch covers informational messages. It does not replace separate prior consent for advertising. Sellers obtain consent and are responsible for message content; see [Legal documents](../../legal/index.md).

[Points expiry reminders](bonus-system.md#expiry) are configured separately and are unaffected by opting out of mailings.

<span id="list-and-statuses"></span>

<span id="_3"></span>

## Check sending { #results }

| Status | Meaning | What to do |
| --- | --- | --- |
| “Await” | Waiting for the scheduled time | You can edit, cancel, or send it now |
| “In progress” | Sending | Wait until it finishes |
| “Sent” | Every channel confirmed at least part of the send | [Assess the campaign](#campaign-result) |
| “Partially sent” | Some channels confirmed the send; others failed or have an unknown outcome | Check the channels in the “Sending” column and [assess the campaign](#campaign-result) |
| “Unknown result” | CRM could not confirm the send, but messages may have arrived | Do not create the same campaign: customers may have received the message. The “Repeat” command is unavailable |
| “Failed” | No channel confirmed the send | Check the [channel connections](#recipients) and click **“Repeat”** |
| “Canceled” | The campaign was canceled manually, or no available recipients remained at launch | Check the [recipient conditions](#recipients) and click **“Repeat”** |

**The date has passed, but the campaign is still “Await”.** Check whether its segment is archived: sending does not start with an archived segment. Open the campaign, replace the segment, and set a new date. CRM will not send it on its own the next day.

**“57 of 63” in the “Sending” column** means that CRM passed messages for 57 of the 63 campaign participants to this channel. It is not the number of delivered or read messages.

**“Repeat”** under **“More”** creates a new campaign with the same settings and message. CRM selects the audience again, and the same customers may receive the message once more.

## Assess a campaign { #campaign-result }

1. In the mailing list, select a “Sent” or “Partially sent” campaign and click **“Result”**.
2. Check the result label. While the observation window is open, the result is preliminary: CRM updates it once a day, and **“Refresh”** requests current figures right away.
3. When **“Final result”** appears, compare the campaign with a previous one by **“Share of buyers”** and **“Revenue per participant”**: they take audience size into account. The campaigns must have the same observation window.

???+ example "Example: assess a campaign result"

    Demo data: of 100 participants, 40 visited the store and 20 bought.
    The share of buyers is 20%, revenue from 25 orders is ₽37,500, and revenue per participant is ₽375.
    The recording shows the Russian interface.

    <figure markdown="span">
    [![Assess a campaign: sending by channel in the list, the result window with its final label, a 20% share of buyers, and revenue of 375 RUB per participant.](../../media/crm/crm-campaign-result.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-campaign-result.gif)
    </figure>

How CRM calculates the result:

- Revenue shows participants' purchases, not additional income from the mailing: customers might have bought without it.
- The window opens at the start of the sending day. A morning purchase before an afternoon mailing also counts.
- Only completed orders at the campaign's location count. Returns and order corrections change even the final result.
- Visitors are customers who signed in and opened a product or category. Some views may be missing from the statistics, and a purchase counts without a visit.
- The audience includes all campaign participants, even if delivery is not confirmed. Unsubscribing after launch does not reduce it.
- “—” means that there is no data, not zero. Older mailings may have no result.

<span id="customer-history"></span>

To see one customer's campaigns, open [their record](clients.md#campaigns). The [repeat-purchase guides](repeat-purchases/index.md) show how to choose an audience from a report.

<span id="create-with-ai"></span>

## AI assistance { #ai }

**“Write with AI”** appears in the campaign form when the [AI integration](integrations.md#ai) is enabled.

1. Select the campaign location and segments, then click **“Write with AI”**.
2. Select a goal or leave the field empty: AI chooses one from the segment conditions.
3. Add preferences if needed and click **“Generate”**.
4. Review the text and the **“Why this message”** explanation, then click **“Apply”**. Until then, the campaign goal and text do not change.

!!! warning "Check prices, terms, and promo codes"
    AI uses the catalog, active promotions and promo codes including the codes themselves, segment conditions, and the history of the location's past campaigns. Before sending, compare the proposed text with the data in CRM.

AI does not change the audience or location. The recipient list is not part of the request.
