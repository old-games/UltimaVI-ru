add_functions = {
    'END.EXE': {
    },
    'GAME.EXE': {
        # FIXME switch to global names in asm files — что я здесь имел в виду?
        'putch': (0x464, 0x33d3, 0x24e),
        'putch_impl': (0x464, 0x2efa, 0x3e4),
        'gets': (0x464, 0x2d3a, 0xcf),
        'get_character_name': (0xecb, 0xa0, 0x76),
        'parse_statement': (0xecb, 0x1c45, 0xbc),
        'tolower': (0x2ce3, 2, 0x31),
        'toupper': (0x2ce6, 3, 0x31),
    },
    'INSTALL.EXE': {
    },
    'U.EXE': {
    },
}


# Дальние вызовы (call far с релокацией сегмента), перенаправляемые на функции из code_block:
# смещение инструкции в файле → (asm-файл, метка, прежний адрес seg:off — для проверки).
redirect_calls = {
    'GAME.EXE': {
        0x9a82: ('hotkeys', 'hotkey_toupper', (0x2ce6, 0x3)),  # toupper в обработчике событий 0x464:0x1d59
        0x7298: ('hotkeys', 'command_getch', (0x464, 0x2a59)),  # цикл команд A B C D G L M R T U
        0x7739: ('hotkeys', 'yes_no_getch', (0x464, 0x2a59)),  # вопросы «да/нет»: getch, затем 'Y'/'N'
        0x7927: ('hotkeys', 'yes_no_getch', (0x464, 0x2a59)),
        0x7964: ('hotkeys', 'yes_no_getch', (0x464, 0x2a59)),
        0x1cefc: ('hotkeys', 'yes_no_getch', (0x464, 0x2a59)),
        0x27b50: ('hotkeys', 'yes_no_getch', (0x464, 0x2a59)),
        0x144c0: ('hotkeys', 'conversation_getch', (0x464, 0x2a59)),  # диалоги: ввод символа (0xfc)
        0x1453e: ('hotkeys', 'conversation_getch', (0x464, 0x2a59)),  # диалоги: ввод символа (0xfa)
        0x145a7: ('hotkeys', 'conversation_getch', (0x464, 0x2a59)),  # диалоги: choice (0xf8)
        0x7752: ('hotkeys', 'yes_no_echo', (0x464, 0x3643)),  # printf("%c\n", Y/N) после вопросов «да/нет»
        0x7940: ('hotkeys', 'yes_no_echo', (0x464, 0x3643)),
        0x797d: ('hotkeys', 'yes_no_echo', (0x464, 0x3643)),
        # Название предмета: форма `/` или `\` по количеству в стопке, а не по последнему напечатанному числу.
        0x63c8: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x6453: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x11cf0: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x11fa0: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1228d: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x153cd: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x15a5e: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x15d0b: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x16378: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x16562: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x174e4: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x178c8: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x179ef: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x17e79: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x18389: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1a338: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1a375: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1d15d: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1fe35: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x1ffc2: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20270: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20326: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20557: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x2056b: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x205b5: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20b45: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20b77: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20e4c: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20f26: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x20fdb: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x2106b: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x23230: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x238aa: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x23aca: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x23b6c: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x241a5: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x24643: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x24b4c: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x2500b: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x254fb: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x25a86: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x26529: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x28ecf: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        0x2da0d: ('quantity', 'object_name', (0x94c, 0x3c9c)),
        # Осмотр и обыск: количество после названия в русской версии — «золотые монеты (20)».
        0x23523: ('quantity', 'look_quantity', (0x464, 0x3643)),  # printf("%d ", количество) в 0x234d1
        0x238b0: ('quantity', 'look_print_name', (0x464, 0x3643)),  # printf(название)
        0x23ad0: ('quantity', 'look_print_name', (0x464, 0x3643)),  # printf(название)
        0x23b72: ('quantity', 'look_print_name', (0x464, 0x3643)),  # printf(название)
        0x24649: ('quantity', 'look_print_name', (0x464, 0x3643)),  # printf(название)
    },
    # Ответы установщика русскими буквами: toupper после getch в каждом вопросе.
    'INSTALL.EXE': {
        0x15d9: ('keys', 'disk_toupper', (0x4ee, 0x6)),  # жёсткий диск (Ж) или дискета (Д): H/F
        0x1642: ('keys', 'drive_toupper', (0x4ee, 0x6)),  # буква жёсткого диска
        0x16a6: ('keys', 'drive_toupper', (0x4ee, 0x6)),  # буква дисковода
        0x17d1: ('keys', 'yes_no_toupper', (0x4ee, 0x6)),  # «Сделано ли всё это?»
        0x1a4a: ('keys', 'yes_no_toupper', (0x4ee, 0x6)),  # «Всё равно установить драйвер?»
        0x1b41: ('keys', 'yes_no_toupper', (0x4ee, 0x6)),  # мышь
        0x2051: ('keys', 'yes_no_toupper', (0x4ee, 0x6)),  # «Всё верно?»
        0x1cfa: ('keys', 'option_toupper', (0x4ee, 0x6)),  # порт AdLib (а..г)
        0x1d84: ('keys', 'option_toupper', (0x4ee, 0x6)),  # порт CMS (а..е)
        0x1e0e: ('keys', 'option_toupper', (0x4ee, 0x6)),  # порт Covox (а..г)
        0x1e98: ('keys', 'option_toupper', (0x4ee, 0x6)),  # порт Innovation (а..г)
    },
    'U.EXE': {
        0x3374: ('keys', 'menu_toupper', (0x1240, 0xf)),  # главное меню: Ctrl+В — выход, как Ctrl+Q
        0x2c78: ('keys', 'button_toupper', (0x1240, 0xf)),  # выбор кнопки клавишей (0xe1:0x41b), все экраны
    },
}


