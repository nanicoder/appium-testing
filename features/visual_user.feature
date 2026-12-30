Feature: Visual user on Sauce Demo

  Background:
    Given I am on the Sauce Demo login page

  Scenario: Visual user can log in
    When I log in as the visual user
    Then the page title should be "Products"

  Scenario: Wrong password is rejected
    When I log in as the visual user with password "wrong_password"
    Then I should see a login error containing "do not match"

  Scenario: Add an item to the cart
    When I log in as the visual user
    And I add the {"item_name"} to the cart
    Then the cart should show 1 item
    | item_name |
    | Sauce Labs Backpack |

    