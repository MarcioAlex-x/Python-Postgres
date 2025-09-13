import psycopg2

def conectar():
    try:
        conexao = psycopg2.connect(
            dbname = 'postgres',
            user = 'postgres',
            password = 'root',
            host = 'localhost',
            port = 5432
        )
        conexao.set_client_encoding('UTF8')
        return conexao
    except Exception as e:
        print("Erro na conexão: " , e)
        return None
