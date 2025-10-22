from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import os
import time

# Класс для страницы загрузки
class DownloadPage:
    DOWNLOAD_SECTION_LINK = (By.XPATH, "//*[text()='Скачать локальные версии']")
    DOWNLOAD_EXE_LINK = (By.XPATH, "//a[contains(text(), 'Скачать (Exe')]")

    def __init__(self, driver):
        self.driver = driver
        # Путь для загрузки файлов (папка с тестом)
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.download_dir = self.base_dir
        self.file_path = os.path.join(self.download_dir, "saby-setup.exe")

    def open(self, url="https://saby.ru"):
        self.driver.get(url)
        self.driver.maximize_window()
        time.sleep(2)

    def click_download_section(self):
        self.driver.find_elements(*self.DOWNLOAD_SECTION_LINK)[0].click()
        time.sleep(2)

    def click_download_exe(self):
        download_link = self.driver.find_element(*self.DOWNLOAD_EXE_LINK)
        download_link.click()
        time.sleep(7)
        return download_link.text

    def check_file_downloaded(self):
        if os.path.isfile(self.file_path):
            print(f"{self.file_path} скачался в папку: {self.download_dir}")
            return True
        else:
            print(f"{self.file_path} не скачался в папку: {self.download_dir}")
            return False

    def verify_file_size(self, download_link_text):
        file_size = "{:.2f}".format(os.path.getsize(self.file_path) / (1024 * 1024))
        print(f"Размер скачанного файла {file_size} MB")
        if file_size in download_link_text:
            print("Размер файла на сайте и скачанного файла совпадают")
        else:
            print("Размеры файлов не совпадают")

    def get_download_dir(self):
        return self.download_dir

# Тест
def test_download_page():
    # Получаем путь к папке автотеста
    base_dir = os.path.dirname(os.path.abspath(__file__))
    download_dir = os.path.join(base_dir)

    # Настройка опций Chrome
    chrome_options = Options()
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True,
        "safebrowsing.enabled": True
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Инициализация драйвера
    driver = webdriver.Chrome(options=chrome_options)
    download_page = DownloadPage(driver)

    # Выполнение действий
    download_page.open()
    download_page.click_download_section()
    download_link_text = download_page.click_download_exe()
    download_page.check_file_downloaded()
    download_page.verify_file_size(download_link_text)

    driver.quit()

# Запуск теста
if __name__ == "__main__":
    test_download_page()