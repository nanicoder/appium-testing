Feature: Login

  Background:
    Given I am on the login screen

  @smoke
  Scenario: Valid user can log in
    When I log in as the "standard" user
    Then I should see the products screen

  Scenario: Locked out user sees an error
    When I log in as the "locked" user
    Then I should see an error message containing "locked out"