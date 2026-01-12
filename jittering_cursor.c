#include <windows.h>

int main() {
    POINT p;
    while (1) {
        GetCursorPos(&p);
        SetCursorPos(p.x + 5, p.y);
        Sleep(100);
        SetCursorPos(p.x - 5, p.y);
        Sleep(100);
}
    return 0;
}