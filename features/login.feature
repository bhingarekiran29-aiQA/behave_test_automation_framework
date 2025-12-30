Feature: Login Feature

  Scenario: Login with valid credentials
    Given user is on login page
    When user navigates to practise page
    And user enters valid credentials
    Then user should see dashboard

  Scenario Outline: Login with different credentials
    Given user is on login page
    When user logs in with username "<username>" and password "<password>"
    Then login result should be "<result>"

  Examples:
    | username   | password   | result  |
    | validUser  | validPass  | success |
    | invalidUser| validPass  | failure |
    | validUser  | invalidPass| failure |
