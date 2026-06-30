import os
import shutil

def main():
    folder = input("Введите путь к папке: ")
    list_files = os.listdir(folder)
    processed_files = 0
    moved_files = 0


    categories = {
        "Изображения": ["jpeg", "png", "tiff", "webp", "bmp", "raw"],
        "Документы": ["txt", "rtf", "pdf", "docx", "odt"],
        "Архивы": ["zip", "rar"],
        "Аудио":  ["mp3", "wav", "aiff", "flac", "aac",], 
        "Видео": ["mp4", "mov", "avi", "webm", "mkv", "mpg"],
        "Исполняемые файлы": ["com", "exe", "apk", "pe"],
        "Код": ["py", "js", "htm", "cpp", "java", "asm", "cs"],
    }


    for elements in list_files:
        full_path = os.path.join(folder, elements)
        if os.path.isfile(full_path):
            ext = os.path.splitext(elements)[-1]
            ext = ext[1:].lower()
            element_category = "Прочие"
            for category, element in categories.items():
                if ext in categories[category]:
                    element_category = category 
                    break
            if not os.path.exists(os.path.join(folder, element_category)):
                os.makedirs(os.path.join(folder, element_category))
            shutil.move(full_path, os.path.join(folder, element_category))
            moved_files += 1
        else:
            processed_files += 1
            continue
    print(f"Пропущенные файлы: {processed_files}\nПеремещенные файлы: {moved_files}")
if __name__ == "__main__":
    main()