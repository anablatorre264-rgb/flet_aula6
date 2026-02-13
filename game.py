import flet as ft

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE
    
    # Variável com a imagem certa
    imagem_correta = "Raposa"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é a {imagem_correta} ?",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.BLUE_100
            e.control.image.opacity = 0.3
            e.control.content.value = "😁"
            e.control.content.size = 40
            mensagem.value = "Parabéns, eu sou a raposa!!"
        else:
            e.control.bgcolor = ft.Colors.BROWN_100
            e.control.image.opacity = 0.3
            e.control.content.value = "🙁"
            e.control.content.size = 40
            mensagem.value = f"Ops! Não é a {imagem_correta}! Tente novamente..."
        
        container_raposa.on_click = None
        container_cachorro.on_click = None
        container_cachorro.on_click = None


        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique no {imagem_correta}"

        container_raposa.image.opacity = 1.0
        container_raposa.on_click = jogar
        container_raposa.content.size = 0
        container_raposa.content.value = "Raposa"

        container_cachorro.image.opacity = 1.0
        container_cachorro.on_click = jogar
        container_cachorro.content.size = 0
        container_cachorro.content.value = "Cachorro"
        
        container_panda.image.opacity = 1.0
        container_panda.on_click = jogar
        container_panda.content.size = 0
        container_panda.content.value = "Panda"
        
        page.update()

    # Container GATO
    container_raposa = ft.Container(
        content=ft.Text(
            "Raposa",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/raposa.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container CACHORRO
    container_cachorro = ft.Container(
        content=ft.Text(
            "Cachorro",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/zaza.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container PANDA
    container_panda = ft.Container(
        content=ft.Text(
            "Panda",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/panda.webp",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )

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
                        container_raposa,
                        container_cachorro,
                        container_panda
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    wrap=True
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)