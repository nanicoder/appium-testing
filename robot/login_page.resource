*** Settings ***
Library    AppiumLibrary

*** Keywords ***
Open Demo App
    Open Application    http://127.0.0.1:4723
    ...    platformName=Android    automationName=UiAutomator2
    ...    app=${CURDIR}/../apps/Android-MyDemoAppRN.1.3.0.build-244.apk

Go To Login
    Wait Until Element Is Visible    accessibility_id=open menu    15s
    Click Element    accessibility_id=open menu
    Wait Until Element Is Visible    accessibility_id=menu item log in
    Click Element    accessibility_id=menu item log in

Log In
    [Arguments]    ${username}    ${password}
    Wait Until Element Is Visible    accessibility_id=Username input field
    Input Text    accessibility_id=Username input field    ${username}
    Input Text    accessibility_id=Password input field    ${password}
    Click Element    accessibility_id=Login button

    