from selenium.webdriver.common.by import By

class RenderingRouteSelectionBlockPageLocators:
    BLOCK_ROUTE = By.XPATH, "//div[contains(@class, 'type-picker shown')]"
    PRICE = By.CLASS_NAME, "text"
    DURATION = By.CLASS_NAME, "duration"
    MODE_ACTIVE = By.XPATH, "//div[contains(@class, 'mode active')]"
    OPTIMAL_MODE = By.XPATH, "//div[contains(text(), 'Оптимальный')]"
    FAST_MODE = By.XPATH, "//div[contains(text(), 'Быстрый')]"
    SVOY_MODE = By.XPATH, "//div[contains(text(), 'Свой')]"
    TYPES_CONTAINER = By.XPATH, "//div[contains(@class, 'types-container')]"
    TYPES_ACTIVE = By.XPATH, "//div[contains(@class, 'types-container')]/div[contains(@class, 'type')]"
    TYPES_DISABLED = By.XPATH, "//div[contains(@class, 'types-container')]/div[contains(@class, 'type') and contains(@class, 'disabled')]"
    ORDER_TAXI_BUTTON = By.XPATH, "//button[contains(text(), 'Вызвать такси')]"
    SVOY_MODE_TYPE_DRIVE = By.XPATH, "//div[contains(@class, 'type drive')]"
    BOOK_TAXI_BUTTON = By.XPATH, "//button[contains(text(), 'Забронировать')]"
