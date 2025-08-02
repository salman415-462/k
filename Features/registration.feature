Feature: Login popup handling and download in new window

  Scenario: User logs in and downloads a file from new popup window
    Given I launch the browser and navigate to the site
    When I click the login button
    And I enter username "salman" and password "mszboy1083@gmail.com"
    And I submit the login form
    And I navigate to My Account and click update
    Then I switch to the popup window and download the file
    And I return to the main window
