## Gerar dados realistas de linha de montagem - 30 dias, 8 máquinas, 3 turnos
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configurações
maquinas = [f"M{i:02d}" for i in range(1,9)]
turnos = ["Manhã", "Tarde", "Noite"]
motivos_parada = ["Falha elétrica", "Troca de ferramenta", "Manutenção", "Falta matéria-prima", "Ajuste operador", "Sem parada"]
operadores = [f"Op {i}" for i in range(1,21)]

# Gerar 30 dias de dados
datas = pd.date_range("2025-11-01", periods=30, freq='D')
registros = []

for data in datas:
    for turno in turnos:
        for maq in maquinas:
            # Tempo teórico do turno (minutos)
            tempo_teorico = 480 if turno != "Noite" else 460  # noite tem 20 min menos
            
            # Peças esperadas por hora (varia por máquina)
            meta_hora = random.randint(90, 130)
            
            # Disponibilidade real (quanto a máquina ficou ligada)
            disponibilidade = random.uniform(0.60, 0.98)
            tempo_real_ligada = tempo_teorico * disponibilidade
            
            # Performance (velocidade real)
            performance = random.uniform(0.80, 0.98)
            pecas_produzidas = int(tempo_real_ligada / 60 * meta_hora * performance)
            
            # Qualidade
            qualidade = random.uniform(0.97, 0.999)
            pecas_boas = int(pecas_produzidas * qualidade)
            
            # Parada (se teve)
            if random.random() < 0.35:  # 35% chance de ter parada
                motivo = random.choice(motivos_parada[:-1])
                duracao_parada = random.randint(8, 85)
            else:
                motivo = "Sem parada"
                duracao_parada = 0
            
            registros.append({
                "Data": data.date(),
                "Turno": turno,
                "Maquina": maq,
                "Operador": random.choice(operadores),
                "Tempo_Teorico_min": tempo_teorico,
                "Tempo_Ligada_min": round(tempo_real_ligada, 1),
                "Parada_min": duracao_parada,
                "Motivo_Parada": motivo,
                "Pecas_Produzidas": pecas_produzidas,
                "Pecas_Boas": pecas_boas,
                "OEE": round(disponibilidade * performance * qualidade * 100, 2)
            })

df = pd.DataFrame(registros)
df.to_csv("dados_producao_30dias.csv", index=False)
print("Base criada com sucesso!")
print(f"Total de registros: {len(df)}")
print(df.head())