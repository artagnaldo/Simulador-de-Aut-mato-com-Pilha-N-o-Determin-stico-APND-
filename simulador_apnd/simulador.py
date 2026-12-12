import os
import sys
from collections import deque


def resolver_caminho_arquivo(caminho_arquivo):
    """Procura o arquivo no diretório atual ou na mesma pasta do script."""
    if os.path.isfile(caminho_arquivo):
        return caminho_arquivo

    pasta_script = os.path.dirname(os.path.abspath(__file__))
    caminho_alternativo = os.path.join(pasta_script, caminho_arquivo)
    if os.path.isfile(caminho_alternativo):
        return caminho_alternativo

    return None


def carregar_automato(caminho_arquivo):
    """Lê o arquivo texto e organiza as regras do autômato com pilha."""
    caminho_valido = resolver_caminho_arquivo(caminho_arquivo)
    if caminho_valido is None:
        print(f"\n[Erro] Arquivo '{caminho_arquivo}' não encontrado.")
        print("Verifique se o nome está correto e se o arquivo está na pasta do projeto.")
        sys.exit(1)

    with open(caminho_valido, 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo if linha.strip()]

    # Linha 1: quantidades (estados, alf. entrada, alf. pilha, transições)
    qtd_estados, qtd_entrada, qtd_pilha, qtd_transicoes = map(int, linhas[0].split())

    # Linhas 2, 3 e 4: conjuntos de estados e alfabetos
    estados = set(linhas[1].split())
    alfabeto_entrada = set(linhas[2].split())
    alfabeto_pilha = set(linhas[3].split())

    # Linha 5: estado inicial
    estado_inicial = linhas[4]

    # Linha 6: quantidade de finais seguida pelos identificadores
    dados_finais = linhas[5].split()
    qtd_finais = int(dados_finais[0])
    estados_finais = set(dados_finais[1:1 + qtd_finais])

    # Linhas restantes: regras de transição (uma por linha)
    transicoes = []
    for i in range(6, 6 + qtd_transicoes):
        origem, simb_lido, topo_pilha, destino, empilhar = linhas[i].split()
        transicoes.append({
            'origem': origem,
            'lido': simb_lido,
            'topo': topo_pilha,
            'destino': destino,
            'empilhar': empilhar
        })

    return {
        'estados': estados,
        'alfabeto_entrada': alfabeto_entrada,
        'alfabeto_pilha': alfabeto_pilha,
        'inicial': estado_inicial,
        'finais': estados_finais,
        'transicoes': transicoes
    }


def formatar_configuracao(estado, pos, palavra, pilha):
    """Formata a configuração instantânea (estado, posição de leitura e pilha)."""
    restante = palavra[pos:] if pos < len(palavra) else "eps (fim)"
    conteudo_pilha = "".join(pilha) if pilha else "vazia"
    posicao_str = f"{pos}/{len(palavra)}"
    return (
        f"Estado: {estado:<4} | "
        f"Posição: {posicao_str:<5} | "
        f"Entrada restante: {restante:<12} | "
        f"Pilha (topo->base): {conteudo_pilha}"
    )


