
import flet as ft


def main(page: ft.Page):

    page.title = "Trabalhando com GridView"
    page.padding = 10

    gv = ft.GridView(
        expand=True,
        max_extent=120,
        child_aspect_ratio=1,
        spacing=10,
        run_spacing=10
    )

    for i in range(1, 21):

        gv.controls.append(
            ft.Container(
                content=ft.Text(
                    str(i),
                    size=25,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLACK
                ),
                alignment=ft.Alignment.CENTER,
                bgcolor=ft.Colors.AMBER_100,
                border=ft.Border.all(
                    2,
                    ft.Colors.AMBER_500
                ),
                border_radius=ft.BorderRadius.all(8)
            )
        )

    page.add(gv)


if __name__ == "__main__":
    ft.run(main)

