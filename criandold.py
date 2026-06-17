import conexao

conn = conexao.conn

indice_commands = [
    # Índice B-Tree para 'date'
    "CREATE INDEX IF NOT EXISTS idx_date_btree ON stock_prices USING btree(date);",

    # Índice B-Tree para 'close'
    "CREATE INDEX IF NOT EXISTS idx_close_btree ON stock_prices USING btree(close);",

    # Índice B-Tree para 'volume'
    "CREATE INDEX IF NOT EXISTS idx_volume_btree ON stock_prices USING btree(volume);",

    # Índice B-Tree para 'open'
    "CREATE INDEX IF NOT EXISTS idx_open_btree ON stock_prices USING btree(open);",

    # Índice BRIN para 'date' (bom para dados ordenados cronologicamente)
    "CREATE INDEX IF NOT EXISTS idx_date_brin ON stock_prices USING brin(date);",

    # Índice composto B-Tree para 'date' e 'close'
    "CREATE INDEX IF NOT EXISTS idx_date_close_btree ON stock_prices USING btree(date, close);",
]

try:
    # 1. Primeiro bloco: Criação dos índices dentro da transação normal
    with conn:
        with conn.cursor() as cursor:
            for command in indice_commands:
                print(f"Executando: {command}")
                cursor.execute(command)
            print("Todos os índices criados com sucesso!")

    # 2. Segundo bloco: Fora da transação anterior, isolamos o ANALYZE com autocommit
    print("Atualizando estatísticas do otimizador (ANALYZE)...")
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute("ANALYZE stock_prices;")
    print("Estatísticas atualizadas com sucesso!")

except Exception as e:
    print(f"Erro ao criar índices: {e}")
finally:
    conn.close()
