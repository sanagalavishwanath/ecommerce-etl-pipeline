from database.connection import get_connection
from utils.logger import setup_logger

logger=setup_logger()

def load_data(data):
    connection_db=None
    cursor=None
    
    try:
        connection_db=get_connection()
        cursor=connection_db.cursor()

        for product in data:
            cursor.execute(
                """
                INSERT INTO products
                (
                    product_id,
                    title,
                    category,
                    price,
                    rating,
                    reviews,
                    price_category,
                    high_rating,
                    popular_product,
                    recommended_product,
                    discount_eligible,
                    processed_at
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    product["product_id"],
                    product["title"],
                    product["category"],
                    product["price"],
                    product["rating"],
                    product["reviews"],
                    product["price_category"],
                    product["high_rating"],
                    product["popular_product"],
                    product["recommended_product"],
                    product["discount_eligible"],
                    product["processed_at"]
                )
            )

        connection_db.commit()

        logger.info(f"Data loaded: {len(data)} products")

    except Exception as e:
        if connection_db:
            connection_db.rollback()
        print(f"error:{e}")

    finally:
         if cursor:
              cursor.close()


         if connection_db:
              connection_db.close()

         logger.info("database connection succesful")

