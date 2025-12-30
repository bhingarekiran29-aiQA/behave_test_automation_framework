from utils.browser_factory import get_driver
from dotenv import load_dotenv
import os
import yaml
from utils.browser_factory import get_driver
import allure
from utils.api_client import ApiClient

def load_config():
    env = os.getenv("TEST_ENV", "dev")  # default to dev
    file_path = f"configs/{env}.yaml"
    with open(file_path) as f:
        return yaml.safe_load(f)

def before_all(context):
    load_dotenv()   # loads .env into environment variables
    context.config = load_config()
    context.api_client = ApiClient(
        context.config["api_base_url"]
    )
    with open("allure-results/environment.properties", "w") as f:
        f.write(f"Environment={os.getenv('TEST_ENV', 'dev')}\n")
        f.write(f"Browser={context.config['browser']}\n")
    

def before_scenario(context, scenario):
    # Skip scenario if tagged with @skip
    if "skip" in scenario.tags:
        scenario.skip("Skipped due to @skip tag")
    if "api" not in scenario.tags:
        context.driver = get_driver()
    # Initialize browser
    context.driver = get_driver()

def after_scenario(context, scenario):
    if scenario.status == "failed":
        screenshot = context.driver.get_screenshot_as_png()
        allure.attach(
            screenshot,
            name="Failure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )
    context.driver.quit()

def after_step(context, step):
    if step.status == "failed":
        context.driver.save_screenshot("step_failed.png")