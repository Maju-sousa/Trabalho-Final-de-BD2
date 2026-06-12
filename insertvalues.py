import csv
import os
import conexao

conn = conexao.conn

if conn:
    print("Conexão estabelecida")

cursor = conn.cursor()

# Caminho da pasta Stocks
csv_folder = 'C:/Users/julia/Downloads/archive/Stocks'
cont = 0
erros = 0

for filename in os.listdir(csv_folder):
    if filename.endswith('.txt') or filename.endswith('.csv'):
        filepath = os.path.join(csv_folder, filename)
        with open(filepath, 'r') as file:
            reader = csv.reader(file)
            try:
                next(reader)  # pula cabeçalho
            except StopIteration:
                continue  # arquivo vazio, pula para o próximo
            for row in reader:
                try:
                    cursor.execute("""
                        INSERT INTO stock_prices (date, open, high, low, close, volume, openint)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """, row)
                    cont += 1
                    if cont % 10000 == 0:
                        conn.commit()
                        print(f"{cont} registros inseridos...")
                except Exception as e:
                    erros += 1

conn.commit()
cursor.close()
conn.close()

print(f"Concluído! {cont} registros inseridos, {erros} erros.")