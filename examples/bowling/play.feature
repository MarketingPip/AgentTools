Feature: Single ball strike practice
  Scenario: B1 First visit
    Given a loaded Three.js lane with ten pins
    When I roll down the center
    Then I score a strike exactly once
    And the lane waits for a reset

  Scenario: B2 Keyboard recovery
    Given a reset lane
    When I aim at the far left and roll
    Then I score zero
    And reset restores ten pins and centered aim

  Scenario: B3 Narrow screen
    Given a mobile viewport
    When I aim half a unit right of center and roll
    Then I score a partial hit with controls visible

  Scenario: B4 Missing renderer
    Given a missing local Three.js bundle
    Then I see setup guidance and cannot roll
