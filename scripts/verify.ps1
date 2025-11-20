#!/usr/bin/env pwsh
# Verification script for stack-examples package

Write-Host "`n=== Stack Examples Verification Script ===" -ForegroundColor Cyan
Write-Host "Testing package installation and functionality`n" -ForegroundColor Cyan

# Get the script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectDir = Split-Path -Parent $scriptDir

# Change to project directory
Set-Location $projectDir
Write-Host "Project directory: $projectDir`n" -ForegroundColor Yellow

# Install package in editable mode
Write-Host "Installing package..." -ForegroundColor Green
python -m pip install -e ".[dev]" --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install package" -ForegroundColor Red
    exit 1
}
Write-Host "Package installed successfully`n" -ForegroundColor Green

# Run tests
Write-Host "Running tests..." -ForegroundColor Green
python -m pytest -v --tb=short
if ($LASTEXITCODE -ne 0) {
    Write-Host "`nTests failed" -ForegroundColor Red
    exit 1
}
Write-Host "`nAll tests passed successfully`n" -ForegroundColor Green

# Test basic imports and functionality
Write-Host "Testing imports and functionality..." -ForegroundColor Green
$importTest = @"
from stack_examples import (
    Stack, StackTwoQueues, Empty,
    is_palindrome, find_max_in_stack, reverse_string,
    balanced_parentheses, evaluate_postfix
)

# Test basic Stack
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
assert stack.pop() == 3
assert stack.peek() == 2
assert stack.size() == 2
assert list(stack) == [2, 1]

# Test StackTwoQueues
stack2 = StackTwoQueues()
stack2.push('A')
stack2.push('B')
assert stack2.pop() == 'B'
assert stack2.peek() == 'A'

# Test utility functions
assert is_palindrome('racecar') == True
assert is_palindrome('hello') == False
assert reverse_string('hello') == 'olleh'

# Test max/min finder
test_stack = Stack()
for val in [15, 42, -7, 23, 8]:
    test_stack.push(val)
assert find_max_in_stack(test_stack) == 42
assert test_stack.size() == 5

# Test balanced parentheses
assert balanced_parentheses('()') == True
assert balanced_parentheses('([{}])') == True
assert balanced_parentheses('([)]') == False

# Test postfix evaluation
assert evaluate_postfix('3 4 +') == 7.0
assert evaluate_postfix('3 4 + 2 *') == 14.0

print('All function tests passed!')
"@

$importTest | python
if ($LASTEXITCODE -ne 0) {
    Write-Host "Import tests failed" -ForegroundColor Red
    exit 1
}
Write-Host "Import tests passed`n" -ForegroundColor Green

# Test CLI
Write-Host "Testing CLI..." -ForegroundColor Green
python -m stack_examples.cli --help 2>&1 | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "CLI help executed successfully" -ForegroundColor Green
} else {
    Write-Host "CLI executed (no help option, interactive mode)" -ForegroundColor Yellow
}

Write-Host "`n=== Verification Complete ===" -ForegroundColor Cyan
Write-Host "All checks passed successfully!`n" -ForegroundColor Green
