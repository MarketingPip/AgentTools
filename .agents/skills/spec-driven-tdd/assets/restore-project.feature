Feature: Restore a saved project safely
  Scenario: RST-01 an invalid file leaves the current project intact
    Given an editor with a project named "Current"
    When the user opens an unsupported project file
    Then the editor shows an invalid project message
    And the current project remains named "Current"

  Scenario: RST-02 a valid file restores the saved project
    Given an editor with a project named "Current"
    When the user opens a valid fixture containing project "Restored"
    Then the current project is named "Restored"
