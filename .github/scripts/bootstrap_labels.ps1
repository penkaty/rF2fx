param(
    [string]$Repo = 'penkaty/rF2fx'
)

$ErrorActionPreference = 'Stop'

$labels = @(
    @{ Name = 'inbox';          Color = '1D76DB'; Description = 'New issue awaiting triage' }
    @{ Name = 'in-game-report'; Color = '0E8A16'; Description = 'Submitted through the in-game report workflow' }
    @{ Name = 'needs-info';     Color = 'D93F0B'; Description = 'More information or attachments are needed' }
    @{ Name = 'duplicate';      Color = 'BFD4F2'; Description = 'Duplicate of another issue' }
    @{ Name = 'blocked';        Color = 'B60205'; Description = 'Work is blocked' }
    @{ Name = 'stale-check';    Color = 'C5DEF5'; Description = 'In Progress or Testing item needs status check' }
    @{ Name = 'bug';            Color = 'D73A4A'; Description = 'Unexpected behavior or defect' }
    @{ Name = 'perf';           Color = 'FBCA04'; Description = 'Performance report or improvement' }
    @{ Name = 'feature';        Color = 'A2EEEF'; Description = 'Feature request' }
    @{ Name = 'question';       Color = 'D876E3'; Description = 'Question' }
    @{ Name = 'fxNumosphere';   Color = '5319E7'; Description = 'Related to fxNumosphere' }
    @{ Name = 'fxIllumination'; Color = '5319E7'; Description = 'Related to fxIllumination' }
    @{ Name = 'fxUpscale';      Color = '5319E7'; Description = 'Related to fxUpscale' }
    @{ Name = 'fxFoliage';      Color = '5319E7'; Description = 'Related to fxFoliage' }
    @{ Name = 'core-hooks';     Color = '0052CC'; Description = 'Related to framework integration' }
    @{ Name = 'ui-overlay';     Color = '0052CC'; Description = 'Related to the user interface overlay' }
)

foreach ($label in $labels) {
    gh label create $label.Name -R $Repo --force --color $label.Color --description $label.Description
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to create or update label '$($label.Name)'."
    }
}
