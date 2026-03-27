import os
from sqlalchemy import create_engine, text
import hashlib

def grant_admin():
    # Utilizing SQLAlchemy Core for safe parameterization
    engine = create_engine("postgresql://postgres:Atharv%402006@localhost:5432/karta")
    hashed = hashlib.sha256('admin123'.encode()).hexdigest()
    
    with engine.begin() as conn:
        # Check if the user tried to organically register sys_admin
        res = conn.execute(text("SELECT id FROM users WHERE email='sys_admin@nbfc.com'")).fetchone()
        
        if res:
            # Force-approve the pending user 
            conn.execute(
                text("UPDATE users SET status='approved', role='admin', hashed_password=:hash, employee_id='SYS_ADMIN' WHERE email='sys_admin@nbfc.com'"),
                {"hash": hashed}
            )
            print("Identified pending sys_admin@nbfc.com request and forcefully granted root credentials.")
        else:
            # Inject root user directly
            conn.execute(
                text("INSERT INTO users (full_name, email, role, status, hashed_password, employee_id) VALUES ('System Admin', 'sys_admin@nbfc.com', 'admin', 'approved', :hash, 'SYS_ADMIN')"),
                {"hash": hashed}
            )
            print("Root sys_admin@nbfc.com account initialized.")

if __name__ == "__main__":
    grant_admin()
