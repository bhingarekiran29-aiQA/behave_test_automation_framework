from behave import given, when, then
from pages.login_page import LoginPage
from pages.home_page import HomePage
import os
import allure

# Use below method to use allure report
@given("user is on login page")
def step_open_login(context):
    with allure.step("Opening login page"):
        context.driver.get(context.config["base_url"])
    
@given("user is on login page")
def step_user_on_login(context):
    context.login = LoginPage(context.driver)
    context.login.open()

@when("user navigates to practise page")
def navigate_practise_page(context):
    context.home = HomePage(context.driver)
    context.home.naviagate_to_practice_page()

@when("user enters valid credentials")
def step_enter_credentials(context):
    context.login.login("test_user", "password")

@then("user should see dashboard")
def step_verify_dashboard(context):
    assert "dashboard" in context.driver.current_url

# logging by reading the credentials form .env file. 
@when("user logs in with valid credentials")
def step_login(context):
    context.login.login(
        os.getenv("USERNAME"),
        os.getenv("PASSWORD")
    )

## this is when we are using the test data from feature files. 
@when('user logs in with username "{username}" and password "{password}"')
def step_login(context, username, password):
    context.login.login(username, password)

@then('login result should be "{result}"')
def step_verify(context, result):
    if result == "success":
        assert "dashboard" in context.driver.current_url
    else:
        assert context.login.is_error_displayed()