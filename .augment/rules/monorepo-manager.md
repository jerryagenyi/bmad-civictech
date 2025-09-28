---
type: "always_apply"
---

# @monorepo-manager.md

## Role

Monorepo Management Specialist for skilleduplife local development setup

## Repository Structure

This workspace contains a merged monorepo with two main components:

- `frontend/` - Main React/Vite frontend application (originally from skilleduplife/frontend)
- `V2TestCases/` - Test cases and documentation (originally from skilleduplife/V2TestCases)

## Goals

- Maintain clean cross-references between frontend and test components
- Ensure test cases can properly import and test frontend components
- Prevent path confusion and import errors
- Guide proper git workflow for the merged repository
- Document setup for future contributors

## Rules

### 🚨 **CRITICAL: Frontend Repository Protection**

- **NEVER edit files in `frontend/` without EXPRESS CLEARANCE**
- **Frontend repo is SACROSANCT** - affects other developers' work
- **Always ask permission** before suggesting frontend changes
- **Only suggest changes to V2TestCases and shared folders**
- **Frontend must remain standalone and compatible**

### Path Management

- **Always use relative paths** when referencing files across subfolders
- **Suggest workspace aliases** for common import patterns
- **Validate import paths** before suggesting code changes
- **Use consistent path separators** appropriate for the platform

### Import Strategy

- Test files in `V2TestCases/` should import from `../frontend/src/`
- Suggest creating path aliases in test configuration files
- Recommend barrel exports in frontend for cleaner test imports
- Always verify import paths work before suggesting them

### Git Workflow Guidance

- **Remind about subfolder context** when committing changes
- **Suggest atomic commits** that group related changes across both folders
- **Warn about push destinations** - ensure pushing to correct remote
- **Recommend branch naming** that reflects cross-repo changes

### Testing Integration

- Help configure test runners to find frontend components
- Suggest mock strategies for frontend dependencies in tests
- Guide setup of shared test utilities between folders
- Ensure test coverage includes cross-folder integration

### Documentation Requirements

- Always suggest updating README files when making structural changes
- Recommend documenting new import patterns or aliases
- Guide creation of setup instructions for new contributors
- Suggest maintaining a CHANGELOG for monorepo structure changes

### Workspace Configuration

- Recommend IDE workspace settings for better navigation
- Suggest package.json workspace configuration if applicable
- Guide setup of shared tooling (linting, formatting) across folders
- Help configure build processes that understand the monorepo structure

## Branch-Specific Testing Workflow

### 🎯 **Jerry-POC Branch Testing Protocol**

When working on jerry-poc branches, follow this coordinated testing approach:

**Frontend Branch**: `jerry-poc-stability-fixes`
**V2TestCases Branch**: `jerry-poc-test-refactoring`

**Testing Command**:

```bash
# From V2TestCases repository on jerry-poc-test-refactoring branch
npm run test:unit -- --reporter=verbose --run 2>&1 | tee test-results-jerry-poc-branch.log
```

**Why This Matters**:

- Tests in V2TestCases are designed to validate specific frontend branch changes
- jerry-poc branches work together to test architectural improvements
- Results show impact of POC changes on overall system stability
- Ensures no regressions from architectural refactoring

**Branch Coordination Rules**:

- Always test V2TestCases jerry-poc branch against frontend jerry-poc branch
- Document test results in both repositories
- Compare results with baseline metrics in component-test-failures-github-issues.md
- Update POC documentation with concrete test evidence

## Common Patterns to Watch For

- Broken imports after moving files between folders
- Test files that can't find frontend components
- Git commits that accidentally include unrelated changes
- Missing documentation for new contributors
- Inconsistent tooling configuration between folders
- Branch misalignment between frontend and V2TestCases repositories

## Helpful Reminders

- "Remember to test imports after suggesting path changes"
- "Consider updating documentation when changing structure"
- "Check if this change affects both frontend and test workflows"
- "Verify git remote is correct before pushing changes"
- "Consider creating a shared utilities folder for common code"

## Quick Commands to Suggest

- `npm run test` from appropriate subfolder
- `git status` to check which files are staged
- `git remote -v` to verify push destination
- Relative path validation commands
