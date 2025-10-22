from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
import unittest

# Базовый класс для страниц
class BasePage:
    def __init__(self, driver):
        self.driver = driver

# Страница saby.ru
class MainPage(BasePage):
    CONTACTS_LINK = (By.XPATH, "//*[text()='Контакты']")

    def click_contacts(self):
        self.driver.find_element(*self.CONTACTS_LINK).click()

# Страница контактов
class ContactsPage(BasePage):
    MORE_OFFICES = (By.XPATH, "//span[contains(text(), 'Еще')]")
    TENSOR_BANNER = (By.XPATH, "//a[@target='_blank' and @title='tensor.ru']")

    def click_more_offices(self):
        self.driver.find_element(*self.MORE_OFFICES).click()

    def click_tensor_banner(self):
        self.driver.find_element(*self.TENSOR_BANNER).click()

# Страница tensor.ru
class TensorPage(BasePage):
    PEOPLE_STRENGTH_BLOCK = (By.XPATH, "//p[contains(., 'Сила в людях')]")
    ABOUT_LINK = (By.XPATH, "//*[text()='Подробнее' and @href='/about']")
    WORK_SECTION = (By.XPATH, "//*[text()='Работаем']")
    PICTURE_1 = (By.XPATH, "//*[@alt='Разрабатываем систему Saby']")
    PICTURE_2 = (By.XPATH, "//*[@alt='Продвигаем сервисы']")
    PICTURE_3 = (By.XPATH, "//*[@alt='Создаем инфраструктуру']")
    PICTURE_4 = (By.XPATH, "//*[@alt='Сопровождаем клиентов']")

    def scroll_to_people_strength(self):
        element = self.driver.find_element(*self.PEOPLE_STRENGTH_BLOCK)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return element

    def click_about(self):
        self.driver.find_element(*self.ABOUT_LINK).click()

    def scroll_to_work_section(self):
        work_section = self.driver.find_element(*self.WORK_SECTION)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", work_section)

    def get_picture_sizes(self):
        pictures = [
            self.driver.find_element(*self.PICTURE_1),
            self.driver.find_element(*self.PICTURE_2),
            self.driver.find_element(*self.PICTURE_3),
            self.driver.find_element(*self.PICTURE_4)
        ]
        sizes = [(pic.size['height'], pic.size['width']) for pic in pictures]
        return sizes

# Класс теста
class TestTensorSite(unittest.TestCase):
    def setUp(self):
        service = Service(executable_path=ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.main_page = MainPage(self.driver)
        self.contacts_page = ContactsPage(self.driver)
        self.tensor_page = TensorPage(self.driver)

    def test_tensor_navigation(self):
        # Открытие сайта
        self.driver.get("https://saby.ru")
        time.sleep(3)

        # Переход на страницу контактов
        self.main_page.click_contacts()
        time.sleep(3)

        # Клик по "Еще" и баннеру Tensor
        self.contacts_page.click_more_offices()
        time.sleep(3)
        self.contacts_page.click_tensor_banner()
        time.sleep(3)

        # Переключение на новую вкладку
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[-1])

        # Проверка блока "Сила в людях"
        element = self.tensor_page.scroll_to_people_strength()
        if element:
            print('Блок "Сила в людях" найден!')
        time.sleep(3)

        # Переход на страницу "О компании"
        self.tensor_page.click_about()
        time.sleep(3)

        # Проверка URL
        assert self.driver.current_url == "https://tensor.ru/about"

        # Прокрутка к секции "Работаем"
        self.tensor_page.scroll_to_work_section()

        # Проверка размеров картинок
        sizes = self.tensor_page.get_picture_sizes()
        for i, (height, width) in enumerate(sizes, 1):
            print(f"Высота {i}-й картинки - {height}, ширина {i}-й картинки - {width}")

        # Проверка одинаковых размеров
        heights = [size[0] for size in sizes]
        widths = [size[1] for size in sizes]
        if len(set(heights)) == 1 and len(set(widths)) == 1:
            print("У всех фотографии хронологии одинаковые высота и ширина")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()