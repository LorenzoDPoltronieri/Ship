from ship import banco, descoberta


def main():
    con = banco.conectar()
    primeira_execucao = banco.banco_vazio(con)
    rede = descoberta.descobrir_rede()
    print(f"Escaneando a rede {rede}...\n")

    for d in descoberta.escanear(rede):
        eh_novo = banco.registrar(con, d)
        if eh_novo and not primeira_execucao:
            print(f"ALERTA: aparelho novo: {d['ip']}  {d['mac']}  {d['fabricante']}")

    if primeira_execucao:
        banco.marcar_todos_confiaveis(con)
        print("Modo aprendizado: moradores cadastrados")


if __name__ == "__main__":
    main()