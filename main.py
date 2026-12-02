from datetime import datetime
import psycopg2
 
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5433,
    "dbname": "tottenham_stats",
    "user": "tottenham_user",
    "password": "tottenham_password",
}

TABELAS = [
    "jogador", "atacante", "meio_campista", "zagueiro",
    "goleiro", "adversario", "partida", "participacao",
]

CHAVES = {
    "jogador": ["id_jogador"],
    "atacante": ["id_jogador"],
    "meio_campista": ["id_jogador"],
    "zagueiro": ["id_jogador"],
    "goleiro": ["id_jogador"],
    "adversario": ["nome_adversario"],
    "partida": ["id_partida"],
    "participacao": ["id_partida", "id_jogador"],
}

POSICOES = {
    1: ("atacante", [("Gols", "gols"),
                     ("Finalizações", "finalizacoes"),
                     ("Finalizações certas", "finalizacoes_certas")]),
    2: ("meio_campista", [("Assistências", "assistencias"),
                          ("Passes", "passes"),
                          ("Passes certos", "passes_certos")]),
    3: ("zagueiro", [("Desarmes", "desarmes"),
                     ("Interceptações", "interceptacoes"),
                     ("Faltas cometidas", "faltas")]),
    4: ("goleiro", [("Defesas", "defesas"),
                    ("Gols sofridos", "gols_sofridos"),
                    ("Clean sheets", "clean_sheets")]),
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
        if valor in ("s", "sim"):
            return True
        if valor in ("n", "nao", "não"):
            return False
        print("Digite 's' para sim ou 'n' para não.")
 
 
def lerPosicao() -> int:
    print("Escolha a posição:")
    for numero, (tabela, _) in POSICOES.items():
        print(f"{numero} - {tabela}")
    return lerInt("Escolha: ")

 
def mostra(conn, titulo: str, consulta: str, avisaVazio: bool = True) -> None:
    try:
        with conn.cursor() as cur:
            cur.execute(consulta)
            colunas = [c[0] for c in cur.description]
            linhas = cur.fetchall()
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO] {e}")
        return

    if not linhas and not avisaVazio:
        return
 
    print(f"\n--- {titulo} ---")
    print(" | ".join(colunas))
    for linha in linhas:
        print(" | ".join(str(valor) for valor in linha))
    if not linhas:
        print("(sem registros)")
    print()
 
 
def listaJogadores(conn) -> None:
    mostra(conn, "Jogadores",
           "SELECT id_jogador, nome, numero_camisa FROM jogador ORDER BY id_jogador")
 
 
def listaAdversarios(conn) -> None:
    mostra(conn, "Adversários",
           "SELECT nome_adversario, pais, estadio FROM adversario ORDER BY nome_adversario")
 
 
def listaPartidas(conn) -> None:
    mostra(conn, "Partidas",
           "SELECT id_partida, data, local, nome_adversario, gols_tottenham, gols_adversario "
           "FROM partida ORDER BY id_partida")
 

def insereStats(cur, posicao: int, id_jogador: int) -> None:
    tabela, campos = POSICOES[posicao]
    valores = [id_jogador]
    colunas = ["id_jogador"]
    for texto, coluna in campos:
        valores.append(lerInt(f"{texto}: "))
        colunas.append(coluna)
 
    marcadores = ", ".join(["%s"] * len(valores))
    cur.execute(
        f"INSERT INTO {tabela} ({', '.join(colunas)}) VALUES ({marcadores})",
        valores,
    )
 
 
