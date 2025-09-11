"""
Задача 4: Форматирование и замена подстрок

Условие: Напишите функцию, которая принимает текст и список замен (пары старое-новое слово), 
выполняет все замены и форматирует результат: первая буква каждого предложения заглавная, остальные строчные.

"""

def format_and_replace(text, replacements):
    # Выполняем замены
    result = text
    for old_word, new_word in replacements:
        # Заменяем с учетом регистра
        result = result.replace(old_word, new_word)
    
    # Форматируем предложения
    sentences = result.split('. ')
    formatted_sentences = []
    
    for sentence in sentences:
        # Убираем лишние пробелы
        sentence = sentence.strip()
        if sentence:
            # Делаем первую букву заглавной, остальные строчные
            formatted = sentence[0].upper() + sentence[1:].lower() if len(sentence) > 1 else sentence.upper()
            formatted_sentences.append(formatted)
    
    # Собираем обратно
    return '. '.join(formatted_sentences) + ('.' if text.rstrip().endswith('.') else '')

# Тестирование
original_text = "the PYTHON language is GREAT. python is used for WEB development. PYTHON is popular."
replacements = [
    ("PYTHON", "Python"),
    ("python", "Python"),
    ("WEB", "web"),
    ("GREAT", "excellent")
]

print("Исходный текст:")
print(original_text)
print("\nЗамены:")
for old, new in replacements:
    print(f"  '{old}' -> '{new}'")

result = format_and_replace(original_text, replacements)
print("\nРезультат:")
print(result)