def simular(automato, palavra_entrada, modo_detalhado=False, limite_passo=100):
    """Executa a simulação em largura e exibe o rastro até aceitação ou rejeição."""
    palavra = "" if palavra_entrada in ("eps", "") else palavra_entrada

    config_inicial = (automato['inicial'], 0, ())
    historico_inicial = [formatar_configuracao(automato['inicial'], 0, palavra, ())]

    fila = deque([(automato['inicial'], 0, (), historico_inicial)])
    visitados = {config_inicial}

    processadas = 0
    limite_atual = limite_passo

    # Armazena o ramo que avançou mais longe antes de travar: (pos, passos, historico)
    melhor_rejeicao = None

    while fila:
        # Controle de limite X de configurações processadas
        if processadas >= limite_atual:
            print(f"\n[!] LIMITE ATINGIDO ({limite_atual} configurações processadas).")
            resposta = input(
                f"Deseja continuar explorando por mais {limite_passo} configurações? (s/n): "
            ).strip().lower()
            if resposta == 's':
                limite_atual += limite_passo
            else:
                print("\nResultado: LIMITE ATINGIDO")
                return

        estado, pos, pilha, historico = fila.popleft()
        processadas += 1

        if modo_detalhado:
            print(f"[{processadas}] {formatar_configuracao(estado, pos, palavra, pilha)}")

        # CRITÉRIO DE ACEITAÇÃO: toda a entrada consumida + estado pertencente a F
        if pos == len(palavra) and estado in automato['finais']:
            print("\nResultado: ACEITA")
            print("\n--- Sequência de configurações até a aceitação ---")
            for passo, descricao in enumerate(historico):
                print(f"Passo {passo}: {descricao}")
            return

        avancou_neste_caminho = False

        for regra in automato['transicoes']:
            if regra['origem'] != estado:
                continue

            # 1. Valida símbolo de entrada ou condições especiais ('eps' e '?')
            nova_pos = pos
            if regra['lido'] == '?':
                if pos != len(palavra):
                    continue
            elif regra['lido'] == 'eps':
                pass
            else:
                if pos >= len(palavra) or palavra[pos] != regra['lido']:
                    continue
                nova_pos = pos + 1

            # 2. Valida topo da pilha ou condições especiais ('eps' e '?')
            pilha_apos_remocao = pilha
            if regra['topo'] == '?':
                if len(pilha) != 0:
                    continue
            elif regra['topo'] == 'eps':
                pass
            else:
                if len(pilha) == 0 or pilha[0] != regra['topo']:
                    continue
                pilha_apos_remocao = pilha[1:]

            # 3. Empilha novos símbolos (o mais à esquerda torna-se o novo topo)
            if regra['empilhar'] == 'eps':
                nova_pilha = pilha_apos_remocao
            else:
                nova_pilha = tuple(regra['empilhar']) + pilha_apos_remocao

            novo_estado = regra['destino']
            nova_config = (novo_estado, nova_pos, nova_pilha)

            if nova_config not in visitados:
                visitados.add(nova_config)
                avancou_neste_caminho = True
                novo_historico = historico + [
                    formatar_configuracao(novo_estado, nova_pos, palavra, nova_pilha)
                ]
                fila.append((novo_estado, nova_pos, nova_pilha, novo_historico))

        # Registra o caminho caso este ramo tenha chegado a um beco sem saída
        if not avancou_neste_caminho:
            pontuacao = (pos, len(historico))
            if melhor_rejeicao is None or pontuacao > (melhor_rejeicao[0], melhor_rejeicao[1]):
                melhor_rejeicao = (pos, len(historico), historico)

    # Todas as possibilidades foram esgotadas sem atingir estado final
    print("\nResultado: REJEITA")
    if melhor_rejeicao is not None:
        print("\n--- Sequência de configurações até a rejeição ---")
        for passo, descricao in enumerate(melhor_rejeicao[2]):
            print(f"Passo {passo}: {descricao}")


if __name__ == "__main__":
    # Modo direto via argumentos de linha de comando
    if len(sys.argv) >= 3:
        arquivo_txt = sys.argv[1]
        palavra_teste = sys.argv[2]
        detalhado = "--detalhado" in sys.argv or "-d" in sys.argv

        dados_automato = carregar_automato(arquivo_txt)
        simular(dados_automato, palavra_teste, modo_detalhado=detalhado, limite_passo=100)

    # Modo interativo com loop para testar várias palavras no mesmo autômato
    else:
        arquivo_txt = input("Nome do arquivo do autômato (ex: teste1_anbn.txt): ").strip()
        dados_automato = carregar_automato(arquivo_txt)
        print(f"Autômato '{arquivo_txt}' carregado com sucesso!")

        while True:
            print("\n" + "=" * 60)
            palavra_teste = input("Palavra a testar (use 'eps' para vazia): ").strip()
            detalhado = input("Ativar modo detalhado? (s/n): ").strip().lower() == 's'

            simular(dados_automato, palavra_teste, modo_detalhado=detalhado, limite_passo=100)

            continuar = input("\nDeseja testar outra palavra neste mesmo autômato? (s/n): ").strip().lower()
            if continuar != 's':
                print("Encerrando simulador.")
                break