def novoJogador(conn, posicao: int) -> None:
    nome = input("Nome: ").strip()
    idade = lerInt("Idade (>=16): ")
    nac = input("Nacionalidade: ").strip()
    camisa = lerInt("Número da camisa (1..99): ")
    jogos = lerInt("Jogos disputados: ")
 
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO jogador (nome, idade, nacionalidade, numero_camisa, jogos_disputados) "
                "VALUES (%s, %s, %s, %s, %s) RETURNING id_jogador",
                (nome, idade, nac, camisa, jogos),
            )
            id_jogador = cur.fetchone()[0]
            if posicao != 0:
                insereStats(cur, posicao, id_jogador)
        conn.commit()
        print(f"Inserido com sucesso! id_jogador = {id_jogador}")
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO JOGADOR] {e}")
 
 
def statsJogadorExistente(conn, posicao: int) -> None:
    listaJogadores(conn)
    id_jogador = lerInt("Id do jogador existente: ")
    try:
        with conn.cursor() as cur:
            insereStats(cur, posicao, id_jogador)
        conn.commit()
        print("Registro inserido.")
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO ESTATÍSTICAS] {e}")
 
 
def executa(conn, comando: str, valores: tuple, mensagem: str) -> None:
    try:
        with conn.cursor() as cur:
            cur.execute(comando, valores)
        conn.commit()
        print(mensagem)
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO] {e}")
 
 
def inserir_opt(conn) -> None:
    print("\nINSERIR:")
    print("1 - Novo jogador (com posição)")
    print("2 - Inserir na tabela atacante")
    print("3 - Inserir na tabela meio_campista")
    print("4 - Inserir na tabela zagueiro")
    print("5 - Inserir na tabela goleiro")
    print("6 - Novo jogador sem posição")
    print("7 - Inserir adversário")
    print("8 - Inserir partida")
    print("9 - Inserir participação em partida")
    print("0 - Voltar")
    opt = lerInt("Escolha: ")
 
    if opt == 1:
        posicao = lerPosicao()
        if posicao not in POSICOES:
            print("Posição inválida.")
            return
        novoJogador(conn, posicao)
 
    elif 2 <= opt <= 5:
        statsJogadorExistente(conn, opt - 1)
 
    elif opt == 6:
        novoJogador(conn, 0)
 
    elif opt == 7:
        nome = input("Nome do adversário: ").strip()
        pais = input("País: ").strip()
        estadio = input("Estádio: ").strip()
        executa(conn,
                "INSERT INTO adversario (nome_adversario, pais, estadio) VALUES (%s, %s, %s)",
                (nome, pais, estadio),
                "Adversário inserido com sucesso!")
 
    elif opt == 8:
        listaAdversarios(conn)
        data = lerData("Data da partida (AAAA-MM-DD): ")
        local = input("Local da partida: ").strip()
        nome = input("Nome do adversário (igual ao cadastrado): ").strip()
        gols_tot = lerInt("Gols do Tottenham: ")
        gols_adv = lerInt("Gols do adversário: ")
        executa(conn,
                "INSERT INTO partida (data, local, nome_adversario, gols_tottenham, gols_adversario) "
                "VALUES (%s, %s, %s, %s, %s)",
                (data, local, nome, gols_tot, gols_adv),
                "Partida inserida com sucesso!")
 
    elif opt == 9:
        listaPartidas(conn)
        id_partida = lerInt("ID da partida: ")
        listaJogadores(conn)
        id_jogador = lerInt("ID do jogador: ")
        tempo = lerInt("Tempo jogado (0..90): ")
        titular = lerBool("Foi titular? (s/n): ")
        gols = lerInt("Gols na partida: ")
        assist = lerInt("Assistências na partida: ")
        executa(conn,
                "INSERT INTO participacao (id_partida, id_jogador, tempo_jogado, titular, "
                "gols_partida, assistencias_partida) VALUES (%s, %s, %s, %s, %s, %s)",
                (id_partida, id_jogador, tempo, titular, gols, assist),
                "Participação registrada com sucesso!")
 
    elif opt != 0:
        print("Opção inválida.")


def listar_opt(conn) -> None:
    print("\nLISTAR:")
    for i, tabela in enumerate(TABELAS, 1):
        print(f"{i} - {tabela}")
    print("9 - Todas as tabelas")
    print("0 - Voltar")
    opt = lerInt("Escolha: ")
 
    if 1 <= opt <= len(TABELAS):
        tabela = TABELAS[opt - 1]
        mostra(conn, tabela, f"SELECT * FROM {tabela} ORDER BY 1")
    elif opt == 9:
        for tabela in TABELAS:
            mostra(conn, tabela, f"SELECT * FROM {tabela} ORDER BY 1")
    elif opt != 0:
        print("Opção inválida.")
 

def remover_opt(conn) -> None:
    print("\nREMOVER:")
    for i, tabela in enumerate(TABELAS, 1):
        print(f"{i} - {tabela}")
    print("0 - Voltar")
    opt = lerInt("Escolha: ")
 
    if opt == 0:
        return
    if opt < 1 or opt > len(TABELAS):
        print("Opção inválida.")
        return
 
    tabela = TABELAS[opt - 1]
    mostra(conn, tabela, f"SELECT * FROM {tabela} ORDER BY 1")
 
    colunas = CHAVES[tabela]
    valores = []
    for coluna in colunas:
        if coluna == "nome_adversario":
            valores.append(input(f"{coluna}: ").strip())
        else:
            valores.append(lerInt(f"{coluna}: "))
 
    if tabela == "jogador":
        print("AVISO: isso também apaga as estatísticas de posição e as participações do jogador.")
    elif tabela == "partida":
        print("AVISO: isso também apaga as participações dessa partida.")
 
    if not lerBool("Confirmar remoção? (s/n): "):
        print("Remoção cancelada.")
        return
 
    condicao = " AND ".join(f"{c} = %s" for c in colunas)
    try:
        with conn.cursor() as cur:
            cur.execute(f"DELETE FROM {tabela} WHERE {condicao}", valores)
            apagados = cur.rowcount
        conn.commit()
        if apagados == 0:
            print("Nenhum registro encontrado com essa chave.")
        else:
            print("Registro removido.")
    except psycopg2.errors.ForeignKeyViolation:
        conn.rollback()
        print("Não foi possível remover: outros registros dependem deste.")
        if tabela == "adversario":
            print("Remova antes as partidas desse adversário.")
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO REMOÇÃO] {e}")

