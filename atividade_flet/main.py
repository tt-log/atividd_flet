
import flet as ft


def main(page: ft.Page):

    # Configurações da página
    page.title = "Falando sobre Container"
    page.padding = 0
    page.window.width = 1000
    page.window.height = 550

    # Container 1
    c1 = ft.Container(
        content=ft.Button(
            "Botão elevado no container 1"
        ),
        bgcolor="#f67893",
        padding=10,
        width=300,
    )

    # Container 2
    c2 = ft.Container(
        content=ft.Button(
            "Botão elevado no container 2"
        ),
        bgcolor="#f67893",
        padding=10,
        width=300,
    )

    # Container 3
    c3 = ft.Container(
        content=ft.Button(
            "Botão elevado no container 3"
        ),
        bgcolor="#f67893",
        padding=10,
        width=300,
    )

    # Adicionando os containers à página
    page.add(
        ft.Row(
            controls=[c1, c2, c3],
            spacing=10,
            alignment=ft.MainAxisAlignment.START
        )
    )


if __name__ == "__main__":
    ft.run(main)
