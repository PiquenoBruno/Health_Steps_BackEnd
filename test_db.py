import pg8000
from dotenv import load_dotenv
import os

load_dotenv()

try:
    conn = pg8000.connect(
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT"))
    )
    print("✅ Conexão bem-sucedida com o banco!")

    cur = conn.cursor()

    # Teste: listar usuários
    cur.execute("SELECT id, name, email FROM users;")
    rows = cur.fetchall()
    print("👤 Usuários cadastrados:", rows)

    # Teste: contar registros de passos
    cur.execute("SELECT COUNT(*) FROM steps;")
    steps_count = cur.fetchone()[0]
    print("👣 Registros de passos:", steps_count)

    cur.close()
    conn.close()

except Exception as e:
    print("❌ Erro ao conectar:", e)
