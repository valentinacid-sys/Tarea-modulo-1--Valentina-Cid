#  Copyright (c) 2025. Diplomado en Inteligencia Artificial Aplicada.

import turtle
import random


def configure_screen():
    screen = turtle.Screen()
    screen.title("Tortuga rebotando")
    screen.setup(640, 480)
    screen.bgcolor("white")
    return screen


def main():
    screen = configure_screen()
    t = turtle.Turtle()
    t.shape("turtle")
    t.fillcolor("red")
    t.penup()

    # límites del área visible
    x_limit = screen.window_width() // 2 - 20
    y_limit = screen.window_height() // 2 - 20

    # posición y dirección inicial
    t.goto(0, 0)
    t.setheading(random.randint(0, 360))  # dirección aleatoria

    speed = 10  # pixeles por movimiento

    def move():
        # mover hacia adelante
        t.forward(speed)

        # obtener posición actual
        x, y = t.position()

        # rebote en bordes horizontales
        if x > x_limit or x < -x_limit:
            t.setheading(180 - t.heading())  # invierte dirección horizontal
        # rebote en bordes verticales
        if y > y_limit or y < -y_limit:
            t.setheading(-t.heading())  # invierte dirección vertical

        # deja un punto cada vez
        t.dot(10)

        # vuelve a llamar a move
        screen.ontimer(move, 100)

    move()
    screen.exitonclick()


if __name__ == "__main__":
    main()