def statsJogador(conn) -> None:
    listaJogadores(conn)
    id_jogador = lerInt("Id do jogador: ")

    mostra(conn, "Dados do jogador",
           f"SELECT * FROM jogador WHERE id_jogador = {id_jogador}")

    for tabela, _ in POSICOES.values():

        mostra(conn, f"Estatísticas completas de um jogador", f"""
                    SELECT j.nome, p.*
                    FROM jogador j
                    JOIN {tabela} p ON p.id_jogador = j.id_jogador
                    WHERE j.id_jogador = {id_jogador}
                """, avisaVazio =False)


def valorUnico(conn, consulta: str):
    try:
        with conn.cursor() as cur:
            cur.execute(consulta)
            valor = cur.fetchone()[0]
        conn.commit()
        return valor
    except psycopg2.Error as e:
        conn.rollback()
        print(f"[ERRO] {e}")
        return None
 
def consultas_opt(conn) -> None:
    print("\nCONSULTAS:")
    print("1 - Partidas com dados do adversário (junção)")
    print("2 - Atuação dos jogadores por partida (junção)")
    print("3 - Partidas com gols do Tottenham acima da média (subconsulta + AVG)")
    print("4 - Atacantes com gols acima da média (subconsulta + AVG)")
    print("5 - Estatísticas completas de um jogador (junção)")
    print("0 - Voltar")
    opt = lerInt("Escolha: ")
 
    if opt == 1:
        mostra(conn, "Partidas e adversários", """
            SELECT p.id_partida, p.data, p.local, a.nome_adversario, a.pais,
                   a.estadio, p.gols_tottenham, p.gols_adversario
            FROM partida p
            JOIN adversario a ON a.nome_adversario = p.nome_adversario
            ORDER BY p.data
        """)
 
    elif opt == 2:
        mostra(conn, "Atuação dos jogadores por partida", """
            SELECT pa.id_partida, j.nome, pa.tempo_jogado, pa.titular,
                   pa.gols_partida, pa.assistencias_partida
            FROM participacao pa
            JOIN jogador j ON j.id_jogador = pa.id_jogador
            ORDER BY pa.id_partida, j.nome
        """)
 
    elif opt == 3:
        media = valorUnico(conn, "SELECT ROUND(AVG(gols_tottenham), 2) FROM partida")
        if media is None:
            print("Sem partidas cadastradas.")
        else:
            print(f"Média de gols do Tottenham: {media:.2f}")
            mostra(conn, "Partidas com gols acima da média", """
                SELECT id_partida, data, nome_adversario, gols_tottenham
                FROM partida
                WHERE gols_tottenham > (SELECT AVG(gols_tottenham) FROM partida)
                ORDER BY gols_tottenham DESC
            """)
 
    elif opt == 4:
        media = valorUnico(conn, "SELECT ROUND(AVG(gols), 2) FROM atacante")
        if media is None:
            print("Sem atacantes cadastrados.")
        else:
            print(f"Média de gols dos atacantes: {media:.2f}")
            mostra(conn, "Atacantes com gols acima da média", """
                SELECT j.nome, a.gols
                FROM atacante a
                JOIN jogador j ON j.id_jogador = a.id_jogador
                WHERE a.gols > (SELECT AVG(gols) FROM atacante)
            ORDER BY a.gols DESC
        """)
 
    elif opt == 5:
        statsJogador(conn)
 
    elif opt != 0:
        print("Opção inválida.")
 
 
def main() -> None:
    try:
        conn = psycopg2.connect(**DB_CONFIG)
    except psycopg2.Error as e:
        print(f"Falha ao conectar no PostgreSQL: {e}")
        return
 
    try:
        while True:
            print("\nMenu Principal")
            print("==================")
            print("1 - Inserir novas tuplas")
            print("2 - Listar tuplas")
            print("3 - Remover tuplas")
            print("4 - Consultas")
            print("0 - Sair")
            opt = lerInt("Escolha: ")
 
            if opt == 1:
                inserir_opt(conn)
            elif opt == 2:
                listar_opt(conn)
            elif opt == 3:
                remover_opt(conn)
            elif opt == 4:
                consultas_opt(conn)
            elif opt == 0:
                break
            else:
                print("Opção inválida.")
    finally:
        conn.close()
 
 
if __name__ == "__main__":
    main()
 