Feature: Dynamic BDD Tests for www.apple.com
  As a tester
  I want to validate hover interactions and popup behaviors
  So that I can ensure the website functions correctly

  Scenario: Validate "Apple" navigation functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user clicks the "Apple" navigation item
    Then the page should navigate to the "Apple" section
    And the URL should reflect the navigation change

  Scenario: Validate "Store" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Store" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Mac" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Mac" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "iPad" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "iPad" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "iPhone" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "iPhone" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Watch" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Watch" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "AirPods" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "AirPods" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "TV & Home" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "TV & Home" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Entertainment" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Entertainment" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Accessories" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Accessories" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Support" hover menu functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user hovers over the "Support" menu item
    Then a dropdown menu should appear
    When the user clicks the "Learn more" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "0+" navigation functionality
    Given the user is on the "https://www.apple.com/in/" page
    When the user clicks the "0+" navigation item
    Then the page should navigate to the "0+" section
    And the URL should reflect the navigation change

  Scenario: Validate default popup behavior (fallback)
    Given the user is on the "https://www.apple.com/in/" page
    When the user looks for popup elements
    Then no popup elements should be detected on this page
    And the page should display content without modal overlays

