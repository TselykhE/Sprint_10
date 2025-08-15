from selenium.webdriver.common.by import By

class RenderingRoutePageLocators:
    FROM = By.ID, "from"
    TO = By.ID, "to"
    A_B = By.XPATH, "//ymaps[contains(@id, 'id_')]/ymaps"
