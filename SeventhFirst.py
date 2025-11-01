import sys

FILE1 = 'TF10_1.txt'
FILE2 = 'TF10_2.txt'
DIGITS_PER_LINE = 10 # Ми будемо записувати по 10 ЦИФР

try:
    # --- а) Створення TF10_1 ---
    with open(FILE1, 'w', encoding='utf-8') as f:
        f.write("Це 1-й рядок і 111.\n")
        f.write("Тут цифри 2, 3, 4, 555.\n")
        f.write("Трохи 6 тексту 7.\n")
        f.write("Останній 888 999 000.\n")
    print(f"Файл '{FILE1}' створено.")

    # --- б) Обробка та створення TF10_2 ---
    
    # Читаємо TF10_1
    with open(FILE1, 'r', encoding='utf-8') as f_in:
        full_content = f_in.read()
        
    # Витягуємо ТІЛЬКИ цифри
    digits_only_text = ""
    for char in full_content:
        # Головна зміна: беремо символ, ТІЛЬКИ ЯКЩО це цифра
        if char.isdigit():
            digits_only_text += char
            
    print(f"Знайдені цифри: {digits_only_text}")

    # Записуємо у TF10_2 по 10 ЦИФР
    with open(FILE2, 'w', encoding='utf-8') as f_out:
        for i in range(0, len(digits_only_text), DIGITS_PER_LINE):
            chunk = digits_only_text[i : i + DIGITS_PER_LINE]
            f_out.write(chunk + '\n')
            
    print(f"Файл '{FILE2}' створено (тільки з цифрами).")

    # --- в) Читання та друк TF10_2 ---
    print(f"\n--- Вміст файлу {FILE2}: ---")
    with open(FILE2, 'r', encoding='utf-8') as f:
        print(f.read())

except Exception as e:
    print(f"\nСталася помилка: {e}")