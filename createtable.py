import conexao

conn = conexao.conn
cursor = conn.cursor()

create_table_query = '''
CREATE TABLE stock_prices (
    id        SERIAL PRIMARY KEY,
    date      DATE,
    open      DECIMAL(20, 6),
    high      DECIMAL(20, 6),
    low       DECIMAL(20, 6),
    close     DECIMAL(20, 6),
    volume    BIGINT,
    openint   INTEGER
);
'''

cursor.execute(create_table_query)
conn.commit()

cursor.close()
conn.close()

print("Tabela 'stock_prices' criada com sucesso!")
