Feature: Dynamic BDD Tests for www.tivdak.com
  As a tester
  I want to validate hover interactions and popup behaviors
  So that I can ensure the website functions correctly

  Scenario: Validate "Read
                        More" popup functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user clicks the "Read
                        More" button
    Then a popup should appear with the title "Important Safety Information"

  Scenario: Validate "Important Facts" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Important Facts" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Indication" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Indication" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Important Safety Information" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Important Safety Information" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Medication Guide" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Medication Guide" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Prescribing Information" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Prescribing Information" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "US Healthcare Professionals" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "US Healthcare Professionals" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "About Tivdak" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "About Tivdak" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Results" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Results" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "What to Expect" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "What to Expect" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Safety" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Safety" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Support" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Support" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

  Scenario: Validate "Hear From a Patient" hover menu functionality
    Given the user is on the "https://www.tivdak.com/patient-stories/" page
    When the user hovers over the "Hear From a Patient" menu item
    Then a dropdown menu should appear
    When the user clicks the "About Tivdak" link from the dropdown
    Then the page should navigate appropriately

