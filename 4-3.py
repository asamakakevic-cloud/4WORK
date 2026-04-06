def append_and_print_even_lines(text, filename):
    with open(filename, 'a', encoding='utf-8') as file:

        file.write(text + '\n')
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            all_lines = file.readlines()

            print(f"\n Содержимое четных строк в файле '{filename}'")
            even_lines_found = False
            for line_number, line_content in enumerate(all_lines, start=1):
                if line_number % 2 == 0:
                    print(f"Строка {line_number}: {line_content.rstrip()}")
                    even_lines_found = True

    except FileNotFoundError:
        print(f"Ошибка: Не удалось прочитать файл '{filename}'.")

append_and_print_even_lines("Первая запись", "my_document.txt")
append_and_print_even_lines("Вторая запись", "my_document.txt")
append_and_print_even_lines("Третья запись", "my_document.txt")
append_and_print_even_lines("Четвертая запись", "my_document.txt")
