---
description: "Use Tellem marks and invitation links for ads and partners, associate customers, and compare purchases."
---

<span id="_1"></span>

# Tags and invitation links { #tags-and-invitation-links }

Create separate links for advertising or partners to compare the customers they bring.

Where: **Marketing → Marks** to create tags and **Analytics → Sources** for statistics.

<span id="_2"></span>

## Create a tag { #create-a-tag }

1. Select “Mark” above the table and click “Create”.
2. Enter a name and type. The code and UTM fields accept only Latin letters, digits, and hyphens:
    - “Custom”: your own unique code, up to 30 characters;
    - “UTM”: “Source”, “Medium”, and “Campaign”, up to 20 characters each. The combination of the three values must not repeat. UTM parameters are standard link fields that identify the source and campaign.
3. Choose a group if needed and click “OK”.

A group combines tags in statistics and has no link of its own. For example, create a “Bloggers (October)” group and a tag for each blogger. Give tags different names: tags with the same name merge into one on the charts.

!!! warning "Do not delete a tag after a campaign"
    Deleting a tag also removes the data about the customers it brought; this data cannot be restored. To take a tag out of the general statistics list, move it to a separate group. Deleting a group does not delete its tags.

???+ example "Example: a UTM mark"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Creating a UTM mark: Mark, then Create, the UTM format, the name, source, traffic type and campaign name, the group, OK; then Copy link and the invite link in the mark's card.](../../media/crm/crm-utm-mark.en.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-utm-mark.en.gif)
    </figure>

<span id="_3"></span>

## Get the link { #get-the-link }

Click “Copy link” in the list or use “Invite link” in the record:

| Type | Link format |
| --- | --- |
| Custom | `<application address>/?start=<code>` |
| UTM | `<application address>/?start=<source>_<medium>_<campaign>` |

For Telegram, use the same value after `start=`:

- `https://t.me/<bot>/app?startapp=m-<value>` opens a Mini App with the short name `app`; [configure the Mini App](../../getting-started/bot-setup.md#4-mini-app) first. The tag is assigned when the buyer signs in.
- `https://t.me/<bot>?start=<value>` opens the chat; the tag is assigned only to a new bot user.

In a browser, you can also use `utm_source`, `utm_medium`, and `utm_campaign`; they count toward a UTM tag with matching values.

<span id="_4"></span>

## Check statistics { #statistics }

In **Analytics → Sources**, select a group and period. If no group is selected, only ungrouped tags are shown. The period refers to the time when the tag was assigned, rather than when the customer registered; day boundaries follow your time zone.

### Mark effectiveness { #effectiveness }

The **Mark effectiveness** table compares purchases by each customer's very first tag. Customers who purchased earlier appear separately, under “Purchased before mark”. “No purchases before mark” can include customers who registered long ago.

A customer counts toward a metric once the full 30 or 60 days have passed, so evaluate a recent campaign later. While fewer than 30 customers are included, counts appear instead of percentages: for example, “10 / 20” means that 10 of 20 purchased.

Completed orders from all locations count; revenue follows the [general analytics rules](analytics.md#filters-and-calculations). To see what each column means, click “?” next to the table title.

### Tag links in charts { #tag-links }

The charts below the table are labeled “registrations” and “check-ins”, but they count all customers who signed in through the link, including existing ones. One customer can appear under several tags, so the numbers differ from the table.

Clicks and advertising costs are not shown here. A tag does not prove that the link caused a purchase.
