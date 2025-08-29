import flet as ft

def main(page: ft.Page):
    page.title = "Todo App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.padding = 0
    page.bgcolor = "#FAFAFA"
    
    main_container = ft.Container(
        width=550,
        margin=ft.margin.only(top=50),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=10,
            color=ft.Colors.BLACK12,
            offset=ft.Offset(0, 2)
        ),
        border_radius=8,
        bgcolor=ft.Colors.WHITE,
        content=ft.Column(
            [
                ft.Container(
                    padding=ft.padding.all(20),
                    content=ft.Text(
                        "Todos",
                        size=24,
                        weight=ft.FontWeight.NORMAL,
                        color=ft.Colors.GREY_700,
                        text_align=ft.TextAlign.CENTER,
                        width=500
                    ),
                    alignment=ft.alignment.center
                ),
                
                ft.Container(
                    padding=ft.padding.only(left=20, right=20, bottom=20),
                    content=ft.Row(
                        [
                            ft.TextField(
                                hint_text="Whats needs to be done?",
                                border_color=ft.Colors.GREY_400,
                                focused_border_color=ft.Colors.BLUE_700,
                                text_size=14,
                                height=45,
                                content_padding=12,
                                expand=True,
                                filled=True,
                                fill_color=ft.Colors.GREY_50
                            ),
                            ft.IconButton(
                                icon=ft.Icons.ADD,
                                icon_color=ft.Colors.WHITE,
                                bgcolor=ft.Colors.BLUE_700,
                                width=45,
                                height=45,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=5)
                                )
                            )
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ),
                
                ft.Container(
                    padding=ft.padding.only(left=20, right=20, bottom=15),
                    content=ft.Row(
                        [
                            ft.Container(
                                border=ft.border.only(bottom=ft.BorderSide(2, ft.Colors.BLUE_700)),
                                content=ft.Text(
                                    "all",
                                    size=14,
                                    weight=ft.FontWeight.W_500,
                                    color=ft.Colors.BLUE_700,
                                )
                            ),
                            ft.Text(
                                "active",
                                size=14,
                                color=ft.Colors.GREY_600,
                            ),
                            ft.Text(
                                "completed",
                                size=14,
                                color=ft.Colors.GREY_600,
                            )
                        ],
                        spacing=20
                    )
                ),
                
                ft.Container(
                    padding=ft.padding.only(left=15, right=15),
                    content=ft.Column(
                        [
                            ft.Container(
                                padding=ft.padding.all(10),
                                content=ft.Row(
                                    [
                                        ft.Checkbox(
                                            value=False,
                                            check_color=ft.Colors.BLUE_700,
                                            active_color=ft.Colors.TRANSPARENT,
                                            fill_color=ft.Colors.WHITE,
                                            overlay_color=ft.Colors.BLUE_700,
                                        ),
                                        ft.Text(
                                            "Create Flet app",
                                            size=16,
                                            color=ft.Colors.BLACK87,
                                            expand=True
                                        ),
                                        ft.Row(
                                            [
                                                ft.IconButton(
                                                    icon=ft.Icons.EDIT,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Edit",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                ),
                                                ft.IconButton(
                                                    icon=ft.Icons.DELETE_OUTLINE,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Delete",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                )
                                            ],
                                            spacing=5
                                        )
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                                )
                            ),
                            ft.Divider(height=1, color=ft.Colors.GREY_200),
                            
                            ft.Container(
                                padding=ft.padding.all(10),
                                content=ft.Row(
                                    [
                                        ft.Checkbox(
                                            value=False,
                                            check_color=ft.Colors.BLUE_700,
                                            active_color=ft.Colors.TRANSPARENT,
                                            fill_color=ft.Colors.WHITE,
                                            overlay_color=ft.Colors.BLUE_700,
                                        ),
                                        ft.Text(
                                            "Final touches",
                                            size=16,
                                            color=ft.Colors.BLACK87,
                                            expand=True
                                        ),
                                        ft.Row(
                                            [
                                                ft.IconButton(
                                                    icon=ft.Icons.EDIT,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Edit",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                ),
                                                ft.IconButton(
                                                    icon=ft.Icons.DELETE_OUTLINE,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Delete",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                )
                                            ],
                                            spacing=5
                                        )
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                                )
                            ),
                            ft.Divider(height=1, color=ft.Colors.GREY_200),
                            
                            ft.Container(
                                padding=ft.padding.all(10),
                                content=ft.Row(
                                    [
                                        ft.Checkbox(
                                            value=False,
                                            check_color=ft.Colors.BLUE_700,
                                            active_color=ft.Colors.TRANSPARENT,
                                            fill_color=ft.Colors.WHITE,
                                            overlay_color=ft.Colors.BLUE_700,
                                        ),
                                        ft.Text(
                                            "Deploy app",
                                            size=16,
                                            color=ft.Colors.BLACK87,
                                            expand=True
                                        ),
                                        ft.Row(
                                            [
                                                ft.IconButton(
                                                    icon=ft.Icons.EDIT,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Edit",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                ),
                                                ft.IconButton(
                                                    icon=ft.Icons.DELETE_OUTLINE,
                                                    icon_color=ft.Colors.GREY_600,
                                                    icon_size=18,
                                                    tooltip="Delete",
                                                    style=ft.ButtonStyle(
                                                        padding=ft.padding.all(5)
                                                    )
                                                )
                                            ],
                                            spacing=5
                                        )
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                                )
                            )
                        ],
                        spacing=0
                    )
                ),
                
                ft.Container(
                    padding=ft.padding.all(15),
                    border=ft.border.only(top=ft.BorderSide(1, "#E0E0E0")),
                    content=ft.Row(
                        [
                            ft.Text(
                                "3 active item(s) left",
                                size=14,
                                color=ft.Colors.GREY_600,
                            ),
                            ft.TextButton(
                                content=ft.Text(
                                    "Clear completed",
                                    size=14,
                                    color=ft.Colors.BLUE_700, 
                                    weight=ft.FontWeight.W_500
                                )
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                )
            ],
            spacing=0
        )
    )
    
    page.add(
        ft.Column(
            [main_container],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )
    )

ft.app(target=main)