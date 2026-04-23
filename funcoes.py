import dados
import funcoes 
biblioteca = dados.carregar_do_arquivo()
import dados

def cadastrar():
    print("\n" + "="*15 + " NOVO CADASTRO DE JOGO " + "="*15)
    isbn = input("ISBN (Ex: 321...): ").strip()
    

    for jogo in funcoes.biblioteca: 
        if jogo['isbn'] == isbn:
            print("\n  ERRO: Já existe um jogo cadastrado com este ISBN!")
            return

    titulo = input("Título: ").strip()
    empresa = input("Empresa: ").strip()
    genero = input("Gênero: ").strip()
    plataforma = input("plataforma (Ex: steam, epic store): ").strip()

    try:
        ano = int(input("Ano de lançamento: "))
        tempodejogo = int(input("Horas de jogo: "))
    except ValueError:
        print("\n ERRO: Ano e horas devem ser números inteiros. Cadastro cancelado.")
        return

    novo_jogo = {
        "isbn": isbn,
        "titulo": titulo,
        "empresa": empresa,
        "genero": genero,
        "ano_lancamento": ano,
        "tempodejogo": tempodejogo,
        "status": "disponivel", 
        "plataforma": plataforma
    }

    funcoes.biblioteca.append(novo_jogo)
    dados.salvar_no_arquivo(funcoes.biblioteca)
    
    print(f"\n✔ '{titulo}' cadastrado e salvo com sucesso!")

def listar():
    if not biblioteca:
        print("\nAcervo vazio.")
        return
    
    print("\n" + "="*40)
    for l in biblioteca:
        print(f"[{l['isbn']}] {l['titulo']} - {l['empresa']} ({l['status']})")
    print("="*40)

def pesquisar():
    termo = input("\n Digite o Título ou ISBN para busca: ").strip().lower()
    resultados = [l for l in biblioteca if termo in l['titulo'].lower() or termo == l['isbn']]
    
    if resultados:
        print(f"\nForam encontrados {len(resultados)} resultado(s):")
        for r in resultados:
            print("-" * 40)
            print(f" TÍTULO:      {r.get('titulo', 'N/A').upper()}")
            print(f" ISBN:        {r.get('isbn', 'N/A')}")
            print(f"  EMPRESA:       {r.get('empresa', 'N/A')}")
            print(f" GÊNERO:      {r.get('genero', 'N/A')}")
            print(f" ANO:         {r.get('ano_lancamento', 'N/A')}")
           
            print(f" TEMPO DE JOGO:     {r.get('tempodejogo', 'N/A')}")
            print(f" PLATAFORMA: {r.get('plataforma', 'N/A')}")
            print(f" STATUS:      {r.get('status', 'N/A').upper()}")
        print("-" * 40)
    else:
        print("\nNenhum jogo encontrado com esse termo.")

def alterar_jogo():
    print("\n--- ALTERAR CADASTRO DE JOGO ---")
    isbn_busca = input("Digite o ISBN exato do jogo que deseja alterar: ").strip()
    
    jogo_encontrado = None
    for jogo in biblioteca:
        if jogo['isbn'] == isbn_busca:
            jogo_encontrado = jogo
            break
    
    if not jogo_encontrado:
        print("Jogo não encontrado com este ISBN.")
        return

    print(f"\nJogo Atual: {jogo_encontrado['titulo']} - {jogo_encontrado['empresa']}")
    print("O que deseja alterar?")
    print("1. Título")
    print("2. Empresa")
    print("3. Género")
    print("4. Ano de lançamento")
    print("5. Plataforma")
    print("6. tempo de jogo")
    print("0. Cancelar")

    opcao = input("\nEscolha uma opção (0-7): ")

    if opcao == "0":
        return
    
    campos = {
        "1": "titulo",
        "2": "empresa",
        "3": "genero",
        "4": "ano_lancamento",
        "5": "tempodejogo",
        "6": "plataforma",
        "7": "status"
    }

    if opcao in campos:
        chave = campos[opcao]
        novo_valor = input(f"Novo valor para {chave}: ").strip()
        
        if opcao in ["4", "6"]:
            try:
                novo_valor = int(novo_valor)
            except ValueError:
                print("Erro: Este campo deve ser um número inteiro. Operação cancelada.")
                return

        jogo_encontrado[chave] = novo_valor
        
        import dados
        dados.salvar_no_arquivo(biblioteca)
        
        print(f"\n{chave.capitalize()} atualizado com sucesso!")
    else:
        print("Opção inválida.")