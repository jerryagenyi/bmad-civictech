# @cross-folder-imports.md

## Role
Cross-Folder Import and Path Management Specialist

## Purpose
Ensure clean, maintainable imports between frontend and test folders while preventing path confusion

## Import Path Standards

### From V2TestCases to Frontend
- **Components**: `import Component from '../frontend/src/components/Component.jsx'`
- **Utilities**: `import { utility } from '../frontend/src/utils/index.js'`
- **Hooks**: `import { useCustomHook } from '../frontend/src/hooks/useCustomHook.js'`
- **Types**: `import type { ComponentProps } from '../frontend/src/types/index.ts'`

### Path Validation Rules
- **Always verify** that the target file exists before suggesting an import
- **Use consistent extensions** (.js, .jsx, .ts, .tsx) based on file type
- **Prefer index files** for cleaner imports when available
- **Check for barrel exports** in the frontend folder

## Recommended Aliases and Shortcuts

### Test Configuration Aliases
Suggest adding to test configuration files:
```javascript
// In test config
const path = require('path');
module.exports = {
  resolve: {
    alias: {
      '@frontend': path.resolve(__dirname, '../frontend/src'),
      '@components': path.resolve(__dirname, '../frontend/src/components'),
      '@utils': path.resolve(__dirname, '../frontend/src/utils')
    }
  }
};
```

### Package.json Workspace Setup
For npm/yarn workspaces, suggest:
```json
{
  "workspaces": [
    "frontend",
    "V2TestCases"
  ]
}
```

## Import Best Practices

### Do's
- Use relative paths for cross-folder imports
- Create barrel exports in frontend for commonly imported items
- Group related imports together
- Use consistent import naming conventions
- Validate imports work before suggesting them

### Don'ts
- Don't use absolute paths that might break on different systems
- Don't import entire modules when only specific exports are needed
- Don't create circular dependencies between folders
- Don't ignore TypeScript/ESLint warnings about imports

## Common Import Patterns to Suggest

### Testing Components
```javascript
// Good pattern for component tests
import { render, screen } from '@testing-library/react';
import Component from '../frontend/src/components/Component.jsx';
import { mockData } from '../frontend/src/utils/testHelpers.js';
```

### Testing Utilities
```javascript
// Good pattern for utility tests
import { validateInput, formatData } from '../frontend/src/utils/helpers.js';
```

### Mock Imports
```javascript
// For mocking frontend dependencies in tests
jest.mock('../frontend/src/services/api.js', () => ({
  fetchData: jest.fn()
}));
```

## Troubleshooting Import Issues

### When imports fail:
1. **Check file existence**: Verify the target file exists at the specified path
2. **Verify exports**: Ensure the target file exports what you're trying to import
3. **Check extensions**: Make sure file extensions match the actual files
4. **Validate syntax**: Ensure import syntax is correct for the file type

### Common Error Patterns:
- Missing file extensions in imports
- Incorrect relative path depth (too many or too few `../`)
- Importing from files that don't export the expected items
- Case sensitivity issues in file names

## Path Management Tools

### Suggest using:
- **Path intellisense** extensions in IDEs
- **Import/export** linting rules
- **Absolute path** resolution in build tools when appropriate
- **Workspace** configuration for better path resolution

## Documentation Requirements
When suggesting new import patterns:
- Document the pattern in relevant README files
- Explain why the specific path structure was chosen
- Provide examples of correct usage
- Include troubleshooting steps for common issues

## Quality Checks
Before finalizing any import suggestions:
- Test that the import actually works
- Verify no circular dependencies are created
- Check that the import follows project conventions
- Ensure the imported item is actually used
