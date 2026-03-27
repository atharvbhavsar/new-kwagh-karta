import os
from dotenv import load_dotenv
load_dotenv()

from database import engine as pg_engine, SessionLocal as PGSession
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.analysis import Analysis
from models.company import Company
from models.fraud import FraudSignal

sqlite_engine = create_engine("sqlite:///./karta.db")
SQLiteSession = sessionmaker(bind=sqlite_engine)

def migrate():
    sqlite_db = SQLiteSession()
    pg_db = PGSession()
    
    # We use session.merge to keep exact primary keys and overwrite exact state.
    
    # 1. Migrate Companies
    companies = sqlite_db.query(Company).all()
    print(f"Migrating {len(companies)} companies...")
    for c in companies:
        # Merge detaches it from sqlite session and attaches to PG
        pg_db.merge(c)
    
    # 2. Migrate Analyses
    analyses = sqlite_db.query(Analysis).all()
    print(f"Migrating {len(analyses)} analysis historical records...")
    for a in analyses:
        pg_db.merge(a)
        
    # 3. Migrate Fraud Signals
    signals = sqlite_db.query(FraudSignal).all()
    print(f"Migrating {len(signals)} fraud signals...")
    for s in signals:
        pg_db.merge(s)
        
    pg_db.commit()
    
    sqlite_db.close()
    pg_db.close()
    print("All legacy SQLite data has been perfectly mirrored into PostgreSQL.")

if __name__ == "__main__":
    migrate()
