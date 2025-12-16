Feature: Dynamic BDD Tests for www.nike.com
  As a tester
  I want to validate hover interactions and popup behaviors
  So that I can ensure the website functions correctly

  Scenario: Validate "Shop By Sport" popup functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user clicks the "Shop By Sport" button
    Then a popup should appear with the title "Modal"

  Scenario: Validate "Skip to main content" navigation functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user clicks the "Skip to main content" navigation item
    Then the page should navigate to the "Skip to main content" section
    And the URL should reflect the navigation change

  Scenario: Validate "Find a Store" navigation functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user clicks the "Find a Store" navigation item
    Then the page should navigate to the "Find a Store" section
    And the URL should reflect the navigation change

  Scenario: Validate "Help" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Help" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Order Status" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Order Status" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Dispatch and Delivery" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Dispatch and Delivery" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Returns" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Returns" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Contact Us" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Contact Us" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Privacy Policy" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Privacy Policy" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Join Us" navigation functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user clicks the "Join Us" navigation item
    Then the page should navigate to the "Join Us" section
    And the URL should reflect the navigation change

  Scenario: Validate "Sign In" navigation functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user clicks the "Sign In" navigation item
    Then the page should navigate to the "Sign In" section
    And the URL should reflect the navigation change

  Scenario: Validate "New & Featured" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "New & Featured" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Featured" hover menu functionality
    Given the user is on the "https://www.nike.com/in/" page
    When the user hovers over the "Featured" menu item
    Then a dropdown menu should appear
    When the user clicks the "Featured" link from the dropdown
    Then the page should navigate appropriately

