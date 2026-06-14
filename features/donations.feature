Feature: Record Donations

  Scenario: Add a valid donation
    Given the donation system is running
    When the user enters a donation amount of 50
    Then the donation should be recorded successfully

  Scenario: Enter an invalid donation
    Given the donation system is running
    When the user enters a donation amount of -10
    Then an invalid donation message should be displayed

  Scenario: View donations
    Given the donation system is running
    And a donation of 25 has been recorded
    When the user chooses to view donations
    Then the donation list should show 25