"""
Задача 2: Разбиение и объединение строк

Условие: Создайте программу, которая принимает предложение, 
         разбивает его на слова (исключая знаки препинания), сортирует их по алфавиту 
         (без учета регистра), и собирает обратно в строку через запятую.

Задание на понимание:
        Добавьте ввод исходной строки с клавиатуры          
"""

def sort_words(sentence):
    # Удаляем знаки препинания
    clean_sentence = ""
    for char in sentence:
        if char.isalnum() or char.isspace():
            clean_sentence += char
    
    words = clean_sentence.split()
    sorted_words = sorted(words, key=str.lower)
    return ", ".join(sorted_words)

sentence = "Hello: World! Python is amazing."
print(f"\nИсходное предложение: {sentence}")
print(f"Отсортированные слова: {sort_words(sentence)}")
