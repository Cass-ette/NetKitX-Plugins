# Contributing to NetKitX Plugins

Thank you for your interest in contributing to NetKitX Plugins! This document provides guidelines for contributing plugins.

## 🎯 Types of Contributions

### 1. New Plugins
- Add new security tools and utilities
- Extend NetKitX capabilities
- Share your expertise with the community

### 2. Plugin Improvements
- Bug fixes
- Performance optimizations
- Feature enhancements
- Documentation improvements

### 3. Templates and Examples
- Create plugin templates
- Write tutorials
- Share best practices

## 📝 Contribution Process

### Step 1: Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/YOUR_USERNAME/NetKitX-Plugins.git
cd NetKitX-Plugins
```

### Step 2: Create a Branch

```bash
git checkout -b add-my-plugin
```

### Step 3: Develop Your Plugin

Choose the appropriate directory:
- `community/` - For stable, production-ready plugins
- `experimental/` - For experimental or unstable plugins

```bash
# Create plugin directory
mkdir community/my-plugin
cd community/my-plugin

# Create required files
touch plugin.yaml
touch main.py
touch README.md  # Optional but recommended
```

### Step 4: Test Locally

```bash
# Link to NetKitX for testing
cd /path/to/NetKitX
ln -s /path/to/NetKitX-Plugins/community plugins/community

# Start NetKitX
./scripts/start.sh

# Test your plugin at http://localhost:3000/tools
```

### Step 5: Submit Pull Request

```bash
git add .
git commit -m "Add my-plugin: brief description"
git push origin add-my-plugin

# Create PR on GitHub
gh pr create --title "Add my-plugin" --body "Description of your plugin"
```

## ✅ Plugin Checklist

Before submitting, ensure your plugin meets these requirements:

### Required Files

- [ ] `plugin.yaml` - Plugin metadata
- [ ] `main.py` - Plugin implementation
- [ ] `README.md` - Plugin documentation (recommended)

### Code Quality

- [ ] Code follows Python best practices
- [ ] No syntax errors
- [ ] Proper error handling
- [ ] Input validation
- [ ] No hardcoded credentials

### Security

- [ ] No obvious security vulnerabilities
- [ ] Safe handling of user input
- [ ] No arbitrary code execution
- [ ] Appropriate file access permissions

### Documentation

- [ ] Clear plugin description
- [ ] Parameter descriptions
- [ ] Usage examples
- [ ] Known limitations (if any)

### Testing

- [ ] Plugin loads successfully
- [ ] Plugin executes without errors
- [ ] Output format is correct
- [ ] Edge cases handled

## 🔍 Code Review Criteria

### Functionality
- Does the plugin work as described?
- Are all features implemented correctly?
- Are edge cases handled?

### Code Quality
- Is the code readable and maintainable?
- Are there any code smells?
- Is error handling appropriate?

### Security
- Are there any security vulnerabilities?
- Is user input properly validated?
- Are credentials handled securely?

### Performance
- Is the plugin reasonably efficient?
- Are there any obvious performance issues?
- Does it handle large inputs gracefully?

## 🚫 What Not to Include

### Prohibited Content
- ❌ Malicious code
- ❌ Backdoors or trojans
- ❌ Hardcoded credentials
- ❌ Copyrighted code without permission
- ❌ Personal information
- ❌ Unnecessary dependencies

### Discouraged Practices
- ⚠️ Overly complex code
- ⚠️ Poor error handling
- ⚠️ Lack of documentation
- ⚠️ Excessive resource usage
- ⚠️ Unnecessary network requests

## 📋 Plugin Template

### Minimal Plugin

```python
from netkitx_sdk import PluginBase, PluginEvent, PluginMeta

class MyPlugin(PluginBase):
    meta = PluginMeta(
        name="my-plugin",
        version="1.0.0",
        description="Brief description",
        category="recon",
        engine="python",
    )

    async def execute(self, params):
        try:
            # Your logic here
            result = await self._do_something(params)

            yield PluginEvent(
                type="result",
                data={"status": "success", "result": result}
            )
        except Exception as e:
            yield PluginEvent(
                type="error",
                data={"error": str(e)}
            )

    async def _do_something(self, params):
        # Implementation
        pass

plugin = MyPlugin()
```

### plugin.yaml Template

```yaml
name: my-plugin
version: 1.0.0
description: Brief description of what the plugin does
category: recon  # recon | vuln | exploit | utils
engine: python

params:
  - name: target
    label: Target
    type: string
    required: true
    placeholder: "example.com"

  - name: timeout
    label: Timeout (seconds)
    type: number
    default: 30

output:
  type: table
  columns:
    - key: status
      label: Status
    - key: result
      label: Result
```

## 🤝 Community Guidelines

### Be Respectful
- Treat all contributors with respect
- Provide constructive feedback
- Be patient with new contributors

### Be Helpful
- Answer questions when you can
- Share your knowledge
- Help review other PRs

### Be Professional
- Keep discussions on-topic
- Avoid personal attacks
- Follow the code of conduct

## 📞 Getting Help

### Questions?
- Open a [Discussion](https://github.com/Cass-ette/NetKitX-Plugins/discussions)
- Check existing [Issues](https://github.com/Cass-ette/NetKitX-Plugins/issues)
- Read the [main documentation](https://github.com/Cass-ette/NetKitX)

### Found a Bug?
- Check if it's already reported
- Provide detailed reproduction steps
- Include error messages and logs

### Feature Request?
- Describe the use case
- Explain why it's useful
- Consider implementing it yourself!

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the plugin you're contributing to, or MIT License if not specified.

---

Thank you for contributing to NetKitX Plugins! 🎉
