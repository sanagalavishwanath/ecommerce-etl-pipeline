from utils.helper import get_timestamp, save_json
import os
from config.config import PROCESSED_FOLDER


def transform_product(product):
    price = product["price"]
    rating = product["rating"]["rate"]
    reviews = product["rating"]["count"]

    high_rating = is_high_rating(rating)
    popular_product = is_popular(reviews)

    transformed_product = {
        "product_id": product["id"],
        "title": product["title"],
        "category": product["category"],
        "price": price,
        "rating": rating,
        "reviews": reviews,
        "price_category": classify_price(price),
        "high_rating": high_rating,
        "popular_product": popular_product,
        "recommended_product": is_recommended_product(high_rating, popular_product),
        "discount_eligible": is_discount_eligible(price, rating),
        "processed_at": get_timestamp()
    }

    return transformed_product


def classify_price(price):
    if price < 50:
        return "Budget"
    elif 50 <= price <= 150:
        return "Standard"
    else:
        return "Premium"


def is_high_rating(rating):
    if rating >= 4.2:
        return True
    else:
        return False


def is_popular(reviews):
    if reviews >= 100:
        return True
    else:
        return False


def is_recommended_product(high_rating, popular_product):
    if high_rating and popular_product:
        return True
    else:
        return False


def is_discount_eligible(price, rating):
    if price < 100 and rating > 4.5:
        return True
    else:
        return False
    
def save_processed_data(data):
    timestamp = get_timestamp()
    filename = os.path.join(
        PROCESSED_FOLDER,
        f"processed_{timestamp}.json"
    )
    save_json(data, filename)


def transform_data(data):
    transformed_data=[]
    
    for product in data:
        transformed_product=transform_product(product)
        transformed_data.append(transformed_product)
    
    save_processed_data(transformed_data)
    return transformed_data