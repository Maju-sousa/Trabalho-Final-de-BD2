import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="stocks_db",   
    user="postgres",         
    password="julia123",    # minha senha
    port="5432"
)
