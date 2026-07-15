#!/usr/bin/env python3

# ==========================================================
#                  SCANNER.MURILOSS
#            ULTRA MOBILE DIAGNOSTIC SYSTEM
#
#              TERMUX PYTHON EDITION
#              VERSION: 2.0 PRO
#
#        DIAGNÓSTICO AVANÇADO DO DISPOSITIVO
# ==========================================================


# ==========================================================
# IMPORTAÇÕES
# ==========================================================

import os
import sys
import json
import time
import platform
import subprocess

from datetime import datetime



# ==========================================================
# CONFIGURAÇÕES PRINCIPAIS
# ==========================================================

SCANNER_NAME = "SCANNER.MURILOSS"

VERSION = "2.0 PRO DIAGNOSTIC"


START_TIME = datetime.now()



REPORT = {

    "scanner": SCANNER_NAME,

    "version": VERSION,

    "inicio": str(START_TIME),

    "modulos": {}

}



# ==========================================================
# SISTEMA DE CORES
# ==========================================================

RESET = "\033[0m"

GREEN = "\033[92m"

RED = "\033[91m"

YELLOW = "\033[93m"

CYAN = "\033[96m"

BLUE = "\033[94m"

WHITE = "\033[97m"



# ==========================================================
# FUNÇÕES VISUAIS
# ==========================================================


def clear():

    os.system("clear")



def linha():

    print(
        BLUE +
        "=" * 65 +
        RESET
    )



def titulo(texto):

    linha()

    print(
        CYAN +
        texto.center(65) +
        RESET
    )

    linha()



def status_ok():

    return GREEN + "✓ OK" + RESET



def status_alerta():

    return YELLOW + "⚠ ATENÇÃO" + RESET



def status_erro():

    return RED + "✗ ERRO" + RESET



# ==========================================================
# ANIMAÇÃO DE PROGRESSO
# ==========================================================


def loading(texto):

    print()

    print(
        CYAN +
        texto +
        RESET
    )


    tamanho = 35


    for i in range(tamanho + 1):

        barra = (

            "█" * i

            +

            "-" * (tamanho - i)

        )


        porcentagem = int(

            (i / tamanho) * 100

        )


        print(

            f"\r[{barra}] {porcentagem}%",

            end=""

        )


        time.sleep(0.03)


    print()



# ==========================================================
# EXECUTOR SEGURO DE COMANDOS
# ==========================================================


def run_command(comando):

    try:

        resultado = subprocess.check_output(

            comando,

            shell=True,

            stderr=subprocess.DEVNULL,

            text=True

        )


        return resultado.strip()



    except Exception:

        return "Não disponível"



# ==========================================================
# SALVAR RESULTADOS
# ==========================================================


def save_resultado(modulo, dados):

    REPORT["modulos"][modulo] = dados



# ==========================================================
# BANNER PRINCIPAL
# ==========================================================


def banner():

    clear()


    titulo(
        "SCANNER.MURILOSS"
    )


    print(

        WHITE +

        """
        ULTRA MOBILE DIAGNOSTIC SYSTEM

              TERMUX EDITION

        """

        +

        RESET

    )


    linha()


    print(

        "Versão:",

        VERSION

    )


    print(

        "Início:",

        START_TIME

    )


    linha()



# ==========================================================
# MÓDULO 01
# INFORMAÇÕES DO SISTEMA
# ==========================================================


def system_scan():


    loading(

        "Analisando informações do sistema..."

    )


    dados = {


        "Sistema":

        platform.system(),



        "Versão":

        platform.version(),



        "Arquitetura":

        platform.machine(),



        "Processador":

        platform.processor(),



        "Nome":

        platform.node(),



        "Data":

        str(datetime.now())

    }



    save_resultado(

        "Sistema",

        dados

    )


    print(

        status_ok(),

        "Sistema coletado"

    )



# ==========================================================
# MÓDULO 02
# KERNEL E AMBIENTE
# ==========================================================


def kernel_scan():


    loading(

        "Analisando kernel e ambiente..."

    )


    dados = {


        "Kernel":

        run_command(

            "uname -a"

        ),



        "Arquitetura":

        run_command(

            "uname -m"

        ),



        "Usuário":

        run_command(

            "whoami"

        )

    }



    save_resultado(

        "Kernel",

        dados

    )


    print(

        status_ok(),

        "Kernel coletado"

    )



# ==========================================================
# MÓDULO 03
# HARDWARE
# ==========================================================


def hardware_scan():


    loading(

        "Analisando hardware..."

    )


    dados = {


        "CPU":

        run_command(

            "cat /proc/cpuinfo | head -30"

        ),



        "Memória":

        run_command(

            "cat /proc/meminfo | head -20"

        ),



        "Tempo ligado":

        run_command(

            "uptime"

        )

    }



    save_resultado(

        "Hardware",

        dados

    )


    print(

        status_ok(),

        "Hardware coletado"

    )



