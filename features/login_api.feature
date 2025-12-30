@api @smoke
Feature: Checking one flow for a CRUD operation

  Scenario: Checking CRUD for Reques api
    Given A user is created with POST requests
    When That same user is updated with other details with PUT requests
    AND One attribute from that same user is updated with PATCH request
    Then Verify the user is created with GET request
    When Delete the same user with Delete request
    Then Verify the user is deleted with GET request