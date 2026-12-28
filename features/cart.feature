Feature: Add to Cart functionality

    Scenario: Add a product to the cart
        Given I am on the products screen
        When I open the first product
        And I add the product to the cart
        Then the cart count should be "1"
