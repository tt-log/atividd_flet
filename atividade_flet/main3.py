
import flet as ft


def main(page: ft.Page):

    # Configurações da página
    page.title = "Trabalhando com ListView"
    page.padding = 10

    # Criando a lista
    lista = ft.ListView(
        spacing=2,
        expand=True
    )

    # Adicionando 100 elementos na lista
    for i in range(100):
        lista.controls.append(
            ft.Text(
                f"Item {i + 1}",
                size=18
            )
        )

    # Adicionando a lista na página
    page.add(lista)


if __name__ == "__main__":
    ft.run(main)
