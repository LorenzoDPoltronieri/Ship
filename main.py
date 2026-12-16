from ship import banco, descoberta


def main():
    con = banco.conectar()
    rede = descoberta.descobrir_rede()
    print(f"Escaneando a rede {rede}...\n")

    for d in descoberta.escanear(rede):
        if banco.registrar(con, d):
            print(f"NOVO: {d['ip']}  {d['mac']}  {d['fabricante']}")


if __name__ == "__main__":
    main()