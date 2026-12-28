*** Settings ***
Resource         login_page.resource
Test Setup       Open Demo App
Test Teardown    Close Application

*** Test Cases ***
Valid User Can Log In
    Given Go To Login
    When Log In    bob@example.com    10203040
    Then Wait Until Element Is Visible    accessibility_id=products screen

Locked Out User Sees An Error
    Given Go To Login
    When Log In    alice@example.com    10203040
    Then Wait Until Page Contains    locked out