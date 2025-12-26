---
type: "always_apply"
---

# Rule: No Frontend Fixes During Testing

## 🚫 Policy

**NEVER fix bugs found in the frontend codebase during test development.**

## 📋 Process

When bugs are discovered in frontend components during test development:

1. **Document the issue** in `docs/component-test-failures-github-issues.md`
2. **Create detailed GitHub issue** with:
   - Root cause analysis
   - Exact code location
   - Proposed fix
   - Test command to reproduce
3. **Continue with test development** using workarounds if needed
4. **Let developers fix** the actual frontend issues

## 🎯 Benefits

- **Clear audit trail** of what was broken and what was fixed
- **Proper separation** of concerns (testing vs development)
- **GitHub integration** for issue tracking
- **Developer accountability** for frontend fixes
- **Test integrity** - tests should reflect actual component behavior

## 📝 Template

When documenting frontend issues, include:

````markdown
## 🐛 [Component] - [Issue Description]

**Root Cause:**
[Detailed explanation of the bug]

**Files to fix:**

- `frontend/src/path/to/file.vue` (line X: description)

**Fix Required:**

```code
[Exact code fix needed]
```
````

**Test Command:**

```bash
npm run test:unit -- tests/path/to/test.spec.js
```

```

## ⚠️ Exceptions

Only fix frontend code if:
- It's a **critical security vulnerability**
- It's **blocking all testing** (very rare)
- **Explicitly requested** by the user

## 📊 Tracking

- Update `docs/component-test-failures-github-issues.md` regularly
- Include issue numbers and GitHub links
- Track resolution status
- Update test coverage documentation

---

**Remember: Tests should reveal bugs, not hide them!** 🐛🔍
```
