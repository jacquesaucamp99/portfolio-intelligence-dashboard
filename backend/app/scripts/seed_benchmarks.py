# This script is used to seed the benchmarks table in the database with default benchmark data.
# It defines a list of default benchmarks and a seed function that checks if each benchmark already exists
# in the database before adding it. If a benchmark does not exist, it is added to the session and committed to the database.
# Run it by executing `python seed_benchmarks.py` from the command line. 
# Make sure to have the database set up and the necessary environment variables configured before running the script.

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.benchmark import Benchmark

# List of default benchmarks to be seeded into the database. Each benchmark has a code, name, and description.
DEFAULT_BENCHMARKS = [
    {
        "code": "SPY",
        "name": "SPDR S&P 500 ETF Trust",
        "description": "S&P 500 benchmark proxy",
    },
    {
        "code": "VT",
        "name": "Vanguard Total World Stock ETF",
        "description": "Global equity benchmark proxy",
    },
    {
        "code": "URTH",
        "name": "iShares MSCI World ETF",
        "description": "MSCI World benchmark proxy",
    },
]

# The seed function iterates through the list of default benchmarks and checks if each benchmark already exists 
# in the database by querying for its code.
def seed():
    with SessionLocal() as session:
        for item in DEFAULT_BENCHMARKS:
            existing = session.execute(
                select(Benchmark).where(Benchmark.code == item["code"])
            ).scalar_one_or_none()

            if not existing:
                session.add(Benchmark(**item))

        session.commit()


if __name__ == "__main__":
    seed()
    print("Benchmarks seeded successfully.")