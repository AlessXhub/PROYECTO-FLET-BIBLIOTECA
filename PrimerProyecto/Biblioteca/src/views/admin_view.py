import flet as ft
from admin.libros_view import libros_tab

def admin_view(page: ft.Page) -> ft.View:
    def salir(e):
        page.user_id = None
        page.esadmin = False
        page.go("/")

    user_id = getattr(page, "user_id", None)

    topbar = ft.Container(
        padding=12,
        bgcolor="#0B636B",
        border_radius=12,
        content=ft.Row(
            alignment="spaceBetween",
            controls=[
                ft.Text("Panel Admin", color="white", weight=ft.FontWeight.BOLD, size=18),
                ft.Row(
                    controls=[
                        ft.Text(f"Usuario: {user_id}", color="white", opacity=0.85),
                        ft.ElevatedButton("Cerrar sesión", on_click=salir),
                    ],
                    spacing=10,
                ),
            ],
        ),
    )

    tabs = ft.Tabs(
        length=3,
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="Libros"),
                        ft.Tab(label="Usuarios"),
                        ft.Tab(label="Préstamos"),
                    ]
                ),
                ft.TabBarView(
                    expand=True,
                    controls=[
                        ft.Container(content=libros_tab(page), padding=20),
                        ft.Container(content=ft.Text("Pendiente: CRUD usuarios"), padding=20),
                        ft.Container(content=ft.Text("Pendiente: préstamos/devoluciones"), padding=20),
                    ],
                ),
            ],
        ),
    )

    layout = ft.Container(
        width=1000,
        padding=16,
        content=ft.Column(expand=True, controls=[topbar, tabs]),
    )

    return ft.View(route="/admin", controls=[layout], padding=0)