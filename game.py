import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "ALOK"

    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é o {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=40,
        height=50,
        color="green"
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.GREEN_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🔫🔫🔫🔫"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você deu BOOYAH."
        else:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.image.opacity = 0.3
            e.control.content.value = "💩💩💩💩"
            e.control.content.size = 40
            mensagem.value = f"Ops!você errou {imagem_correta}. Reviva novamente."
        
        container_alok.on_click = None
        container_kelly.on_click = None
        container_maxin.on_click = None

        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique no {imagem_correta}"

        container_alok.image.opacity = 1.0
        container_alok.on_click = jogar
        container_alok.content.size = 0
        container_alok.content.value = "ALOK"

        container_kelly.image.opacity = 1.0
        container_kelly.on_click = jogar
        container_kelly.content.size = 0
        container_kelly.content.value = "KELLY"

        container_maxin.image.opacity = 1.0
        container_maxin.on_click = jogar
        container_maxin.content.size = 0
        container_maxin.content.value = "MAXIN"
        
        page.update()

    # Container alok
    container_alok = ft.Container(
        content=ft.Text(
            "ALOK",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/alok.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=100,
        height=100,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )
        # container maxin
    container_maxin = ft.Container(
        content=ft.Text(
            "MAXIN",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/maxin.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=100,
        height=100,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container kelly
    container_kelly = ft.Container(
        content=ft.Text(
            "KELLY",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/kelly.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=100,
        height=100,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar,
        # page.bgcolor ="#544040"
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )
    page.bgcolor ="#ba8282"
    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione a imagem certa",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_alok,
                        container_kelly,
                        container_maxin
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)