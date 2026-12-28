import contextlib
import io
import json
import os
import tempfile

import tests
import tools.bdf
import tools.file
import tools.shapes
import tools.sp
import tools.xlsx

ALICE = """source('CONVERSE.A')
index(1)

id(1)
name({
    'english': 'Alice',
    'russian': 'Алиса'
})

interaction:
    print({
        'english': '"Hello, $P!\\n"',
        'russian': '"Привет, $P!\\n"'
    })
    case {'russian': 'имя'}:
    print({
        'english': 'It\\'s me.',
        'russian': 'Это я.'
    })
"""

BOB = """source('CONVERSE.B')
index(2)

id(2)
name({
    'english': 'Bob',
    'russian': 'Боб'
})
"""


class TestSp(tests.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = self.directory.name
        os.mkdir(os.path.join(self.root, 'conversations'))
        self.write('Alice', ALICE)
        self.write('Bob', BOB)

    def tearDown(self):
        self.directory.cleanup()

    def write(self, name, text):
        tools.file.write(os.path.join(self.root, 'conversations', f'{name}.txt'), text.encode('utf-8'))

    def read(self, name):
        return tools.file.read(os.path.join(self.root, 'conversations', f'{name}.txt')).decode('utf-8')

    def export(self, rows, name='export', fonts=None):
        """fonts — {путь в папке fonts/: (название шрифта, байты или None — не выгрузился)}."""
        path = os.path.join(self.root, name)
        os.makedirs(path)
        manifest = {
            'revision': 'r',
            'translations': [
                {
                    'id': 249,
                    'title': 'Ultima VI Scripts',
                    'type': 'text',
                    'path': 'Scripts.xlsx',
                    'phrases': len(rows),
                    'translated': len(rows),
                }
            ],
        }
        if fonts is not None:
            os.makedirs(os.path.join(path, 'fonts'))
            listed = []
            for file_name, (title, data) in fonts.items():
                font = {'fontId': len(listed) + 1, 'title': title, 'num': 2, 'format': 'bdf', 'path': None}
                if data is None:
                    font['refusal'] = {'code': 'unsupported', 'message': 'не выгружается'}
                else:
                    font['path'] = f'fonts/{file_name}'
                    tools.file.write(os.path.join(path, 'fonts', file_name), data)
                listed.append(font)
            manifest['fonts'] = {'format': 'bdf', 'path': 'fonts/', 'fonts': listed}
            relative = [dict(font, path=font['path'] and font['path'][len('fonts/') :]) for font in listed]
            tools.file.write(
                os.path.join(path, 'fonts', 'fonts.json'), json.dumps({'format': 'bdf', 'fonts': relative}).encode()
            )
        tools.file.write(os.path.join(path, 'manifest.json'), json.dumps(manifest).encode('utf-8'))
        tools.file.write(os.path.join(path, 'Scripts.xlsx'), tools.xlsx.write('Scripts.xlsx', rows))
        return path

    def rows(self, hello='"Привет, $P!\\n"', me='Это я.', alice='Алиса'):
        return [
            ['Alice', ''],
            ['Alice', alice],
            ['"Hello, $P!\\n"', hello],
            ["It\\'s me.", me],
            ['Bob', ''],
            ['Bob', 'Боб'],
        ]

    def run_import(self, rows, name='export', fonts=None, dry_run=False):
        with contextlib.redirect_stdout(io.StringIO()):
            return tools.sp.import_export(self.export(rows, name, fonts), dry_run=dry_run, root=self.root)

    def font_files(self):
        """Шрифты игры в tools/ временного корня и их BDF, как выгружает СП."""
        os.mkdir(os.path.join(self.root, 'tools'))
        texts = {}
        bdfs = {}
        for name in ('U6.CH', 'U6.SET'):
            path = os.path.join(self.script_path, 'tools', f'{name}.txt')
            texts[name] = tools.file.read(path).decode('utf-8')
            tools.file.write(os.path.join(self.root, 'tools', f'{name}.txt'), texts[name].encode('utf-8'))
            bdfs[name] = tools.bdf.to_bdf(tools.bdf.read_glyphs(path), f'Ultima6-{name}')
        return texts, bdfs

    def read_font(self, name):
        return tools.file.read(os.path.join(self.root, 'tools', f'{name}.txt')).decode('utf-8')

    def testUnchanged(self):
        result = self.run_import(self.rows())
        self.assertEqual((result.changes, result.errors, result.warnings), ({}, [], []))
        self.assertEqual(self.read('Alice'), ALICE)

    def testOrder(self):
        result = self.run_import(self.rows(me="Это я, Алиса's."))
        self.assertEqual((result.changes, result.errors), ({'Alice': 1}, []))
        self.assertEqual(self.read('Alice'), ALICE.replace("'Это я.'", "'Это я, Алиса\\'s.'"))
        self.assertEqual(self.read('Bob'), BOB)

    def testEmptyName(self):
        # Стёртое имя персонажа (английский = имя файла) — реплика, а не второй заголовок.
        result = self.run_import(self.rows(alice=''))
        self.assertEqual(result.errors, [])
        self.assertIn("'russian': ''\n", self.read('Alice'))

    def testEnglishMismatch(self):
        rows = self.rows(me='Я')
        rows[3][0] = 'It is me.'
        result = self.run_import(rows)
        self.assertEqual(result.changes, {})
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(self.read('Alice'), ALICE)

    def testCount(self):
        rows = self.rows()
        del rows[3]
        result = self.run_import(rows)
        self.assertEqual(len(result.errors), 1)

    def testBadText(self):
        for text in ('«Привет»', 'Привет\\', 'При вет\xff'):
            with self.subTest(text=text):
                result = self.run_import(self.rows(hello=text), text.encode().hex())
                self.assertEqual(len(result.errors), 1, result.errors)
                self.assertEqual(self.read('Alice'), ALICE)

    def testWarnings(self):
        result = self.run_import(self.rows(hello='"Привет!\\n"'))
        self.assertEqual(result.changes, {'Alice': 1})
        self.assertEqual(len(result.warnings), 1)

    def testNewline(self):
        self.run_import(self.rows(hello='"Привет,\n$P!"'))
        self.assertIn("'russian': '\"Привет,\\n$P!\"'", self.read('Alice'))

    def testKeys(self):
        source = self.export(self.rows())
        output = os.path.join(self.root, 'keys.xlsx')
        with contextlib.redirect_stdout(io.StringIO()):
            tools.sp.keys(source, output, root=self.root)
        table = tools.xlsx.read(output, tools.file.read(output))
        self.assertEqual([row[:2] for row in table], self.rows())
        self.assertEqual(table[0][2], 'CONV:Alice')
        self.assertTrue(all(row[2].startswith('CONV:') and row[3] for row in table))
        self.assertEqual(len({row[2] for row in table}), len(table))
        # С ключами порядок не важен, лишние и недостающие фразы — предупреждения.
        keyed = [table[3], table[2], table[1], table[5], table[4]]
        keyed[0] = keyed[0][:1] + ['Это снова я.'] + keyed[0][2:]
        keyed.append(['Extra', 'Лишняя', 'CONV:Bob:ffffff', ''])
        result = self.run_import(keyed, 'keyed')
        self.assertEqual((result.changes, result.errors), ({'Alice': 1}, []))
        self.assertEqual(len(result.warnings), 1)
        self.assertIn("'Это снова я.'", self.read('Alice'))

    def testNoFonts(self):
        result = self.run_import(self.rows())
        self.assertIsNone(result.fonts)
        self.assertIn(
            'Шрифты: в выгрузке нет',
            result.report(tools.sp.Export(tools.shapes.read_export(os.path.join(self.root, 'export')))),
        )

    def testFonts(self):
        texts, bdfs = self.font_files()
        # «Я» в U6.CH: верхняя строка знака закрашена целиком.
        lines = bdfs['U6.CH'].split('\n')
        start = lines.index(f'STARTCHAR U+{ord("Я"):04X}')
        bitmap = lines.index('BITMAP', start) + 1
        lines[bitmap] = 'FF'
        fonts = {
            'U6.CH-v2.bdf': ('Ultima6-U6.CH', '\n'.join(lines).encode()),
            'U6.SET-v2.bdf': ('Ultima6-U6.SET', bdfs['U6.SET'].encode()),
            'Other-v1.bdf': ('Другой', bdfs['U6.SET'].encode()),
        }
        result = self.run_import(self.rows(), 'dry', fonts, dry_run=True)
        self.assertEqual(len(result.fonts), 1)
        self.assertEqual(self.read_font('U6.CH'), texts['U6.CH'])
        result = self.run_import(self.rows(), 'export', fonts)
        self.assertEqual(result.errors, [])
        self.assertEqual(len(result.warnings), 1)  # «Другой» — не шрифт игры
        self.assertEqual(len(result.fonts), 1)
        self.assertIn('U6.CH.txt', result.fonts[0])
        self.assertEqual(self.read_font('U6.SET'), texts['U6.SET'])
        glyphs = tools.bdf.read_glyphs(os.path.join(self.root, 'tools', 'U6.CH.txt'))
        self.assertEqual(glyphs['Я'.encode('cp866')[0]][1][0], [1] * 8)
        changed = {
            code
            for code, glyph in tools.bdf.read_glyphs(os.path.join(self.script_path, 'tools', 'U6.CH.txt')).items()
            if glyphs[code] != glyph
        }
        self.assertEqual(changed, {'Я'.encode('cp866')[0]})

    def testFontErrors(self):
        texts, bdfs = self.font_files()
        wide = bdfs['U6.CH'].replace('DWIDTH 8 0', 'DWIDTH 9 0', 1)
        cases = {
            'not BDF': {'U6.CH-v2.png': ('Ultima6-U6.CH', b'\x89PNG')},
            'refused': {'U6.CH-v2.bdf': ('Ultima6-U6.CH', None)},
            'width': {'U6.CH-v2.bdf': ('Ultima6-U6.CH', wide.encode())},
            'twice': {'a.bdf': ('U6.SET', bdfs['U6.SET'].encode()), 'b.bdf': ('u6.set new', bdfs['U6.SET'].encode())},
        }
        for name, fonts in cases.items():
            with self.subTest(name):
                result = self.run_import(self.rows(), name.replace(' ', '_'), fonts)
                self.assertEqual(len(result.errors), 1, result.errors)
                self.assertEqual(result.fonts, [])
                self.assertEqual(self.read_font('U6.CH'), texts['U6.CH'])
                self.assertEqual(self.read_font('U6.SET'), texts['U6.SET'])

    def testRealConversations(self):
        conversations = tools.sp.load_conversations(os.path.join(self.script_path, 'conversations'))
        keys = [pair.key for conversation in conversations.values() for pair in conversation.pairs]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertTrue(all(len(key) <= 64 for key in keys))
