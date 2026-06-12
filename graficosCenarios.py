import conexao
import time
import matplotlib.pyplot as plt
import statistics

conn = conexao.conn
cursor = conn.cursor()

# -------------------------------------------------------
# Consultas para testar (sem índice vs com índice)
# -------------------------------------------------------

consultas = [
    {
        "nome": "Filtro por data",
        "sql": "SELECT * FROM stock_prices WHERE date = '2000-01-03';"
    },
    {
        "nome": "Filtro por preço de fechamento",
        "sql": "SELECT * FROM stock_prices WHERE close > 100 AND close < 200;"
    },
    {
        "nome": "Ordenação por volume",
        "sql": "SELECT * FROM stock_prices ORDER BY volume DESC LIMIT 100;"
    },
    {
        "nome": "Intervalo de datas",
        "sql": "SELECT * FROM stock_prices WHERE date BETWEEN '2000-01-01' AND '2000-12-31';"
    },
]

NUM_EXECUCOES = 10

resultados = {}

for consulta in consultas:
    tempos = []
    for i in range(NUM_EXECUCOES):
        inicio = time.time()
        cursor.execute(consulta["sql"])
        cursor.fetchall()
        fim = time.time()
        tempos.append((fim - inicio) * 1000)  # em ms
    resultados[consulta["nome"]] = tempos
    print(f'{consulta["nome"]}: média = {statistics.mean(tempos):.3f} ms')

cursor.close()
conn.close()


# Gráfico

plt.style.use('ggplot')

execucoes = list(range(1, NUM_EXECUCOES + 1))

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()

for i, (nome, tempos) in enumerate(resultados.items()):
    axes[i].plot(execucoes, tempos, marker='o', color='steelblue', linestyle='-')
    axes[i].set_title(nome, fontsize=11)
    axes[i].set_xlabel('Execução')
    axes[i].set_ylabel('Tempo (ms)')
    axes[i].grid(True, linestyle='--', alpha=0.6)
    media = statistics.mean(tempos)
    axes[i].axhline(y=media, color='red', linestyle='--', label=f'Média: {media:.2f} ms')
    axes[i].legend()

plt.suptitle('Desempenho das Consultas - Stock Prices', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('resultados_consultas.png', dpi=300)
plt.show()
print("Gráfico salvo como: resultados_consultas.png")
