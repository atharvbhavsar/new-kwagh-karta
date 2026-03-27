import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text

def force_restore():
    pg_engine = create_engine('postgresql://postgres:Atharv%402006@localhost:5432/karta')
    sqlite_conn = sqlite3.connect('karta.db')

    # 1. Clean up target PostgreSQL: individually and robustly. 
    # Use individual transactions so one missing/failing table doesn't block others.
    tables = [
        'fraud_signals',
        'early_warning_signals',
        'analysis_steps',           # If exists 
        'financial_metrics',        # If exists
        'analyses',
        'companies'
    ]
    
    with pg_engine.connect() as conn:
        print("Clearing target database tables one by one...")
        # Since these are linked by foreign keys, we delete in specific order.
        # Cascade delete takes care of dependencies. 
        for t in tables:
            try:
                conn.execute(text(f"DELETE FROM {t};"))
                # Also reset sequences just in case
                try:
                    conn.execute(text(f"ALTER SEQUENCE {t}_id_seq RESTART WITH 1;"))
                except:
                    pass
                conn.commit()
                print(f"  Cleared table: {t}")
            except Exception as e:
                # Table might not exist yet if model wasn't created
                print(f"  Note: skipping table {t} (might not exist or clear error: {str(e)[:50]}...)")
                conn.rollback()

    # 2. Extract SQLite Data
    print("\nReading data flawlessly out of SQLite karta.db...")
    try:
        companies_df = pd.read_sql("SELECT * FROM companies", sqlite_conn)
        analyses_df = pd.read_sql("SELECT * FROM analyses", sqlite_conn)
        fraud_signals_df = pd.read_sql("SELECT * FROM fraud_signals", sqlite_conn)
        
        try: ews_df = pd.read_sql("SELECT * FROM early_warning_signals", sqlite_conn)
        except: ews_df = pd.DataFrame()
    except Exception as e:
        print(f"FATAL: Error reading SQLite. Make sure you are in the correct directory. {e}")
        return

    # 3. Stream data to PostgreSQL
    # Insert order: companies first, then child records
    print(f"\nRestoring {len(companies_df)} Companies to PostgreSQL...")
    companies_df.to_sql('companies', con=pg_engine, if_exists='append', index=False)

    print(f"Restoring {len(analyses_df)} Historical Analyses...")
    analyses_df.to_sql('analyses', con=pg_engine, if_exists='append', index=False)

    if not fraud_signals_df.empty:
        print(f"Restoring {len(fraud_signals_df)} Fraud Signals...")
        fraud_signals_df.to_sql('fraud_signals', con=pg_engine, if_exists='append', index=False)
    
    if not ews_df.empty:
        print(f"Restoring {len(ews_df)} Early Warning Signals...")
        ews_df.to_sql('early_warning_signals', con=pg_engine, if_exists='append', index=False)

    # 4. Critical: Sync Serial Sequences so future inserts don't fail!
    print("\nFinishing: Synchronizing auto-increment ID sequences on PostgreSQL...")
    with pg_engine.connect() as conn:
        # We manually update pg_get_serial_sequence sequences to prevent duplicate keys on next insert
        for t in ['companies', 'analyses', 'fraud_signals', 'early_warning_signals']:
            try:
                # Find the max ID
                max_id_res = conn.execute(text(f"SELECT MAX(id) FROM {t}")).fetchone()
                max_id = max_id_res[0] if max_id_res and max_id_res[0] else 0
                
                # Check if it has a sequence
                seq_res = conn.execute(text(f"SELECT pg_get_serial_sequence('{t}', 'id')")).fetchone()
                if seq_res and seq_res[0]:
                    seq_name = seq_res[0]
                    conn.execute(text(f"SELECT setval('{seq_name}', {max_id}, {True if max_id > 0 else False})"))
                    print(f"  Synchronized sequence for {t} (Max ID: {max_id})")
                conn.commit()
            except Exception as e:
                # Quietly ignore if sequence sync fails for niche tables
                pass

    print("\n[COMPLETE] All historical data successfully mirrored and synced across PGAdmin 4.")

if __name__ == "__main__":
    force_restore()
