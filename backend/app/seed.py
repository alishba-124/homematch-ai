"""Create tables and populate the database with demo listings.

Usage:
    python -m app.seed          # seed only if the properties table is empty
    python -m app.seed --reset  # drop + recreate tables, then reseed
"""

import argparse
import logging

from .database import Base, SessionLocal, engine
from .models import Property
from .seed_data import get_seed_properties

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("homematch.seed")


def seed(reset: bool = False) -> None:
    if reset:
        logger.info("Dropping existing tables...")
        Base.metadata.drop_all(bind=engine)

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        if db.query(Property).count() > 0 and not reset:
            logger.info("Properties table already populated, skipping seed.")
            return

        rows = get_seed_properties()
        db.bulk_insert_mappings(Property, rows)
        db.commit()
        logger.info("Seeded %d properties.", len(rows))
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reset", action="store_true", help="drop and recreate tables first")
    args = parser.parse_args()
    seed(reset=args.reset)
