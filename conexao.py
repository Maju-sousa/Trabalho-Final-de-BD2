import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="stocks_db",   # nome do banco
    user="postgres",         # seu usuário
    password="julia123",    # minha senha do PostgreSQL
    port="5432"
)
