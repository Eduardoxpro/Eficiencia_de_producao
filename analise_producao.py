# Análise de Eficiência de Produção - Eduardo Rodrigues dos Santos
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração dos gráficos
plt.rcParams['figure.figsize'] = (12, 7)
sns.set_style("whitegrid")

# 1. Ler os dados
df = pd.read_csv("dados_producao_30dias.csv")

# 2. Cálculos principais
# OEE médio da planta
oee_geral = df["OEE"].mean().round(2)

# Produtividade por turno (peças boas por hora)
df["Pecas_por_hora"] = (df["Pecas_Boas"] / (df["Tempo_Ligada_min"] / 60)).round(1)

prod_turno = df.groupby("Turno")["Pecas_por_hora"].mean().round(0)
melhor_turno = prod_turno.idxmax()
diferença = ((prod_turno[melhor_turno] / prod_turno.min()) - 1) * 100

# Gargalo por máquina
oee_maquina = df.groupby("Maquina")["OEE"].mean().sort_values()
pior_maquina = oee_maquina.index[0]

# Motivo de parada mais comum
paradas = df[df["Parada_min"] > 0]
motivo_principal = paradas["Motivo_Parada"].value_counts().index[0]

# 3. Exibir resultados no terminal
print("="*60)
print(f"OEE médio da linha: {oee_geral}%")
print(f"Melhor turno: {melhor_turno} → {prod_turno[melhor_turno]} peças/hora (+{diferença:.0f}% do pior)")
print(f"Pior máquina (gargalo): {pior_maquina} → OEE {oee_maquina.iloc[0]:.1f}%")
print(f"Motivo de parada mais comum: {motivo_principal}")
print("="*60)

# 4. Gráficos profissionais
# Gráfico 1 – OEE por máquina
plt.figure()
sns.barplot(x=oee_maquina.values, y=oee_maquina.index, palette="Reds_d")
plt.title("OEE por Máquina (média 30 dias)", fontsize=16)
plt.xlabel("OEE (%)")
plt.axvline(oee_geral, color="black", linestyle="--", label=f"Média geral: {oee_geral}%")
plt.legend()
plt.tight_layout()
plt.savefig("oee_por_maquina.png", dpi=300, bbox_inches='tight')
plt.show()

# Gráfico 2 – Produtividade por turno
plt.figure()
sns.barplot(x=prod_turno.index, y=prod_turno.values, palette="Blues_d")
plt.title("Produtividade Média por Turno (peças boas/hora)", fontsize=16)
plt.ylabel("Peças por hora")
plt.tight_layout()
plt.savefig("produtividade_por_turno.png", dpi=300, bbox_inches='tight')
plt.show()

# 5. Exportar Excel com tudo
df.to_excel("Dashboard_Eficiência_Produção.xlsx", index=False)

print("Dashboard salvo → Dashboard_Eficiência_Produção.xlsx")
