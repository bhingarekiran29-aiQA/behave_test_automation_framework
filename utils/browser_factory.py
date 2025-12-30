from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from utils.config_reader import load_config

def get_driver():
    config = load_config()
    browser = config.get("browser", "chrome")
    headless = config.get("headless", False)
    implicit_wait = config.get("implicit_wait", 10)

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    driver.implicitly_wait(implicit_wait)
    return driver

# Below method is for Env specific run
def get_driver():
    from selenium import webdriver

    config = context.config  # type: ignore # passed from before_all
    browser = config["browser"]
    headless = config["headless"]

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)
    
    driver.maximize_window()
    driver.implicitly_wait(config["implicit_wait"])
    return driver
