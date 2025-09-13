from db import conectar

def criar_tabela():
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS professores(
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                materia VARCHAR(100),
                idade INT,          
                )
        """)
        conexao.commit()
        cursor.close()
        conexao.close()

def inserir_professor(nome, materia, idade):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute(
            'INSERT INTO professores (nome, materia, idade) Values(%s, %s, %s)',
            (nome, materia,idade)
        )
        conexao.commit()
        cursor.close()
        conexao.close()
def listar_professores():
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        cursor.execute('SELECT * FROM professores')
        resultado = cursor.fetchall()
        cursor.close()
        conexao.close()
        return resultado

def atualizar_professor(id_professor, nome=None, materia=None, idade=None):
    conexao = conectar()
    if conexao:
        cursor = conexao.cursor()
        if nome:
            cursor.execute(f'UPDATE professores SET nome={nome} WHERE id={id_professor}')
        if materia:
            cursor.execute(f'UPDATE professores SET materia{materia} WHERE id={id_professor}')
        if idade:
            cursor.execute(f'UPDATE professores SET idade{idade} WHERE id={id_professor}')
    conexao.commit()
    cursor.close()
    conexao.close()
    
def deletar_professor():
