bits 16

global menu_toupper
global button_toupper

global fixmeup0
global fixmeup1

section CODE

; Главное меню (выбор пункта, 0x3374 в файле): Ctrl+Q — выход в DOS. В русской версии и Ctrl+В (та же клавиша,
; что Ctrl+D, код 0x04), как в игре (GAME.EXE, hotkeys.asm).
menu_toupper:
        push    bp
        mov     bp, sp
        push    word [bp+0x6]

fixmeup0: ; far call by absolute direct address
        call    0x1240:0xf ; toupper
        add     sp, byte +0x2
%ifdef RUSSIAN
        cmp     ax, 0x04
        jnz     .done
        mov     ax, 0x11
.done:
%endif
        pop     bp
        retf

; Выбор кнопки клавишей (0xe1:0x41b, вызов toupper в 0x2c78 в файле): нажатая буква (getch через DOS, int 21h
; AH=7 — только символ) сравнивается со строкой горячих клавиш кнопок, она в si вызывающей функции.
; 1. Строчные «р»..«я» (0xe0..0xef) toupper игры переводит неверно (вычитает 0x20) — переводим сами.
; 2. С русской раскладкой (UNIKBD) латинская клавиша даёт русскую букву: на экране переноса персонажа кнопки
;    дисков A..J, а клавиша C даёт «С». Если русской буквы нет среди горячих клавиш, берём латинскую на той же
;    клавише (ЙЦУКЕН -> QWERTY). Русские горячие клавиши (экран создания персонажа: Д, И, П, О) работают как были.
button_toupper:
        push    bp
        mov     bp, sp
        mov     ax, [bp+0x6]
        cmp     ax, 0xe0
        jb      button_call
        cmp     ax, 0xf0
        jae     button_call
        sub     ax, 0x50 ; р..я -> Р..Я
        jmp     button_upper
button_call:
        push    ax
fixmeup1: ; far call by absolute direct address
        call    0x1240:0xf ; toupper
        add     sp, byte +0x2
button_upper:
        cmp     ax, 0x80
        jb      button_done
        cmp     ax, 0xa0
        jae     button_done
        push    si
button_find:
        cmp     byte [si], 0
        jz      button_map
        cmp     [si], al
        jz      button_found
        inc     si
        jmp     button_find
button_map:
        mov     bx, ax
        sub     bl, 0x80
        mov     bl, [cs:bx+qwerty]
        or      bl, bl
        jz      button_found
        mov     al, bl
button_found:
        pop     si
button_done:
        pop     bp
        retf

qwerty: ; А Б В Г Д Е Ж З И Й К Л М Н О П Р С Т У Ф Х Ц Ч Ш Щ Ъ Ы Ь Э Ю Я
        db      'F', 0, 'D', 'U', 'L', 'T', 0, 'P', 'B', 'Q', 'R', 'K', 'V', 'Y', 'J', 'G'
        db      'H', 'C', 'N', 'E', 'A', 0, 'W', 'X', 'I', 'O', 0, 'S', 'M', 0, 0, 'Z'
