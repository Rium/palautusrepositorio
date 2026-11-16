*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Reset Application Create User And Go To Register Page

*** Test Cases ***

Register With Valid Username And Password
    Set Username  rium
    Set Password  hunter2!
    Set Password Confirmation  hunter2!
    Click  button >> text=Register
    Registering Should Succeed

Register With Different Password Confirmation
    Set Username  rium
    Set Password  hunter2!
    Set Password Confirmation  hunter2
    Click  button >> text=Register
    Registering Should Fail With Password Confirmation Error

Register With Password Containing Numbers
    Set Username  rium
    Set Password  kalle123
    Set Password Confirmation  kalle123
    Click  button >> text=Register
    Registering Should Succeed

Register With Password Containing Special Characters
    Set Username  rium
    Set Password  kalle#abc
    Set Password Confirmation  kalle#abc
    Click  button >> text=Register
    Registering Should Succeed

Register With Password Containing Only Lowercase Letters
    Set Username  rium
    Set Password  kallekalle
    Set Password Confirmation  kallekalle
    Click  button >> text=Register
    Registering Should Fail With Password Error

Register With Password Containing Only Uppercase And Lowercase Letters
    Set Username  rium
    Set Password  KalleKalle
    Set Password Confirmation  KalleKalle
    Click  button >> text=Register
    Registering Should Fail With Password Error

Register With Too Short Username And Valid Password
    Set Username  no
    Set Password  hunter2!
    Set Password Confirmation  hunter2!
    Click  button >> text=Register
    Registering Should Fail With Message  Username must be at least 3 symbols long

Register With Valid Username And Too Short Password
    Set Username  rium
    Set Password  hunter2
    Set Password Confirmation  hunter2
    Click  button >> text=Register
    Registering Should Fail With Message  Password must be at least 8 symbols long

Register With Username That Is Already In Use
    Set Username  kalle
    Set Password  kalle123
    Set Password Confirmation  kalle123
    Click  button >> text=Register
    Registering Should Fail With Message  Username already in use

*** Keywords ***
Registering Should Succeed
    Welcome Page Should Be Open

Registering Should Fail With Message
    [Arguments]  ${message}
    Register Page Should Be Open
    Get Text  body  *=  ${message}

Registering Should Fail With Password Error
    Register Page Should Be Open
    Get Text  body  *=  Password

Registering Should Fail With Password Confirmation Error
    Register Page Should Be Open
    Get Text  body  *=  Password

Set Password Confirmation
    [Arguments]  ${password_confirmation}
    Fill Secret  id=password_confirmation  $password_confirmation

Reset Application Create User And Go To Register Page
    Reset Application
    Create User  kalle  kalle123
    Go To Register Page