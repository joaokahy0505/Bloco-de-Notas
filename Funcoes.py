import json
import os

def inicializar_arquivo():
    if not os.path.exists('notas.json'):
        with open('notas.json', 'w', encoding='utf-8') as arquivo:
            json.dump([], arquivo, indent=4)


def carregar_notas():
    if os.path.exists('notas.json'):
        try:
            with open('notas.json', 'r', encoding='utf-8') as arquivo:
                return json.load(arquivo)
        except json.JSONDecodeError:
            return []
    else:
        return []

def salvar_notas(notas):
    with open('notas.json', 'w', encoding='utf-8') as arquivo:
        json.dump(notas, arquivo, indent=4, ensure_ascii=False)

def criar_nota(titulo, conteudo, data):
    notas = carregar_notas()

    nova_nota = {
        'id': len(notas) + 1,
        'titulo': titulo,
        'conteudo': conteudo,
        'data': data
    }

    notas.append(nova_nota)
    salvar_notas(notas)

    return nova_nota

def editar_nota(id_nota, novo_titulo=None, novo_conteudo=None, nova_data=None):
    notas = carregar_notas()

    for nota in notas:
        if nota['id'] == id_nota:
            if novo_titulo is not None:
                nota['titulo'] = novo_titulo
            if novo_conteudo is not None:
                nota['conteudo'] = novo_conteudo
            if nova_data is not None:
                nota['data'] = nova_data
            salvar_notas(notas)
            return nota
    
    return None

def deletar_nota(id_nota):
    notas = carregar_notas()

    for nota in notas:
        if nota['id'] == id_nota:
            notas.remove(nota)
            salvar_notas(notas)
            return nota
    return None

def listar_notas():
    notas = carregar_notas()
    print('-=' * 30)
    if not notas:
        print('Nenhuma nota encontrada.')
        return
    
    for nota in notas:
        for k, v in nota.items():
            print(f'{k.capitalize()}: {v}')
        print('-=' * 30)

def menu():
    from time import sleep
    while True:
        sleep(1)
        print('== BLOCO DE NOTAS == ')
        print('[1] - Criar nota')
        print('[2] - Editas nota')
        print('[3] - Deletar nota')
        print('[4] - Listar notas')
        print('[5] - Sair do Bloco de Notas')

        try:
            opcao = int(input('Selecione uma opção: '))
        except ValueError:
            print('Opção Inválida. Tente novamente!')
        else:
            if opcao == 1:
                titulo = input('Título da nota: ')
                conteudo = input('Conteúdo da nota: ')
                data = input('Data: ')
                criar_nota(titulo, conteudo, data)
                print('Nota criada✅')
    
            elif opcao == 2:
                listar_notas()
                id_nota = int(input('ID da nota que deseja editar: '))
                novo_titulo = input('Novo título (ou enter para manter): ')
                novo_conteudo = input('Novo conteúdo (ou enter para manter): ')
                nova_data = input('Nova data (ou enter para manter): ')
                editar_nota(
                    id_nota,
                    novo_titulo if novo_titulo.strip() else None,
                    novo_conteudo if novo_conteudo.strip() else None,
                    nova_data if nova_data.strip() else None,
                    )
                print('Nota editada✅')
            elif opcao == 3:
                listar_notas()
                id_nota = int(input('ID da nota que deseja deletar: '))
                deletar_nota(id_nota)
                print('Nota deletada⛔')
            
            elif opcao == 4:
                listar_notas()
            
            elif opcao == 5:
                print('Saindo',end='', flush=True)
                for i in range(3):
                    print('.',end='',flush=True)
                    sleep(0.4)
                print('Programa encerrado. Volte sempre! ')
                break

