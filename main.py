from tkinter import *


class Game:
    def __init__(self):
        self.cup = [['', '', ''] for _ in range(3)]
        self.turn = 'x'
        self.tile = 500 // 3
        self.pieces = []
        self.move = 0
        canvas.bind('<Button-1>', self.put)

    def check_win(self, cup):
        l1, l2, l3, l4, l5 = [], [], [], [], []
        for i in range(3):
            l1.append(cup[i][0])
            l2.append(cup[i][1])
            l3.append(cup[i][2])
            l4.append(cup[i][i])
            l5.append(cup[- i - 1][i])
        l1 = [l1, l2, l3, l4, l5, cup[0], cup[1], cup[2]]
        self.move += 1
        game_over = False
        if ['x', 'x', 'x'] in l1:
            print('x won')
            game_over = True
        elif ['o', 'o', 'o'] in l1:
            print('o won')
            game_over = True
        elif self.move == 9:
            print('draw')
            game_over = True
        if game_over:
            tk.destroy()

    def put(self, evt):
        x, y = evt.x // self.tile, evt.y // self.tile
        if self.cup[y][x] == '':
            self.cup[y][x] = self.turn
            self.turn = 'x' if self.turn == 'o' else 'o'
            self.draw()
            self.check_win(self.cup)

    def draw(self):
        for item in self.pieces:
            canvas.delete(item)
        for y in range(3):
            for x in range(3):
                self.pieces.append(canvas.create_text((2 * x + 1) / 2 * self.tile, (2 * y + 1) / 2 * self.tile,
                                                           text=self.cup[y][x], font=('Courier', 40), fill='orange'))
        canvas.update()


tk = Tk()
tk.title('cross zeros')

canvas = Canvas(tk, width=500, height=500, bg='grey22')
for i in range(500 // 3, 500, 500 // 3):
    canvas.create_line(i, 0, i, 500, fill='red')
    canvas.create_line(0, i, 500, i, fill='red')
canvas.pack()

game = Game()

canvas.mainloop()
