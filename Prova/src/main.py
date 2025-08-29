import flet as ft

def main(page: ft.Page):
    page.title = "Login"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 20
    page.bgcolor = "#f0f4f8"
    
    main_container = ft.Column(
        [
            ft.Container(
                content=ft.Image(
                    src="https://lh4.googleusercontent.com/proxy/xbJiOaCzBbsOY7Unjf_O2IlXBstLXYXqCOST8gY3Q9wTRZI2R9DM3Um29cLImec_5bE1xWmFVo36Uhtgc6qSrwrxqZSrx8a3eJiKhZ8a3pw9QZxoHD9KRqwYw8qmqrkg8_lOUFOF4sF0PHbavf8",
                    width=400,
                    height=200,
                    fit=ft.ImageFit.COVER,
                ),
                border_radius=ft.border_radius.only(top_left=15, top_right=15),
                clip_behavior=ft.ClipBehavior.HARD_EDGE,
            ),
            
            ft.Container(
                width=400,
                padding=ft.padding.all(40),
                bgcolor=ft.Colors.WHITE,
                border_radius=ft.border_radius.only(bottom_left=15, bottom_right=15),
                content=ft.Column(
                    [
                        ft.Text(
                            "LOGIN",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.BLUE_800,
                            text_align=ft.TextAlign.CENTER
                        ),
                        ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                        
                        ft.Text(
                            "E-mail",
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.BLUE_800
                        ),
                        ft.TextField(
                            value="breno@breno.com",
                            border_color=ft.Colors.BLUE_700,
                            focused_border_color=ft.Colors.BLUE_700,
                            text_size=14,
                            height=40,
                            content_padding=10
                        ),
                        ft.Divider(height=15, color=ft.Colors.TRANSPARENT),
                        
                        ft.Text(
                            "Senha",
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.BLUE_800
                        ),
                        ft.TextField(
                            value="123456",
                            password=True,
                            can_reveal_password=True,
                            border_color=ft.Colors.BLUE_700,
                            focused_border_color=ft.Colors.BLUE_700,
                            text_size=14,
                            height=40,
                            content_padding=10
                        ),
                        ft.Divider(height=25, color=ft.Colors.TRANSPARENT),
                        
                        ft.ElevatedButton(
                            content=ft.Row(
                                [
                                    ft.Image(
                                        src="https://agenciapnz.com/wp-content/uploads/Logo-Google-G.png",
                                        width=20,
                                        height=20,
                                    ),
                                    ft.Text(
                                        "Logar com o Google",
                                        size=14,
                                        weight=ft.FontWeight.W_600,
                                        color=ft.Colors.BLACK
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                                spacing=10
                            ),
                            style=ft.ButtonStyle(
                                bgcolor=ft.Colors.WHITE,
                                side=ft.BorderSide(1, ft.Colors.GREY_400),
                                padding=15,
                                overlay_color=ft.Colors.TRANSPARENT
                            ),
                            width=320
                        ),
                        ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                        
                        ft.ElevatedButton(
                            content=ft.Row(
                                [
                                    ft.Icon(
                                        name=ft.Icons.APPLE,
                                        color=ft.Colors.WHITE,
                                        size=20
                                    ),
                                    ft.Text(
                                        "Logar com a Apple",
                                        size=14,
                                        weight=ft.FontWeight.W_600,
                                        color=ft.Colors.WHITE
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.CENTER,
                                spacing=10
                            ),
                            style=ft.ButtonStyle(
                                bgcolor=ft.Colors.BLACK,
                                padding=15,
                                overlay_color=ft.Colors.TRANSPARENT
                            ),
                            width=320
                        ),
                        ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                        
                        ft.ElevatedButton(
                            content=ft.Text(
                                "Fazer Login",
                                size=16,
                                weight=ft.FontWeight.W_600,
                                color=ft.Colors.WHITE
                            ),
                            style=ft.ButtonStyle(
                                bgcolor=ft.Colors.BLUE_700,
                                padding=15,
                                overlay_color=ft.Colors.TRANSPARENT
                            ),
                            width=320
                        ),
                        ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                        
                        ft.TextButton(
                            content=ft.Text(
                                "Crie sua conta com e-mail aqui",
                                size=14,
                                color=ft.Colors.BLUE_700,
                                weight=ft.FontWeight.W_500
                            )
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0
    )
    
    page.add(
        ft.Row(
            [main_container],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

ft.app(target=main)