---
description: "Import products and categories into Tellem from CSV and YML: example file, column mapping, prices, and limitations."
---

<span id="import"></span>

<span id="_1"></span>

# Catalog import { #catalog-import }

Upload products or categories from a CSV table or a **Yandex Market** export (YML).

Where: **Catalog → Import**.

If iiko is connected, data from a file cannot be saved: [add the menu from iiko](iiko.md#import-products).

!!! warning "Import only adds records"
    Uploading the same file again creates copies of the products, and from YML also of the categories. CRM finds categories from CSV by name. To update prices or names, [change the products in the catalog](products-and-categories.md#change-or-remove-products).

    Start with a file of a few rows. Delete the test products and categories before you upload the whole catalog.

## Prepare the file { #format }

**CSV table** ([example file](#csv-example)):

- Excel and JSON files are not supported. Save an Excel table as “CSV UTF-8”: with another encoding, Russian letters turn into unreadable characters.
- The first row must contain headers without repeats. The name and price columns are required; for categories, only the name. The delimiter is a comma, semicolon, tab, or “|”.
- A product gets its name, price, cost price, article code, description, category, and up to 6 photos by link; a category gets its name and image.
- Write a nested category with “>”: `Drinks > Coffee`. CRM creates the missing categories and finds the existing ones by name, in any letter case.

A **YML export** carries over nested categories, article codes, descriptions, photos, weight, and dimensions. A price is required, and the cost price is set equal to it.

**Prices**:

- Enter a number without “руб.” or “₽”: `1 234,50`. Separate the decimal part with a dot or comma and thousands with a space: CRM reads `1,000` and `1.000` as 1, not as one thousand. Ruble prices can have no more than two decimal places.
- The currency of the file must match the store currency: import does not convert amounts at an exchange rate.
- CRM skips a row with an empty, negative, or invalid price. Enter `0` for a free product.

## Upload the catalog { #upload }

1. Under “Loading data”, choose the file type and upload the file. “Download an example” gives you a sample file for products. For CSV, set “Entity type” to “Product” or “Category”: one import loads one of them.
2. For CSV, under “Import configuration”, match CRM fields to file columns. Fields with an asterisk are required; you can skip the others. If all products have one price, choose “Same value for every row”.
3. If rows with the same name in one category are variants of one product, enable “Combine rows with the same product name” and choose the columns that differ, such as weight or size. A “Цвет” (color) column does not work here: [set up the color selector](product-colors.md) after the import.
4. Under “Review before saving”, correct the entries and check the photos. The sale price column shows the price. The catalog does not change until you save.
5. When the photos have loaded, click “Save to catalog”. CRM shows a success message, and the products appear in **Catalog → Products**.

If the review step shows errors, those rows will not be loaded. CRM names the row, the column, and the reason, for up to 20 errors. Correct the file and upload it again before saving.

???+ example "Example: importing two products from CSV"

    Example with demo data. The recording shows the Russian interface.

    <figure markdown="span">
    [![Importing products from CSV: CSV and Product are selected and catalog-products.csv is uploaded; in the import settings the name, sale price and category take the Name, Price and Category columns; the list of products to be added shows the Drinks category and prices of 250 RUB and 490 RUB; saving shows a success message, and the catalog lists the green tea and the ground coffee first.](../../media/crm/crm-catalog-import.gif){ width="960" height="540" loading=lazy }](../../media/crm/crm-catalog-import.gif)
    </figure>

## After the import { #after-import }

- [Set the stock](inventory.md#by-store): the quantity is 0 in every store. If “Assortment with zero quantity” is on in **Settings → General**, customers see the new products at once, marked “Out of stock”.
- [Assign a category](products-and-categories.md#categories) to uncategorized products: they are not visible in the catalog, but the app search finds them. Categories named in CSV that did not exist in CRM are created automatically.
- After a CSV import, [enter the weight](products-and-categories.md#delivery-weight) if a carrier delivers your orders.

## CSV example { #csv-example }

[Download an example with two products](../../examples/catalog-products.csv). The product names and prices are examples for a store using RUB; replace them before uploading your own catalog.

During configuration, choose the **Name**, **Price**, and **Category** columns as in the screenshot. Leave product merging disabled.

<figure markdown="span">
[![Example CSV mapping: product name from the name column, selling price from the price column, category from the category column; remaining fields are skipped.](../../media/crm/crm-import-mapping.png){ width="1280" height="720" loading=lazy }](../../media/crm/crm-import-mapping.png)
<figcaption>Mapping the example file's three columns to CRM fields. The screenshot shows the Russian interface and the Russian CSV example.</figcaption>
</figure>

Before saving, check the result: **Green tea** priced at 250.00 and **Ground coffee** priced at 490.00 in **Drinks**.
