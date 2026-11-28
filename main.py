from datetime import datetime
import psycopg2

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5433,
    "dbname": "tottenham_stats",
    "user": "tottenham_user",
    "password": "tottenham_password",
}

def lerInt(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

def lerData(prompt: str) -> str:
    while True:
        valor = input(prompt).strip()
        try:
            datetime.strptime(valor, "%Y-%m-%d")
            return valor
        except ValueError:
            print("Data inválida. Use o formato AAAA-MM-DD (ex: 2026-11-27).")


def lerBool(prompt: str) -> bool:
    while True:
        valor = input(prompt).strip().lower()
        if valor in ("s", "sim", "1", "true", "t"):
            return True
        if valor in ("n", "nao", "não", "0", "false", "f"):
            return False
        print("Entrada inválida. Digite 's' para sim ou 'n' para não.")


def listaJogadores(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT id_jogador, nome, numero_camisa FROM jogador ORDER BY id_jogador;")
        rows = cur.fetchall()
        for row in rows:
            print(row)

def listaAdversarios(conn) -> None:
    with conn.cursor() as cur:
        cur.execute("SELECT nome_adversario, pais, estadio FROM adversario ORDER BY nome_adversario;")
        rows = cur.fetchall()
        print("\n--- Adversários ---")
        for row in rows:
            print(f"Adversário: {row[0]} | País: {row[1]} | Estádio: {row[2]}")
        print()


def listaPartidas(conn) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT id_partida, data, local, nome_adversario, gols_tottenham, gols_adversario
            FROM partida
            ORDER BY id_partida;
            """
        )
        rows = cur.fetchall()
        print("\n--- Partidas ---")
        for row in rows:
            print(
                f"ID: {row[0]} | Data: {row[1]} | Local: {row[2]} | "
                f"Tottenham {row[4]} x {row[5]} {row[3]}"
            )
        print()
    


def insereStats(conn, posicao: int, id_jogador: int) -> bool:
    try:
        with conn.cursor() as cur:
            if posicao == 1:
                gols = lerInt("Gols: ")
                fin = lerInt("Finalizações: ")
                fin_certas = lerInt("Finalizações certas: ")
                cur.execute(
                    """
                    INSERT INTO atacante (id_jogador, gols, finalizacoes, finalizacoes_certas)
                    VALUES (%s, %s, %s, %s);
                    """,
                    (id_jogador, gols, fin, fin_certas),
                )
                return True

            elif posicao == 2:
                assistencias = lerInt("Assistências: ")
                passes = lerInt("Passes: ")
                passes_certos = lerInt("Passes Certos: ")
                cur.execute(
                    """
                    INSERT INTO meio_campista (id_jogador, assistencias, passes, passes_certos)
                    VALUES(%s, %s, %s, %s);
                    """,
                    (id_jogador, assistencias, passes, passes_certos),
                )
                return True

            elif posicao == 3:
                desarmes = lerInt("Desarmes: ")
                interceptacoes = lerInt("Interceptações: ")
                faltas = lerInt("Faltas cometidas: ")
                cur.execute(
                    """
                    INSERT INTO zagueiro (id_jogador, desarmes, interceptacoes, faltas)
                    VALUES(%s, %s, %s, %s);
                    """,
                    (id_jogador, desarmes, interceptacoes, faltas),
                )
                return True

            elif posicao == 4:
                defesas = lerInt("Defesas: ")
                gols_sofridos = lerInt("Gols Sofridos: ")
                clean_sheets = lerInt("Clean Sheets: ")
                cur.execute(
                    """
                    INSERT INTO goleiro (id_jogador, defesas, gols_sofridos, clean_sheets)
                    VALUES(%s, %s, %s, %s);
                    """,
                    (id_jogador, defesas, gols_sofridos, clean_sheets),
                )
                return True

            else:
                print("Posição Inválida")
                return False
    except psycopg2.Error as e:
        print(f"[ERRO POSIÇÃO] {e}")
        return False

def inserir_opt(conn) -> None:
    print("1 - Novo Jogador")
    print("2 - Inserir na tabela Atacante")
    print("3 - Inserir na tabela Meio-Campista")
    print("4 - Inseir na tabela zagueiro")
    print("5 - Inserir na tabela goleiro")
    print("6 - Inseir jogador sem posição")
    opt = lerInt("Escolha: ")

    if opt == 1:
        nome = input("Nome: ").strip()
        idade = lerInt("Idade (>=16): ")
        nac = input("Nacionalidade: ").strip()
        camisa = lerInt("Numero da Camisa (1..99): ")
        jogos = lerInt("Jogos Disputados: ")
        print("Escolha posição: ")
        print("1 - Atacante")
        print("2 - Meio-Campista")
        print("3 - Zagueiro")
        print("4 - Goleiro")
        pos = lerInt("Escolha: ")

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO jogador (nome, idade, nacionalidade, numero_camisa, jogos_disputados)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id_jogador
                    """,
                    (nome, idade, nac, camisa, jogos),
                )
                id_jogador = cur.fetchone()[0]

            if not insereStats(conn, pos, id_jogador):
                conn.rollback()
                return

            conn.commit()
            print(f"Inserido com sucesso! id_jogador = {id_jogador}")
        except psycopg2.Error as e:
            conn.rollback()
            print(f"[ERRO JOGADOR] {e}")

    elif 2 <= opt <= 5:
        listaJogadores(conn)
        id_jogador = lerInt("Id jogador existente: ")
        if(insereStats(conn, opt-1, id_jogador)):
            conn.commit()
            print("Registro inserido na tabela.")
        else:
            print("Opção inválida.")

    elif opt == 6:
        nome = input("Nome: ").strip()
        idade = lerInt("Idade (>=16): ")
        nac = input("Nacionalidade: ").strip()
        camisa = lerInt("Numero da Camisa (1..99): ")
        jogos = lerInt("Jogos Disputados: ")

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO jogador (nome, idade, nacionalidade, numero_camisa, jogos_disputados)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id_jogador
                    """,
                    (nome, idade, nac, camisa, jogos),
                )
                conn.commit()
                print(f"Inserido com sucesso! id_jogador = {id_jogador}")

        except:
            conn.rollback()
            print(f"[ERRO JOGADOR] {e}")

    elif opt == 7:
        nome_adv = input("Nome do adversário: ").strip()
        pais = input("País: ").strip()
        estadio = input("Estádio: ").strip()

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO adversario (nome_adversario, pais, estadio)
                    VALUES (%s, %s, %s);
                    """,
                    (nome_adv, pais, estadio),
                )
                conn.commit()
                print(f"Adversário '{nome_adv}' inserido com sucesso!")
        except psycopg2.Error as e:
            conn.rollback()
            print(f"[ERRO ADVERSÁRIO] {e}")

    elif opt == 8:
        listaAdversarios(conn)
        data = lerData("Data da partida (AAAA-MM-DD): ")
        local = input("Local da partida: ").strip()
        nome_adv = input("Nome do adversário (exatamente como cadastrado): ").strip()
        gols_tot = lerInt("Gols do Tottenham: ")
        gols_adv = lerInt("Gols do adversário: ")

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO partida (data, local, nome_adversario, gols_tottenham, gols_adversario)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id_partida;
                    """,
                    (data, local, nome_adv, gols_tot, gols_adv),
                )
                id_partida = cur.fetchone()[0]
                conn.commit()
                print(f"Partida inserida com sucesso! id_partida = {id_partida}")
        except psycopg2.Error as e:
            conn.rollback()
            print(f"[ERRO PARTIDA] {e}")

    elif opt == 9:
        listaPartidas(conn)
        id_partida = lerInt("ID da partida: ")
        listaJogadores(conn)
        id_jogador = lerInt("ID do jogador: ")
        tempo = lerInt("Tempo jogado (0..90): ")
        titular = lerBool("Foi titular? (s/n): ")
        gols_part = lerInt("Gols na partida: ")
        assist_part = lerInt("Assistências na partida: ")

        try:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO participacao (
                        id_partida, id_jogador, tempo_jogado,
                        titular, gols_partida, assistencias_partida
                    )
                    VALUES (%s, %s, %s, %s, %s, %s);
                    """,
                    (id_partida, id_jogador, tempo, titular, gols_part, assist_part),
                )
                conn.commit()
                print("Participação registrada com sucesso!")
        except psycopg2.Error as e:
            conn.rollback()
            print(f"[ERRO PARTICIPAÇÃO] {e}")

    else:
        print("Opção inválida.")
        
def remover_opt(conn) -> None:
    print("MENU: ")
    print("1 - Remover da tabela jogador")
    print("2 - Remover da tabela atacante")
    print("3 - Remover da tabela meio-campista")
    print("4 - Remover da tabela zagueiro")
    print("5 - Remover da tabela goleiro")



def main() -> None:
    conn = None

    try:
        conn = psycopg2.connect(**DB_CONFIG)
    except psycopg2.Error as e:
        print(f"Falha ao conectar no PostgreSQL: {e}")
        return

    try:    
        if conn is not None:
            while True:
                print("Menu Principal")
                print("==================")
                print("1 - Inserir novas tuplas")
                opt = lerInt("Escolha: ")

                if opt == 1:
                    inserir_opt(conn)

                else:
                    print("Opção inválida")

    finally:
        if conn is not None:
            conn.close()

if __name__ == "__main__":
    main()
