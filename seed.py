"""Render deploy seed script.
Run from project root: python seed.py
"""
import asyncio
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))


async def main():
    import subprocess

    print("Running Alembic migrations...")
    result = subprocess.run(
        ["python", "-m", "alembic", "upgrade", "head"],
        cwd=os.path.join(os.path.dirname(__file__), "backend"),
    )
    if result.returncode != 0:
        print("Alembic migration failed!")
        sys.exit(1)
    print("Migrations complete.")

    print("Seeding database...")
    from app.seed import seed_database
    await seed_database()


if __name__ == "__main__":
    asyncio.run(main())
