import sqlite3

def autenticar(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (usuario TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios VALUES ('admin', 'senha123')"
    )

    consulta = (
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    )

    resultado = conexao.execute(
        consulta, (usuario, senha)
    ).fetchone()

    conexao.close()
    return resultado is not None

if __name__ == "__main__":
    print("Teste de laboratório - aplicação corrigida")
    print("Login normal:", autenticar("admin", "senha123"))
    print("Entrada manipulada:", autenticar("admin' --", "qualquer"))
