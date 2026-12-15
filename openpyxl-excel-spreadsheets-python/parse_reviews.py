from datetime import datetime

from openpyxl import load_workbook

from classes import Product, Review
from mapping import (
    PRODUCT_CATEGORY,
    PRODUCT_ID,
    PRODUCT_PARENT,
    PRODUCT_TITLE,
    REVIEW_BODY,
    REVIEW_CUSTOMER,
    REVIEW_DATE,
    REVIEW_HEADLINE,
    REVIEW_ID,
    REVIEW_STARS,
)

# Using the read_only method since you're not gonna be editing the spreadsheet
workbook = load_workbook(filename="reviews-sample.xlsx", read_only=True)
sheet = workbook.active

products = []
reviews = []

# Using the values_only because you just want to return the cell value
for row in sheet.iter_rows(min_row=2, values_only=True):
    product = Product(
        id=row[PRODUCT_ID],
        parent=row[PRODUCT_PARENT],
        title=row[PRODUCT_TITLE],
        category=row[PRODUCT_CATEGORY],
    )
    products.append(product)

    # You need to parse the date from the spreadsheet into a datetime format
    spread_date = row[REVIEW_DATE]
    parsed_date = datetime.strptime(spread_date, "%Y-%m-%d")

    review = Review(
        id=row[REVIEW_ID],
        customer_id=row[REVIEW_CUSTOMER],
        stars=row[REVIEW_STARS],
        headline=row[REVIEW_HEADLINE],
        body=row[REVIEW_BODY],
        date=parsed_date,
    )
    reviews.append(review)

print(products[0])
print(reviews[0])