# ==========================================================
# CONTINUA NA PARTE 2/2
# ==========================================================
# ==========================================================
#                  SCANNER.MURILOSS
#            ULTRA MOBILE DIAGNOSTIC SYSTEM
#
#                 CONTINUAÇÃO PARTE 2/2
# ==========================================================



# ==========================================================
# MÓDULO 04
# ARMAZENAMENTO
# ==========================================================


def storage_scan():


    loading(

        "Analisando armazenamento..."

    )


    dados = {


        "Espaço em disco":

        run_command(

            "df -h"

        ),



        "Diretório compartilhado":

        run_command(

            "ls -la ~/storage/shared 2>/dev/null"

        ),



        "Local atual":

        run_command(

            "pwd"

        )

    }



    save_resultado(

        "Armazenamento",

        dados

    )


    print(

        status_ok(),

        "Armazenamento coletado"

    )



# ==========================================================
# MÓDULO 05
# REDE
# ==========================================================


def network_scan():


    loading(

        "Analisando rede e conectividade..."

    )


    dados = {


        "Interfaces":

        run_command(

            "ip addr"

        ),



        "Rotas":

        run_command(

            "ip route"

        ),



        "DNS":

        run_command(

            "getprop | grep dns"

        ),



        "Teste conexão":

        run_command(

            "ping -c 1 8.8.8.8"

        )

    }



    save_resultado(

        "Rede",

        dados

    )


    print(

        status_ok(),

        "Rede coletada"

    )



# ==========================================================
# MÓDULO 06
# VPN E PROXY
# ==========================================================


def connection_check():


    loading(

        "Verificando informações de VPN e Proxy..."

    )


    rede = run_command(

        "ip addr"

    )


    proxy = run_command(

        "getprop | grep proxy"

    )


    vpn_status = "NÃO DETECTADO"


    if (

        "tun"

        in

        rede.lower()

        or

        "vpn"

        in

        rede.lower()

    ):

        vpn_status = "DETECTADO"



    proxy_status = "NÃO DETECTADO"



    if (

        proxy != "Não disponível"

        and

        proxy.strip()

    ):

        proxy_status = "DETECTADO"



    dados = {


        "VPN":

        vpn_status,



        "Proxy":

        proxy_status,



        "Informação VPN":

        rede,



        "Informação Proxy":

        proxy

    }



    save_resultado(

        "VPN e Proxy",

        dados

    )


    print(

        status_ok(),

        "Conexões analisadas"

    )



# ==========================================================
# MÓDULO 07
# APLICATIVOS DISPONÍVEIS
# ==========================================================


def apps_scan():


    loading(

        "Consultando aplicativos disponíveis..."

    )


    dados = {


        "Pacotes":

        run_command(

            "pm list packages"

        )

    }



    save_resultado(

        "Aplicativos",

        dados

    )


    print(

        status_ok(),

        "Aplicativos coletados"

    )



# ==========================================================
# MÓDULO 08
# RELATÓRIO COMPLETO
# ==========================================================


def final_report():


    linha()


    print(

        CYAN +

        "RELATÓRIO FINAL DO SCANNER"

        +

        RESET

    )


    linha()



    for modulo, dados in REPORT["modulos"].items():


        print()


        print(

            WHITE +

            "[ MÓDULO ]",

            modulo,

            RESET

        )


        print(

            "-" * 60

        )


        if isinstance(dados, dict):


            for item, valor in dados.items():


                print(

                    item,

                    ":",

                    valor

                )


        else:


            print(dados)



        print(

            "-" * 60

        )



    print()


    linha()


    print(

        GREEN +

        "✓ ANÁLISE FINALIZADA"

        +

        RESET

    )


    linha()



# ==========================================================
# SALVAR RELATÓRIO JSON
# ==========================================================


def save_report():


    nome = (

        "SCANNER_MURILOSS_"

        +

        datetime.now()

        .strftime(

            "%Y%m%d_%H%M%S"

        )

        +

        ".json"

    )


    with open(

        nome,

        "w",

        encoding="utf-8"

    ) as arquivo:


        json.dump(

            REPORT,

            arquivo,

            indent=4,

            ensure_ascii=False

        )


    print(

        status_ok(),

        "Relatório salvo:",

        nome

    )



# ==========================================================
# EXECUÇÃO PRINCIPAL
# ==========================================================


def main():


    banner()


    system_scan()


    kernel_scan()


    hardware_scan()


    storage_scan()


    network_scan()


    connection_check()


    apps_scan()


    final_report()


    save_report()



# ==========================================================
# START
# ==========================================================


if __name__ == "__main__":


    main()



# ==========================================================
#                 FIM DO SCANNER.MURILOSS
# ==========================================================