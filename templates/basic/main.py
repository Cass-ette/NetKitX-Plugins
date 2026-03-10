"""Basic plugin template for NetKitX"""

from typing import Any, AsyncIterator

from netkitx_sdk import PluginBase, PluginEvent, PluginMeta


class MyPlugin(PluginBase):
    """My awesome plugin"""

    meta = PluginMeta(
        name="my-plugin",
        version="1.0.0",
        description="Brief description of what this plugin does",
        category="recon",
        engine="python",
    )

    async def execute(self, params: dict[str, Any]) -> AsyncIterator[PluginEvent]:
        """Execute the plugin"""
        # Get parameters
        target = params["target"]
        timeout = int(params.get("timeout", 30))

        # Log start
        yield PluginEvent(
            type="log",
            data={"msg": f"[*] Starting scan on {target}"}
        )

        # Show progress
        yield PluginEvent(
            type="progress",
            data={"percent": 10, "msg": "Initializing..."}
        )

        try:
            # Your plugin logic here
            result = await self._do_scan(target, timeout)

            # Show progress
            yield PluginEvent(
                type="progress",
                data={"percent": 90, "msg": "Processing results..."}
            )

            # Return result
            yield PluginEvent(
                type="result",
                data={
                    "status": "✅ Success",
                    "result": result,
                }
            )

            # Log completion
            yield PluginEvent(
                type="log",
                data={"msg": "[+] Scan completed successfully"}
            )

        except Exception as e:
            # Handle errors
            yield PluginEvent(
                type="error",
                data={"error": f"Scan failed: {str(e)}"}
            )
            return

        # Final progress
        yield PluginEvent(
            type="progress",
            data={"percent": 100, "msg": "Done"}
        )

    async def _do_scan(self, target: str, timeout: int) -> str:
        """
        Implement your plugin logic here

        Args:
            target: Target to scan
            timeout: Timeout in seconds

        Returns:
            Scan result
        """
        # TODO: Implement your logic
        # Example:
        # import httpx
        # async with httpx.AsyncClient(timeout=timeout) as client:
        #     resp = await client.get(f"http://{target}")
        #     return resp.text

        return f"Scanned {target} successfully"


# Export plugin instance
plugin = MyPlugin()
