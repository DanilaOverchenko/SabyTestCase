from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Page Object для страницы контактов
class ContactsPage:
    CONTACTS_LINK = (By.XPATH, "//*[text()='Контакты']")
    MORE_OFFICES_BUTTON = (By.XPATH, "//*[contains(text(), 'Еще')]")
    REGION_BUTTON = (By.XPATH, "//*[contains(@class, 'sbis_ru-Region-Chooser ml-16 ml-xm-0')]")
    PARTNER_LIST = (By.XPATH, "//*[contains(@class, 'sbisru-Contacts-List__name')]")
    REGION_KAMCHATKA = (By.XPATH, "//*[@title='Камчатский край']")

    def __init__(self, driver):
        self.driver = driver

    def open(self, url="https://saby.ru"):
        self.driver.get(url)
        self.driver.maximize_window()
        time.sleep(2)

    def click_contacts(self):
        self.driver.find_elements(*self.CONTACTS_LINK)[0].click()
        time.sleep(2)

    def click_more_offices(self):
        self.driver.find_elements(*self.MORE_OFFICES_BUTTON)[0].click()
        time.sleep(2)

    def check_region(self):
        region_button = self.driver.find_elements(*self.REGION_BUTTON)[0]
        if region_button.text == "Костромская обл.":
            print("Регион верный")
        else:
            print(f"Неверный регион, ваш регион {region_button.text}")
        return region_button.text

    def get_partner_count(self):
        count = len(self.driver.find_elements(*self.PARTNER_LIST))
        print(f"Количество партнеров: {count}")
        return count

    def change_region_to_kamchatka(self):
        self.driver.find_elements(*self.REGION_BUTTON)[0].click()
        time.sleep(3)
        self.driver.find_elements(*self.REGION_KAMCHATKA)[0].click()
        time.sleep(2)

    def verify_kamchatka_region(self):
        # Проверка title
        if "Камчатский край" in self.driver.title:
            print("title содержит верный регион")
        else:
            print("Неверный title")

        # Проверка URL
        if "41-kamchatskij-kraj" in self.driver.current_url:
            print("URL содержит верный регион")
        else:
            print("Неверный URL")

        # Проверка текста региона
        new_region_button = self.driver.find_elements(*self.REGION_BUTTON)[0]
        if new_region_button.text == "Камчатский край":
            print("Выбран нужный регион")
        else:
            print(f"Выбранный регион: {new_region_button.text}")

# Тест
def test_contacts_page():
    service = Service(executable_path=ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    contacts_page = ContactsPage(driver)

    # Выполнение действий
    contacts_page.open()
    contacts_page.click_contacts()
    contacts_page.click_more_offices()
    contacts_page.check_region()
    contacts_page.get_partner_count()
    contacts_page.change_region_to_kamchatka()
    contacts_page.verify_kamchatka_region()
    contacts_page.get_partner_count()

    driver.quit()

# Запуск теста
test_contacts_page()