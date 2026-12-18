Feature: Save a label from a small layout
  Scenario: A keyboard-only visitor submits and restores a label
    Given a fresh mobile-sized viewport on the local test fixture
    When the visitor tabs to the form, enters a sample label and submits using the keyboard
    Then the success message contains the label
    And the label survives a reload

  Scenario: A wrong server response is not a success
    Given a fixture that echoes the wrong label
    When the visitor submits a known sample label
    Then the check for that label fails
