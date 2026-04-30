#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <conio.h>
#include <windows.h>

#define WIDTH 10
#define HEIGHT 20

int board[HEIGHT][WIDTH];
int score = 0;

void clearScreen() {
    system("cls");
}

void drawBoard() {
    clearScreen();
    for (int i = 0; i < HEIGHT; i++) {
        for (int j = 0; j < WIDTH; j++) {
            printf("%c", board[i][j] ? '#' : '.');
        }
        printf("\n");
    }
    printf("Score: %d\n", score);
}

void initBoard() {
    for (int i = 0; i < HEIGHT; i++) {
        for (int j = 0; j < WIDTH; j++) {
            board[i][j] = 0;
        }
    }
}

void removeLine(int line) {
    for (int i = line; i > 0; i--) {
        for (int j = 0; j < WIDTH; j++) {
            board[i][j] = board[i-1][j];
        }
    }
    score += 10;
}

void checkLines() {
    for (int i = HEIGHT - 1; i >= 0; i--) {
        int full = 1;
        for (int j = 0; j < WIDTH; j++) {
            if (!board[i][j]) full = 0;
        }
        if (full) removeLine(i);
    }
}

int main() {
    srand(time(NULL));
    initBoard();
    
    while (1) {
        drawBoard();
        if (_kbhit()) {
            int key = _getch();
            if (key == 'q') break;
        }
        Sleep(100);
    }
    
    return 0;
}