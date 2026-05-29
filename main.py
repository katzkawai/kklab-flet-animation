import random
from math import pi

import flet as ft


def main(page: ft.Page):
    size = 40
    gap = 6
    duration = 2000

    c1 = ft.Colors.PINK_500
    c2 = ft.Colors.AMBER_500
    c3 = ft.Colors.LIGHT_GREEN_500
    c4 = ft.Colors.DEEP_PURPLE_500
    c5 = ft.Colors.CYAN_500

    all_colors = [
        ft.Colors.AMBER_400,
        ft.Colors.AMBER_ACCENT_400,
        ft.Colors.BLUE_400,
        ft.Colors.BROWN_400,
        ft.Colors.CYAN_700,
        ft.Colors.DEEP_ORANGE_500,
        ft.Colors.CYAN_500,
        ft.Colors.INDIGO_600,
        ft.Colors.ORANGE_ACCENT_100,
        ft.Colors.PINK,
        ft.Colors.RED_600,
        ft.Colors.GREEN_400,
        ft.Colors.GREEN_ACCENT_200,
        ft.Colors.TEAL_ACCENT_200,
        ft.Colors.LIGHT_BLUE_500,
    ]

    parts = [
        # K
        (0, 0, c1),
        (2, 0, c1),
        (0, 1, c1),
        (1, 1, c1),
        (0, 2, c1),
        (0, 3, c1),
        (1, 3, c1),
        (0, 4, c1),
        (2, 4, c1),
        # K
        (4, 0, c2),
        (6, 0, c2),
        (4, 1, c2),
        (5, 1, c2),
        (4, 2, c2),
        (4, 3, c2),
        (5, 3, c2),
        (4, 4, c2),
        (6, 4, c2),
        # L
        (8, 0, c3),
        (8, 1, c3),
        (8, 2, c3),
        (8, 3, c3),
        (8, 4, c3),
        (9, 4, c3),
        (10, 4, c3),
        # a
        (13, 1, c4),
        (14, 1, c4),
        (12, 2, c4),
        (14, 2, c4),
        (12, 3, c4),
        (14, 3, c4),
        (13, 4, c4),
        (14, 4, c4),
        # b
        (16, 0, c5),
        (16, 1, c5),
        (16, 2, c5),
        (17, 2, c5),
        (16, 3, c5),
        (18, 3, c5),
        (16, 4, c5),
        (17, 4, c5),
    ]

    width = 20 * (size + gap)
    height = 5 * (size + gap)

    canvas = ft.Stack(
        width=width,
        height=height,
        animate_scale=duration,
        animate_opacity=duration,
    )

    # spread parts randomly
    for _ in range(len(parts)):
        canvas.controls.append(
            ft.Container(
                animate=duration,
                animate_position=duration,
                animate_rotation=duration,
            )
        )

    def randomize(e):
        random.seed()
        for i in range(len(parts)):
            c = canvas.controls[i]
            part_size = random.randrange(int(size / 2), int(size * 3))
            c.left = random.randrange(0, width)
            c.top = random.randrange(0, height)
            c.bgcolor = all_colors[random.randrange(0, len(all_colors))]
            c.width = part_size
            c.height = part_size
            c.border_radius = random.randrange(0, int(size / 2))
            c.rotate = random.randrange(0, 90) * 2 * pi / 360
        canvas.scale = 5
        canvas.opacity = 0.3
        go_button.visible = True
        again_button.visible = False
        page.update()

    def assemble(e):
        for i, (left, top, bgcolor) in enumerate(parts):
            c = canvas.controls[i]
            c.left = left * (size + gap)
            c.top = top * (size + gap)
            c.bgcolor = bgcolor
            c.width = size
            c.height = size
            c.border_radius = 5
            c.rotate = 0
        canvas.scale = 1
        canvas.opacity = 1
        go_button.visible = False
        again_button.visible = True
        page.update()

    go_button = ft.Button("Go!", on_click=assemble)
    again_button = ft.Button("Again!", on_click=randomize)

    randomize(None)

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.spacing = 30
    page.add(
        ft.SafeArea(
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[canvas, go_button, again_button],
            )
        )
    )


if __name__ == "__main__":
    ft.run(main)
