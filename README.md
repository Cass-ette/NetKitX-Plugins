# NetKitX Plugins

Official and community-contributed plugins for [NetKitX](https://github.com/Cass-ette/NetKitX) security platform.

## 📁 Structure

```
NetKitX-Plugins/
├── community/      # Stable community plugins (reviewed and approved)
├── experimental/   # Experimental plugins (use at your own risk)
└── templates/      # Plugin templates for developers
```

## 🚀 Quick Start

### Using Plugins

Plugins in this repository are automatically loaded by NetKitX when deployed as a submodule.

```bash
# In NetKitX main repository
git submodule add https://github.com/Cass-ette/NetKitX-Plugins.git plugins/community
git submodule update --init --recursive
```

### Contributing a Plugin

1. **Fork this repository**
2. **Create your plugin** in `community/` or `experimental/`
3. **Follow the plugin structure**:
   ```
   community/my-plugin/
   ├── plugin.yaml    # Plugin metadata
   ├── main.py        # Plugin implementation
   └── README.md      # Plugin documentation (optional)
   ```
4. **Submit a Pull Request**

## 📝 Plugin Categories

### Community Plugins

Stable, reviewed plugins contributed by the community:
- ✅ Code reviewed
- ✅ Security scanned
- ✅ Tested and verified
- ✅ Maintained

### Experimental Plugins

Cutting-edge plugins that may be unstable:
- ⚠️ Not fully tested
- ⚠️ May have bugs
- ⚠️ Use at your own risk
- ⚠️ May be removed without notice

## 🛠️ Plugin Development

### Template

Use the templates in `templates/` directory:

```bash
cp -r templates/basic community/my-plugin
cd community/my-plugin
# Edit plugin.yaml and main.py
```

### Plugin Structure

**plugin.yaml**:
```yaml
name: my-plugin
version: 1.0.0
description: My awesome plugin
category: recon  # recon | vuln | exploit | utils
engine: python

params:
  - name: target
    label: Target URL
    type: string
    required: true

output:
  type: table
  columns:
    - key: result
      label: Result
```

**main.py**:
```python
from netkitx_sdk import PluginBase, PluginEvent, PluginMeta

class MyPlugin(PluginBase):
    meta = PluginMeta(
        name="my-plugin",
        version="1.0.0",
        description="My awesome plugin",
        category="recon",
        engine="python",
    )

    async def execute(self, params):
        target = params["target"]
        # Your plugin logic here
        yield PluginEvent(type="result", data={"result": "success"})

plugin = MyPlugin()
```

## 📋 Contribution Guidelines

### Before Submitting

- [ ] Plugin follows the standard structure
- [ ] `plugin.yaml` is valid
- [ ] Code is properly formatted (ruff)
- [ ] No obvious security issues
- [ ] Plugin has been tested locally
- [ ] README.md included (optional but recommended)

### Review Process

1. **Automated checks** (CI/CD)
   - Structure validation
   - Code linting
   - Security scan
   - Plugin loading test

2. **Manual review**
   - Code quality
   - Security review
   - Functionality check

3. **Approval and merge**
   - Approved plugins go to `community/`
   - Experimental plugins go to `experimental/`

## 🔒 Security

### Reporting Security Issues

If you discover a security vulnerability in any plugin, please email: security@example.com

**Do not** open a public issue.

### Plugin Security Guidelines

- ✅ Validate all user inputs
- ✅ Use parameterized queries for databases
- ✅ Avoid executing arbitrary code
- ✅ Handle errors gracefully
- ✅ Log security-relevant events
- ❌ Do not include hardcoded credentials
- ❌ Do not make unnecessary network requests
- ❌ Do not access files outside plugin directory

## 📜 License

Individual plugins may have their own licenses. Please check each plugin's directory for license information.

The repository structure and templates are licensed under MIT License.

## 🤝 Community

- **Issues**: [GitHub Issues](https://github.com/Cass-ette/NetKitX-Plugins/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Cass-ette/NetKitX-Plugins/discussions)
- **Main Project**: [NetKitX](https://github.com/Cass-ette/NetKitX)

## 📊 Plugin Statistics

<!-- This will be auto-updated by CI -->
- **Total Plugins**: 0
- **Community Plugins**: 0
- **Experimental Plugins**: 0
- **Contributors**: 0

---

**Happy Plugin Development!** 🎉
