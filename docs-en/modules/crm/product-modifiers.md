---
description: "Add gift wrap to a product for an extra charge and check the customer's selection in the app."
---

# Add a modifier to a product { #product-modifiers }

A modifier is an extra that customers choose when they order a product: for example, gift wrap for a candle for 150 RUB or oat milk for coffee.

!!! warning "If you use iiko"
    Your own modifiers work only without iiko. After you connect iiko, customers no longer see them, and [extras](iiko.md#sizes-and-extras) come from the menu.

## Add gift wrap in CRM { #add-option }

1. Open **Catalog → Products**, select a product, and click **Edit**.
2. On the **Modifiers** tab, click **Create modifier**. If the tab is missing, return to the list and turn on **Group variative products**.
3. Enter “Gift wrap” in **Storefront name** and `150` in **Extra price per unit**. For a free option, enter `0`. To add a picture, click **Upload photo**. Keep **Available for selection** checked.
4. Leave **Selection rules** unchanged: customers can order the candle on its own or add one gift wrap.
5. Click **Save** in the modifier window, then click **Save** at the bottom of the product editor. Without the second save, customers do not get the modifier.

???+ example "Create and save the gift wrap option"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![An administrator creates a Gift wrap modifier priced at 150 RUB in the candle's product card and saves the product.](../../media/crm/local-product-modifier.gif){ width="960" height="540" loading=lazy }](../../media/crm/local-product-modifier.gif)
    </figure>

To change the price or photo, click the modifier’s name on its card. If a product has several variants, the modifier applies to all of them.

## Group options together { #modifier-groups }

Use a group when customers choose between several options: for example, a kraft paper bag or a gift box in the “Packaging” group. A single option works without a group.

1. On the **Modifiers** tab, expand **Modifier groups** and click **Create group**. On a narrow screen, open **Actions** within the groups section.
2. Enter “Packaging” as the group name. Keep **Minimum quantity** at `0` and **Maximum quantity** at `1`: customers can skip packaging or choose one. To make the choice required, set the group minimum to `1`. Click **Save**.
3. Open or create the “Kraft paper bag” modifier. Select “Packaging” in **Modifier group** and save. Add “Gift box” the same way. Keep the minimum of the options themselves at `0`; otherwise the option becomes required.
4. Click **Save** at the bottom of the product editor.

??? example "Create a group and assign an option to it"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![An administrator creates the Packaging group, assigns the kraft paper bag and the gift box to it, and saves the product.](../../media/crm/product-modifier-group.gif){ width="960" height="540" loading=lazy }](../../media/crm/product-modifier-group.gif)
    </figure>

## Check the result in the customer app { #storefront }

Open the candle in the app. It starts at 900 RUB. Under **Product options**, select **Gift wrap**. The price changes to 1,050 RUB. Tap **Buy** to open the cart. Gift wrap appears under the candle’s name, and the price includes the extra charge.

??? example "Choose gift wrap in the app"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![A customer selects gift wrap for 150 RUB, taps Buy, and sees the wrapped candle priced at 1,050 RUB in the cart.](../../media/app/local-product-modifier.gif){ width="960" height="540" loading=lazy }](../../media/app/local-product-modifier.gif)
    </figure>