def russian_plural(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


# Массивы строк фиксированной ширины char[count][size]. Массив переносится в конец DS с ячейками new_size,
# в коде правятся ширина (size_refs, imm16) и адрес начала (base_refs, imm16 смещение в DS). Если у копии
# есть units, к элементу i добавляется ' ' + форма слова для числа i, и для каждой копии делается свой массив.
string_arrays = {
    'END.EXE': [
        {
            # char numbers[30][13] — "zero" ... "twenty-nine": mov dx, 13; mul dx; add ax, 0x258; ... strcpy.
            # Затем strcat(" year") и strcat("s"), если не 1, — эти суффиксы в переводе пустые, а годы, месяцы
            # и дни берутся из своих массивов уже с правильной формой. Приёмники — буферы по 64 байта.
            'offset': 34712, 'count': 30, 'size': 13, 'new_size': 32,
            'size_refs': [8507, 8575, 8655],
            'copies': [
                {'base_refs': [8512], 'units': ('год', 'года', 'лет')},
                {'base_refs': [8580], 'units': ('месяц', 'месяца', 'месяцев')},
                {'base_refs': [8660], 'units': ('день', 'дня', 'дней')},
            ],
        },
    ],
    'U.EXE': [
        {
            # char classes[9][9] — классы Ultima 4/5 при переносе персонажа ("Mage" ... "Shepherd", "Avatar"):
            # mov dx, 9; mul dx; add ax, 0x40c; strcpy в буфер DS:0x5962 (17 байт до флага 0x5973).
            # «Ремесленник» (Tinker) в 8 байт не помещался и оставался английским.
            'offset': 92060, 'count': 9, 'size': 9, 'new_size': 12,
            'size_refs': [0x40f5],
            'copies': [{'base_refs': [0x40fa]}],
        },
    ],
}

# (файл, смещение) -> максимальный размер строки вместе с нулём.
fixed_size_strings = {
    (binary, a['offset'] + a['size']*i): a['new_size'] - max(
        (1 + len(u.encode('cp866')) for c in a['copies'] for u in c.get('units', ())), default=0
    )
    for binary, arrays in string_arrays.items() for a in arrays for i in range(a['count'])
}

# Строки-хвосты других строк (см. tail_strings в tools/strings.py): на их месте лежит перевод строки, в которую они
# входят, поэтому перевод хвоста всегда переносится в конец DS, даже если короче оригинала.
tail_strings = {
    ('GAME.EXE', 204513),  # 'Trap' внутри 'Detect Trap'
    ('GAME.EXE', 204169),  # 'S' (юг в координатах секстанта) внутри служебной 'AS'
}

# Строки с двумя формами: перевод «первая|вторая» (без «|» вторая = первая) кладётся в конец DS как
# «первая\0вторая\0», ссылки переписываются. Так и в английской сборке патча (обе формы — английская строка).
# Время суток: первая форма — $T («Доброго утра»), вторая — $V («этим утром», см. patch_GAME).
two_form_strings = {
    ('GAME.EXE', 202662),  # morning
    ('GAME.EXE', 202670),  # afternoon
    ('GAME.EXE', 202680),  # evening
}


def replace(d, a, c):
    d[a:a+len(c)] = c


def patch_U(d):
    # Ширина текста "Outside, a chill wind rises...".
    assert d[0xb750] == 0x28
    assert d[0xb762] == 0xea
    d[0xb750] -= 4
    d[0xb762] += 8

    # И высота: окно было в одну строку, русская фраза в неё не влезает — от неё оставалась только вторая строка.
    # Верх окна ([0x6090]) на 4 пикселя выше, высота ([0x607e]) на строку больше, как у фраз ниже.
    assert d[0xb756] == 0xa5
    assert d[0xb768] == 0x07
    d[0xb756] -= 4
    d[0xb768] += 8

    # Высота текста "At first the plain is still. Then a hundred voices ".
    assert d[0xcda2] == 0xa0
    assert d[0xcdb4] == 0x1f
    d[0xcda2] -= 4
    d[0xcdb4] += 8

    # Высота текста "Friendly faces vault from a newborn moongate, while a "
    assert d[0xd23f] == 0xa0
    assert d[0xd251] == 0x1f
    d[0xd23f] -= 4
    d[0xd251] += 8

    #d[0x69d4] = 0xeb

    #d[0x3369] = 0x90
    #d[0x336a] = 0x90

    #d[0xb431] = 0x90
    #d[0xb432] = 0x90

    #d[0x9a3e] = 0x90
    #d[0x9a3d] = 0x90

    #d[0x8c1b] = 0xeb

    """ One of these used in transfer character
    d[0xd7fb] = 0xeb

    d[0x36fa] = 0xeb

    d[0x2c70] = 0xeb
    """

    # Ввод русских букв.
    assert set(d[0x1a5cb:0x1a64b]) == {0}
    alpha = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    six = alpha[:6]
    assert len(set(alpha)) == 33
    for letter in alpha:
        code = ord(letter.encode('cp866'))
        d[0x1a5cb+code-0x80] |= 8
    for letter in alpha.upper():
        code = ord(letter.encode('cp866'))
        d[0x1a5cb+code-0x80] |= 4
    for letter in six + six.upper():
        code = ord(letter.encode('cp866'))
        d[0x1a5cb+code-0x80] |= 0x10

    # Return code is word.
    assert d[0x2a91] == 0x8a
    d[0x2a91] = 0x8b

    # Use word.
    assert d[0x2afc] == 0x98
    d[0x2afc] = 0x90

    # Пол персонажа хранится в DS:0x5a46 буквой ('F'/'M') или словом ("Female"/"Male", переводятся),
    # и везде игра проверяет только первый символ на 'F'. После перевода слов на "Жен"/"Муж" женский пол
    # не распознаётся. Вместо сравнения проверяем бит 3 первого символа: он сброшен у 'F' (0x46) и 'Ж' (0x86)
    # и установлен у 'M' (0x4d) и 'М' (0x8c). Поэтому перевод слова для женского пола должен начинаться
    # с 'Ж', для мужского — с 'М'.
    test_female = b'\xf6\x06\x46\x5a\x08' # test byte [0x5a46], 8

    # Портрет и запись пола в сохранение: cmp byte [0x5a46], 'F' -> test.
    for a in (0x4da4, 0x5abd):
        assert d[a:a+5] == b'\x80\x3e\x46\x5a\x46'
        replace(d, a, test_female)

    # Переключение пола на итоговом экране: 'F' -> "Male", 'M' -> "Female".
    assert d[0x458f:0x459f] == bytes.fromhex('a0465a983d460074193d4d007402eb22')
    replace(d, 0x458f, test_female + bytes.fromhex(
        '741b'          # jz male (0x45b1)
        'eb07'          # jmp female (0x459f)
    ).ljust(11, b'\x90'))

    # Ответ на вопрос "Мужчина ты иль женщина?": принимаем M/F и М/Ж, строчные тоже.
    assert d[0x5d60:0x5d88] == bytes.fromhex('a0465a98509a0f0040124444a2465a803e465a4d740b803e465a4674040bf675c20bf67503e957ff')
    replace(d, 0x5d60, bytes.fromhex(
        'a1465a'        # mov ax, [0x5a46]  ; ah = 0 из терминатора, без cbw, иначе toupper ломается на >= 0x80
        '90'            # nop
        '50'            # push ax
        '9a0f004012'    # lcall toupper (релокация, не трогаем)
        '59'            # pop cx
        'a2465a'        # mov [0x5a46], al
        '0bf6'          # or si, si
        '7412'          # jz back (0x5d84)
        '3c4d7412'      # cmp al, 'M' ; je ok (0x5d88)
        '3c46740e'      # cmp al, 'F' ; je ok
        '3c8c740a'      # cmp al, 'М' ; je ok
        '3c8675c1'      # cmp al, 'Ж' ; jne ask_again (0x5d43)
        'eb04'          # jmp ok
        'e958ff'        # back: jmp 0x5cdf
    ))

    # Имя героя — до 11 символов вместо 13: в списке отряда GAME.EXE здоровье стоит на строке имени (см. patch_GAME),
    # и более длинное имя его затирает.
    for offset in (0x492e, 0x5cf8):
        assert d[offset:offset+13] == bytes.fromhex('b80d0050b8305a509a8a02e100')
        replace(d, offset+1, b'\x0b')

    # Выбор кнопки клавишей (0xe1:0x41b): символ строки горячих клавиш расширялся со знаком (cbw) и не совпадал
    # с русской буквой. Сравниваем байты: cmp al, [bp-6]; nop.
    assert d[0x2c8c:0x2c94] == bytes.fromhex('8a00983b46fa7506')
    replace(d, 0x2c8e, bytes.fromhex('3a46fa90'))

    # Экран создания персонажа: горячие клавиши "SPTA\x1b" (Sex, Portrait, conTinue, Abort, Esc) -> Д, И, П, О, Esc
    # ("Другой пол", "Другое изображение", "Продолжить", "ESC-отмена"; буквы выделены на картинках кнопок в СП).
    # Порядок букв = порядок кнопок.
    assert d[0x167f3:0x167f9] == b'SPTA\x1b\x00'
    replace(d, 0x167f3, 'ДИПО'.encode('cp866'))
    # Кнопки этого экрана выровнены по правому краю: структуры по 14 байт DS:0x58fe.., +6 правый x (общий),
    # +8 левый x, +0xa/+0xc верх/низ. Картинки русских кнопок (VELLUM1.SHP 3, 18, 16 или 1, 4 в graphics/): видимая
    # ширина 74, 131, 82 или 60, 85 (у 16 и 4 последний столбец прозрачный) — правый край 188 вместо 151, левые края
    # 189 - видимая ширина. Правый x заодно правая граница области клика. Перерисовали кнопку — пересчитать её край.
    assert d[0x4a40:0x4a43] == bytes.fromhex('b89700')
    replace(d, 0x4a40, bytes.fromhex('b8bc00'))  # mov ax, 188
    for offset, field, old, new in ((0x4a4f, 0x5906, 94, 115), (0x4a55, 0x5914, 62, 58), (0x4a61, 0x5930, 80, 104)):
        assert d[offset:offset+6] == b'\xc7\x06' + field.to_bytes(2, 'little') + old.to_bytes(2, 'little')
        replace(d, offset+4, new.to_bytes(2, 'little'))
    # Третья кнопка зависит от режима (аргумент [bp+6]): после переноса персонажа из Ultima 4/5 — «Перенос»
    # (картинка 1, буква 'T'), иначе «Продолжить» (картинка 16, буква 'C'). Букву ставим 'П' в обоих случаях,
    # а левый край — по ширине своей картинки: 189 - 60 = 129 и 189 - 82 = 107. Выбор режима переписан плотнее,
    # чтобы в него вошла и запись левого края; прежняя запись ([0x5922] = 86 в 0x4a5b) не нужна.
    assert d[0x49d1:0x49ed] == bytes.fromhex('837e0600740cc606650454c746ee0100eb0ac606650443c746ee1000')
    replace(d, 0x49d1, bytes.fromhex(
        'c60665048f'    # mov byte [0x465], 'П'
        'b86b00'        # mov ax, 107
        'b91000'        # mov cx, 16
        '837e0600'      # cmp word [bp+6], 0
        '7404'          # je store
        'b081'          # mov al, 129
        'b101'          # mov cl, 1
        '894eee'        # store: mov [bp-0x12], cx  ; номер картинки
        'a32259'        # mov [0x5922], ax           ; левый край
        '90'            # nop
    ))
    assert d[0x4a5b:0x4a61] == bytes.fromhex('c70622595600')
    replace(d, 0x4a5b, b'\x90' * 6)

    # И выбор действия по букве: принимаем и латинские, и русские.
    assert d[0x4e0f:0x4e3e] == bytes.fromhex(
        '8a8763049889 46ec8b46ec3d500074257f113d1b0074363d410074313d430074 24eb2f3d530074073d54007418eb23'.replace(' ', '')
    )
    replace(d, 0x4e0f, bytes.fromhex(
        '8a876304'      # mov al, [bx+0x463]
        '3c847427'      # cmp al, 'Д' ; je new_sex (0x4e3e)
        '3c537423'      # cmp al, 'S' ; je new_sex
        '3c887425'      # cmp al, 'И' ; je portrait (0x4e44)
        '3c507421'      # cmp al, 'P' ; je portrait
        '3c8f742d'      # cmp al, 'П' ; je continue (0x4e54)
        '3c547429'      # cmp al, 'T' ; je continue
        '3c437425'      # cmp al, 'C' ; je continue
        '3c8e7429'      # cmp al, 'О' ; je abort (0x4e5c)
        '3c417425'      # cmp al, 'A' ; je abort
        '3c1b7421'      # cmp al, Esc ; je abort
        'eb24'          # jmp next (0x4e61)
    ).ljust(0x2f, b'\x90'))

    # Экран переноса персонажа, сравнение характеристик (0x45c2): кнопки «Новое имя», «Другой пол», «Продолжить»,
    # «ESC-отмена» — горячие клавиши "NSCA\x1b" -> И, Д, П, О, Esc (буквы выделены на картинках кнопок 2, 3, 16, 4).
    assert d[0x167ed:0x167f3] == b'NSCA\x1b\x00'
    replace(d, 0x167ed, 'ИДПО'.encode('cp866'))
    # Выбор действия по букве: и латинские, и русские. Переходы на обработчики (0x4908 имя, 0x4940 пол, 0x49a3
    # отмена) дальние, поэтому «продолжить» (si = di = 1) и «отмена» — здесь же, в конце блока.
    assert d[0x48cd:0x4908] == bytes.fromhex(
        '8a875d04988946fc8b46fc3d430074227f133d1b007503e9bc003d41007503e9b400e9b6003d4e0074113d53007444e9a900'
        'be0100bf0100e9a000'
    )
    replace(d, 0x48cd, bytes.fromhex(
        '8a875d04'      # mov al, [bx+0x45d]
        '3c8f7426'      # cmp al, 'П' ; je continue (0x48fb)
        '3c437422'      # cmp al, 'C' ; je continue
        '3c88742b'      # cmp al, 'И' ; je name (0x4908)
        '3c4e7427'      # cmp al, 'N' ; je name
        '3c84745b'      # cmp al, 'Д' ; je sex (0x4940)
        '3c537457'      # cmp al, 'S' ; je sex
        '3c8e740b'      # cmp al, 'О' ; je abort (0x48f8)
        '3c417407'      # cmp al, 'A' ; je abort
        '3c1b7403'      # cmp al, Esc ; je abort
        'e9b000'        # jmp next (0x49a8)
        'e9a800'        # abort: jmp 0x49a3
        'be0100'        # continue: mov si, 1
        'bf0100'        # mov di, 1
        'e9a400'        # jmp next
    ).ljust(0x3b, b'\x90'))

    # Подписи характеристик («Имя» … «Уровень») печатаются по правому краю в окне x = 30..76 (левый край окна
    # [0x5a28], правый [0x5a26] - 0xd6). «Уровень» шире окна и обрезался до «Уровен». Сдвигаем левый край окна
    # таблицы (и заголовка, [0x59b2]) на 8 влево, до 22, а отступы колонок от него — на 8 больше, так что колонка
    # «Ультима 4» остаётся в x = 83. Колонку «Ультима 6» — ещё на 4 вправо (x = 168): класс Ultima 4
    # «Ремесленник» доходит до 163 и сливался с «Аватар».
    assert d[0x45e5:0x45e8] == bytes.fromhex('b81e00')
    replace(d, 0x45e5, bytes.fromhex('b81600'))  # mov ax, 22
    # (смещение инструкции, её байты, где в ней отступ, прибавка): «Ультима 4» — +0x35 от края, «Ультима 6» —
    # +0x86 от края (значения: +0x35, затем +0x20 и +0x31).
    for offset, old, at, delta in (
        (0x4390, '8306285a35', 4, 8),  # add word [0x5a28], 0x35 — колонка «Ультима 4»
        (0x4483, '8306285a31', 4, 4),  # add word [0x5a28], 0x31 — колонка «Ультима 6»
        (0x44e7, '812e285a8600', 4, 12),  # sub word [0x5a28], 0x86 — возврат края после значений
        (0x47bb, '053500', 1, 8),  # заголовок «Ультима 4»: [0x59b2] + 0x35
        (0x47fc, '058600', 1, 12),  # заголовок «Ультима 6»: [0x59b2] + 0x86
        (0x4916, '058600', 1, 12),  # ввод нового имени в колонке «Ультима 6»: [0x5a28] + 0x86
    ):
        assert d[offset:offset+len(old)//2] == bytes.fromhex(old)
        d[offset+at] += delta

    # Кнопки этого экрана (структуры DS:0x58fe.., см. экран создания) стояли в ряд под таблицей, x = 28..292, по
    # ширине английских картинок. Русские «Новое имя», «Другой пол», «Продолжить», «ESC-отмена» (VELLUM1.SHP 2, 3,
    # 16, 4; видимая ширина 74, 74, 82, 85) вместе шире ряда и налезали друг на друга. Ставим их столбцом у правого
    # края (x = 292), по правому краю, напротив строк «Класс»..«Уровень» — там в колонках только короткие числа:
    # верх 123 + 17*i, высота 16 (последняя — 174..189, как раньше), левый край 293 - видимая ширина.
    assert d[0x4606:0x4654] == bytes.fromhex(
        'b8ae00a33259a32459a31659a30859b8bd00a33459a32659a31859a30a59c70606591c00c70614595f00c70622599a00'
        'c7063059dd00c70604595d00c70612599800c7062059db00c7062e592401'
    )
    replace(d, 0x4606, bytes.fromhex(
        'bbfe58'        # mov bx, 0x58fe
        'b87b00'        # mov ax, 123
        'c747062401'    # next: mov word [bx+6], 292  ; правый край
        '89470a'        # mov [bx+0xa], ax            ; верх
        '040f'          # add al, 15
        '89470c'        # mov [bx+0xc], ax            ; низ
        '0402'          # add al, 2
        '83c30e'        # add bx, 14
        '80fb36'        # cmp bl, 0x36  ; до структуры 0x5936 (копия кнопки ESC — ниже, как в оригинале)
        '75e9'          # jne next
        'c7060659db00'  # mov word [0x5906], 219  ; «Новое имя»
        'c7061459db00'  # mov word [0x5914], 219  ; «Другой пол»
        'c7062259d300'  # mov word [0x5922], 211  ; «Продолжить»
        'c7063059d000'  # mov word [0x5930], 208  ; «ESC-отмена»
    ).ljust(0x4e, b'\x90'))

    # Экран переноса персонажа: кнопка ESC стоит в x = 221, а окно ряда кнопок режет рисование по x = 292 —
    # английская картинка шириной 72, русская «ESC-отмена» 85, от неё оставалось «ESC-отмен». Ставим кнопку в
    # x = 208 (292 - 85 + 1). Перед ней — кнопки дисков A, B, … по 17 пикселей с x = 31 (не больше 11, по числу
    # дисков в DOS); одиннадцатая, K (201..216), налезла бы на ESC, поэтому показываем не больше 10 (A–J).
    assert d[0x51c6:0x51ca] == bytes.fromhex('c707dd00')
    replace(d, 0x51c6, bytes.fromhex('c707d000'))  # mov word [bx], 208
    assert d[0x5194:0x5197] == bytes.fromhex('83fe0b')
    replace(d, 0x5194, bytes.fromhex('83fe0a'))  # cmp si, 10

    # Цыганка: ответы А/Б (в том числе строчные — после toupper) вместо только латинских A/B.
    assert d[0x6a70:0x6a82] == bytes.fromhex('807eff417406807eff4275e7807eff41750e')
    replace(d, 0x6a70, bytes.fromhex(
        '3c41740e'      # cmp al, 'A' ; je answer_a (0x6a82)
        '3c80740a'      # cmp al, 'А' ; je answer_a
        '3c427414'      # cmp al, 'B' ; je answer_b (0x6a90)
        '3c817410'      # cmp al, 'Б' ; je answer_b
        'ebe1'          # jmp ask_again (0x6a63)
    ))

    # FIXME
    0x13e68
    0x13e75
    0x13e82
    0x13f4a
    0x13f6b
    0x13f7c


def patch_INSTALL(d):
    # Итог настроек, «Music:  Creative Music System (I/O port 220)»: в оригинале после порта печатается конец строки
    # (putch(0) — строка выводится по центру), а потом «)», и скобка уходит на следующую строку, к «Is this correct?».
    # Переходим на общий хвост остальных карт (0x2010): putch(')'), putch(0).
    assert d[0x1f97:0x1faa] == bytes.fromhex('33c0500ee878f34444b82900500ee86ef34444')
    replace(d, 0x1f97, bytes.fromhex('e97600'))  # jmp 0x2010


def patch_END(d):
    # Высота текста "From its crimson depths Lord British emerges, trailed by ".
    assert d[0x1749] == 0x92
    assert d[0x175b] == 0x27
    d[0x1749] -= 4
    d[0x175b] += 8

    # Высота текста "You pick up the concave lens and pass it to the King. ".
    assert d[0x186f] == 0x8e
    assert d[0x1881] == 0x2f
    d[0x186f] -= 4
    d[0x1881] += 8

    # Высота текста "As Lord British holds the glass before the ".
    assert d[0x18f5] == 0xa3
    assert d[0x1907] == 0x17
    d[0x18f5] -= 4
    d[0x1907] += 8

    # Высота текста "King Draxinusom of the Gargoyles strides forward, ".
    assert d[0x1a06] == 0x8e
    assert d[0x1a18] == 0x2f
    d[0x1a06] -= 4
    d[0x1a18] += 8

    # Высота текста "...and you press it into the hand of the towering ".
    assert d[0x1b35] == 0xa3
    assert d[0x1b47] == 0x17
    d[0x1b35] -= 4
    d[0x1b47] += 8

    # Высота текста "At your urging, King Draxinusom reluctantly raises his ".
    assert d[0x1ba1] == 0x92
    assert d[0x1bb3] == 0x27
    d[0x1ba1] -= 4
    d[0x1bb3] += 8

    # Высота текста "The ancient book opens. Both kings gaze upon its pages in ".
    assert d[0x1c16] == 0x92
    assert d[0x1c28] == 0x27
    d[0x1c16] -= 4
    d[0x1c28] += 8


def patch_GAME(d):
    # Переменные диалога перед разговором (0x12097): $V (строковая переменная 31, DS:0xb76b) — вторая форма
    # времени суток, она лежит сразу за нулём первой ($T, DS:0xb767; two_form_strings). Место — плотнее
    # переписанный код после первого дальнего вызова, длина та же, вызовы и их релокации на месте:
    # байт [di+0x3533] держим в dx до push, ah = 0 не повторяем, [0x2cca] != 0 -> 1 через cmp/adc.
    assert d[0x120ee:0x1212a] == bytes.fromhex(
        'a3f5b6a04e2cb400a3fbb68a853335b4008bd8d1e38b87f59ba3fdb6803eca2c007405b80100eb0233c0a301b7a04d2cb400a303b7'
        '8a853335b40050'
    )
    replace(d, 0x120ee, bytes.fromhex(
        'a3f5b6'        # mov [0xb6f5], ax
        '31c0'          # xor ax, ax
        'a04e2c'        # mov al, [0x2c4e]
        'a3fbb6'        # mov [0xb6fb], ax
        '8a953335'      # mov dl, [di+0x3533]
        '88e6'          # mov dh, ah
        '89d3'          # mov bx, dx
        'd1e3'          # shl bx, 1
        '8b87f59b'      # mov ax, [bx-0x640b]
        'a3fdb6'        # mov [0xb6fd], ax
        '31c0'          # xor ax, ax
        '3a06ca2c'      # cmp al, [0x2cca]
        '10e0'          # adc al, ah
        'a301b7'        # mov [0xb701], ax
        'a04d2c'        # mov al, [0x2c4d]
        'a303b7'        # mov [0xb703], ax
        '8b1e67b7'      # mov bx, [0xb767]
        '43'            # inc bx
        '3867ff'        # cmp [bx-1], ah
        '75fa'          # jne inc bx
        '891e6bb7'      # mov [0xb76b], bx
        '52'            # push dx
    ))

    # Список отряда: здоровье (%3d, колонка 14) печаталось на строку текста выше имени (колонка 3) — так в оригинале.
    # Ставим его на строку имени: 2*i + 2 -> 2*i + 3 (shl ax, 1; inc ax; inc ax -> add ax, ax; add al, 3).
    # Имя без наложения помещается до 11 символов: имена спутников в переводе короче, имя героя U.EXE ограничивает.
    assert d[0x1095d:0x10961] == bytes.fromhex('d1e04040')
    replace(d, 0x1095d, bytes.fromhex('01c00403'))
    # То же при перерисовке здоровья одного персонажа (в бою): строка (i - [0x7cc]) * 2 + 2 -> + 3.
    # Байт на add dx, 3 берём, заменив mov ah, 0 на cbw ([0x7cc] — номер первой строки списка, 0..15).
    assert d[0x1fca1:0x1fcaf] == bytes.fromhex('a0cc07b4008bd72bd0d1e2424252')
    replace(d, 0x1fca1, bytes.fromhex(
        'a0cc07'        # mov al, [0x7cc]
        '98'            # cbw
        '8bd7'          # mov dx, di
        '2bd0'          # sub dx, ax
        'd1e2'          # shl dx, 1
        '83c203'        # add dx, 3
        '52'            # push dx
    ))

    # Вес предмета (0x10eb1): вес единицы 0xFF — «неподъёмный», вес 10000 (1000 стоунов). В оригинале с 0xFF
    # сравнивалось произведение «вес единицы × количество», поэтому стопка ровно на 255 (51 факел по 0,5 стоуна)
    # весила 1000 стоунов. Теперь сравнивается вес единицы; остальное как было: × количество, / 10, если 0x10e8a.
    assert d[0x10f1a:0x10f4f] == bytes.fromhex(
        '7416c41e17b4268a00b400f7e7bb0a0099f7fb8946fceb0ec41e17b4268a00b400f7e78946fc817efcff007505c746fc10278b46fc'
    )
    replace(d, 0x10f1a, bytes.fromhex(
        '91'            # xchg cx, ax          ; результат 0x10e8a: делить ли на 10
        'c41e17b4'      # les bx, [0xb417]     ; веса предметов
        '268a00'        # mov al, es:[bx+si]
        'b400'          # mov ah, 0
        '3cff'          # cmp al, 0xff
        '740c'          # je heavy
        'f7e7'          # mul di               ; × количество
        'e323'          # jcxz 0x10f4f
        'bb0a00'        # mov bx, 10
        '99'            # cwd
        'f7fb'          # idiv bx
        'eb1b'          # jmp 0x10f4f
        'b81027'        # heavy: mov ax, 10000
    ).ljust(0x10f4f - 0x10f1a, b'\x90'))  # nop до 0x10f4f: pop di; pop si; ...; retf 2

    # 0x464:0x33d3, putch, проверка на 0x80 бит.
    assert d[0xb203:0xb206] == b'\x0d\x80\x00'
    replace(d, 0xb204, b'\x00\x01')

    # Conversation format version 2.
    replaces = {
        (0xf1, 1): [0x142fd, 0x14358],
        (0xa2, 2): [0x13acb, 0x13b0e],
        (0xa3, 3): [0x13ac3],
        (0xee, 0x0e): [0x140b1, 0x14627],
        (0xef, 0x0f): [0x140ab, 0x140bd, 0x1459a, 0x1460b],
    }
    for (expected, fix), offsets in replaces.items():
        for offset in offsets:
            assert d[offset] == expected
            d[offset] = fix

    # Имя собеседника для $N копируется при начале разговора до байта описания (теперь 1). У Фёдора, Эфемерида и
    # Хендла перед описанием есть ещё команда 0xF3 — она попадала в $N и печаталась после имени (оригинальный putch
    # байты >= 0x80 пропускал). Конец имени — байт 1 или >= 0xF2, как в get_character_name.asm: (al - 2) >= 0xF0.
    # Старший байт [bp-0xa] не нужен: дальше по функции туда пишут заново.
    assert d[0x142f4:0x14301] == bytes.fromhex('268a07b4008946f63d010075de')
    replace(d, 0x142f4, bytes.fromhex(
        '268a07'        # mov al, es:[bx]
        '8846f6'        # mov [bp-0xa], al
        '2c02'          # sub al, 2
        '3cf0'          # cmp al, 0xf0
        '72df'          # jb 0x142df (скопировать и дальше)
        '90'            # nop
    ))
