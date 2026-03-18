import os
from sqlalchemy import create_engine, Column, Integer, String, Float, MetaData, Table, text
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./bi_dashboard.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String)
    price = Column(Float)

class Sales(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer)
    region = Column(String)
    quantity = Column(Integer)
    total_amount = Column(Float)
    sale_date = Column(String) # Stored as YYYY-MM-DD string for simplicity

def init_db():
    Base.metadata.create_all(bind=engine)
    
    # Insert some dummy data if empty
    db = SessionLocal()
    if db.query(Product).count() == 0:
        db.execute(text("""
            INSERT INTO products (name, category, price) VALUES
            ('Widget A', 'Electronics', 19.99),
            ('Widget B', 'Electronics', 29.99),
            ('Gadget X', 'Home', 49.99),
            ('Desk Chair', 'Office', 150.00),
            ('Notebook', 'Office', 5.99)
        """))
        db.execute(text("""
            INSERT INTO sales (product_id, region, quantity, total_amount, sale_date) VALUES
            (1, 'North', 10, 199.90, '2023-10-01'),
            (2, 'South', 5, 149.95, '2023-10-02'),
            (3, 'East', 2, 99.98, '2023-10-05'),
            (1, 'West', 20, 399.80, '2023-11-01'),
            (4, 'North', 1, 150.00, '2023-11-15'),
            (5, 'South', 100, 599.00, '2023-12-01'),
            (2, 'East', 15, 449.85, '2023-12-10')
        """))
        db.commit()
    db.close()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_schema_definition() -> str:
    metadata = MetaData()
    metadata.reflect(bind=engine)
    
    schema_lines = []
    for table_name in metadata.tables:
        table = metadata.tables[table_name]
        cols = []
        for col in table.columns:
            cols.append(f"{col.name} ({col.type})")
        schema_lines.append(f"Table '{table_name}' columns: " + ", ".join(cols))
    
    return "\n".join(schema_lines)
