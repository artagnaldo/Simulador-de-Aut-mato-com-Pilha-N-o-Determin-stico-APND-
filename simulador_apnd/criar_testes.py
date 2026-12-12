arquivos = {
    "teste1_anbn.txt": (
        "3 2 1 5\n"
        "q0 q1 qf\n"
        "a b\n"
        "B\n"
        "q0\n"
        "1 qf\n"
        "q0 a eps q0 B\n"
        "q0 b B q1 eps\n"
        "q0 ? ? qf eps\n"
        "q1 b B q1 eps\n"
        "q1 ? ? qf eps\n"
    ),
    "teste2_palindromos.txt": (
        "3 2 2 6\n"
        "q0 q1 qf\n"
        "a b\n"
        "A B\n"
        "q0\n"
        "1 qf\n"
        "q0 a eps q0 A\n"
        "q0 b eps q0 B\n"
        "q0 eps eps q1 eps\n"
        "q1 a A q1 eps\n"
        "q1 b B q1 eps\n"
        "q1 ? ? qf eps\n"
    ),
    "teste3_cadeia_pilha.txt": (
        "3 2 1 4\n"
        "q0 q1 qf\n"
        "a b\n"
        "B\n"
        "q0\n"
        "1 qf\n"
        "q0 a eps q0 BB\n"
        "q0 b B q1 eps\n"
        "q1 b B q1 eps\n"
        "q1 ? ? qf eps\n"
    ),
    "teste4_limite_ciclo.txt": (
        "3 1 1 3\n"
        "q0 q1 qf\n"
        "a\n"
        "X\n"
        "q0\n"
        "1 qf\n"
        "q0 eps eps q0 X\n"
        "q0 a eps q1 eps\n"
        "q1 ? eps qf eps\n"
    ),
}

for nome, conteudo in arquivos.items():
    with open(nome, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Criado com sucesso: {nome}")