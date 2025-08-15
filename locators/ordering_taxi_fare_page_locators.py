from selenium.webdriver.common.by import By

class OrderingTaxiFarePageLocators:
    FARE = By.CLASS_NAME, "tcard-title"
    FARE_WORK = By.XPATH, "//div[contains(text(), 'Рабочий')]/.."
    PHONE = By.CLASS_NAME, "np-text"
    PAYMENT_METHOD = By.CLASS_NAME, "pp-text"
    COMMENT = By.ID, "comment"
    REQUIREMENTS = By.CLASS_NAME, "reqs-head"
    FARE_INFO = By.XPATH, "//div[contains(@class, 'tcard active')]/button"
    TESTING_ACTIVE_FARE = By.XPATH, "//div[contains(@class, 'tcard active')]/div[contains(@class, 'tcard-title')]"
    TESTING_HOVER_FARE_INFO = By.XPATH, "//div[contains(@class, 'show border')]/div[@class='i-floating']/div[@class='i-title']"
    TESTING_HOVER_FARE_DESCRIPTION = By.XPATH, "//div[contains(@class, 'show border')]/div[@class='i-floating']/div[@class='i-dPrefix']"
    CHECKBOX_TABLE_FOR_NOTEBOOK = By.XPATH, "//span[contains(@class, 'slider round')]"
    FARE_WORK_PRICE = By.XPATH, "//div[contains(text(), 'Рабочий')]/following-sibling::div"
