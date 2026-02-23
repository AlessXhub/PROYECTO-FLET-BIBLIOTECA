import flet as ft
import mariadb as mdb
import admin.libros as libros  # ✅ IMPORTAMOS EL MÓDULO COMPLETO

from admin.libros import (
    obtener_libros,
    agregarLibro,
    obtener_libro_por_id,
    actualizar_libro,
    eliminar_libro_seguro,
    seleccionar_libro,
)


def libros_tab(page: ft.Page) -> ft.Control:
    # Inputs
    txt_titulo = ft.TextField(label="Título", width=300)
    txt_autor = ft.TextField(label="Autor", width=300)
    txt_categoria_id = ft.TextField(label="Categoría ID", width=300)
    txt_stock = ft.TextField(label="Stock", width=300, keyboard_type=ft.KeyboardType.NUMBER)

    info = ft.Text()

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Título")),
            ft.DataColumn(ft.Text("Autor")),
            ft.DataColumn(ft.Text("Categoría")),
            ft.DataColumn(ft.Text("Stock")),
        ],
        rows=[],
        expand=True,
    )

    def snack(msg: str, ok=True):
        page.snack_bar = ft.SnackBar(ft.Text(msg))
        page.snack_bar.open = True
        page.update()

    def limpiar_form():
        txt_titulo.value = ""
        txt_autor.value = ""
        txt_categoria_id.value = ""
        txt_stock.value = ""
        page.update()

    def refrescar_tabla():
        tabla.rows.clear()
        data = obtener_libros() or []

        if not data:
            info.value = "No hay libros registrados."
            page.update()
            return

        info.value = ""

        for row in data:
            rid = row["id"]
            titulo = row["titulo"]
            autor = row["autor"]
            categoria = row["categoria"]
            stock = row["stock"]

            def on_select(e, rid=rid):
                seleccionar_libro(rid)
                libro = obtener_libro_por_id(rid)
                if libro:
                    txt_titulo.value = libro["titulo"]
                    txt_autor.value = libro["autor"]
                    txt_categoria_id.value = str(libro["categoria_id"])
                    txt_stock.value = str(libro["stock"])
                page.update()

            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(rid))),
                        ft.DataCell(ft.Text(titulo)),
                        ft.DataCell(ft.Text(autor)),
                        ft.DataCell(ft.Text(str(categoria))),
                        ft.DataCell(ft.Text(str(stock))),
                    ],
                    on_select_change=on_select,
                )
            )

        page.update()

    def btn_agregar(e):
        try:
            if not txt_titulo.value or not txt_autor.value or not txt_categoria_id.value or not txt_stock.value:
                snack("Completa todos los campos.", ok=False)
                return

            agregarLibro(
                txt_titulo.value.strip(),
                txt_autor.value.strip(),
                int(txt_categoria_id.value.strip()),
                int(txt_stock.value.strip()),
            )
            snack("Libro agregado ✅")
            limpiar_form()
            refrescar_tabla()
        except ValueError:
            snack("Categoría ID y Stock deben ser números.", ok=False)
        except Exception as ex:
            snack(f"Error: {ex}", ok=False)

    def btn_actualizar(e):
        try:
            if libros.libro_id_seleccionado is None:  # ✅ CAMBIO AQUÍ
                snack("Selecciona un libro en la tabla primero.", ok=False)
                return

            actualizar_libro(
                libros.libro_id_seleccionado,  # ✅ CAMBIO AQUÍ
                txt_titulo.value.strip(),
                txt_autor.value.strip(),
                int(txt_categoria_id.value.strip()),
                int(txt_stock.value.strip()),
            )
            snack("Libro actualizado ✅")
            refrescar_tabla()
        except ValueError:
            snack("Categoría ID y Stock deben ser números.", ok=False)
        except Exception as ex:
            snack(f"Error: {ex}", ok=False)

    def btn_eliminar(e):
        if libros.libro_id_seleccionado is None:  # ✅ CAMBIO AQUÍ
            snack("Selecciona un libro en la tabla primero.", ok=False)
            return

        ok, msg = eliminar_libro_seguro(libros.libro_id_seleccionado)  # ✅ CAMBIO AQUÍ
        snack(msg, ok=ok)

        if ok:
            limpiar_form()
            refrescar_tabla()

    # Arranque
    refrescar_tabla()

    form = ft.Container(
        padding=15,
        border_radius=12,
        bgcolor="#F7F9FB",
        content=ft.Column(
            controls=[
                ft.Text("CRUD Libros", size=18, weight=ft.FontWeight.BOLD),
                txt_titulo,
                txt_autor,
                txt_categoria_id,
                txt_stock,
                ft.Row(
                    controls=[
                        ft.ElevatedButton("Agregar", on_click=btn_agregar),
                        ft.OutlinedButton("Actualizar", on_click=btn_actualizar),
                        ft.OutlinedButton("Eliminar", on_click=btn_eliminar),
                        ft.TextButton("Limpiar", on_click=lambda e: limpiar_form()),
                    ],
                    wrap=True,
                ),
                info,
            ],
            spacing=10,
        ),
    )

    listado = ft.Container(
        padding=15,
        border_radius=12,
        bgcolor="#F7F9FB",
        content=ft.Column(
            expand=True,
            controls=[
                ft.Row(
                    alignment="spaceBetween",
                    controls=[
                        ft.Text("Listado de libros", size=18, weight=ft.FontWeight.BOLD),
                        ft.Button("Refrescar", on_click=lambda e: refrescar_tabla()),
                    ],
                ),
                ft.Container(content=tabla, expand=True),
            ],
        ),
    )

    return ft.Container(
        padding=20,
        content=ft.Row(
            controls=[form, listado],
            spacing=20,
            alignment="center",
            vertical_alignment="start",
        ),
    )