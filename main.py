from CsvToJsonConverter import CsvToJsonConverter
from JsonReader import JsonReader
from StudentFinder import StudentFinder

if __name__ == "__main__":
    csv_url = "https://informer.com.ua/dut/python/import/st_gt.csv"
    json_path = "students_data.json"

    # 1. Конвертація з CSV у JSON
    converter = CsvToJsonConverter()
    converter.read_and_convert(csv_url, json_path)

    # 2. Читання з JSON
    json_reader = JsonReader()
    # json_reader.display_data(json_path)  # Якщо потрібно вивести всі дані

    # 3. Пошук студента за прізвищем
    finder = StudentFinder(json_reader)
    finder.load_data(json_path)
    surname_to_find = input("Введіть прізвище студента для пошуку: ").strip()
    found_students = finder.find_students_by_surname(surname_to_find)

    if found_students:
        finder.display_students_info(found_students)
    else:
        print("❌ Студента з таким прізвищем не знайдено.")

