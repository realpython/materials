import asyncio
import os
import shutil
import tempfile
from pathlib import Path

from copilot import CopilotClient, PermissionHandler, SessionEventType

PROJECT = Path(__file__).with_name("project")


def on_event(event):
    match event.type:
        case SessionEventType.ASSISTANT_MESSAGE_DELTA:
            print(event.data.delta_content, end="", flush=True)
        case SessionEventType.TOOL_EXECUTION_START:
            print(f"\n[tool start] {event.data.tool_name}")
        case SessionEventType.TOOL_EXECUTION_COMPLETE:
            print(f"[tool done] success={event.data.success}")
        case SessionEventType.SESSION_IDLE:
            print("\n[idle]")


async def main():
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp) / "project"
        shutil.copytree(PROJECT, workdir)
        print(f"Working in {workdir}")
        token = os.environ["COPILOT_GITHUB_TOKEN"]
        async with CopilotClient(
            mode="coding-agent",
            github={"token": token},
        ) as client:
            session = await client.create_session(
                events={"streaming": True},
                working_directory=str(workdir),
                permissions={"on_request": PermissionHandler.approve_all},
                model="claude-haiku-5.5",
            )
            session.on(on_event)
            await session.send_and_wait(
                "In shopping.py, make compute_total() use sum() and make "
                "compute_average() return 0 for an empty list. "
                "Don't touch the tests."
            )
            await session.disconnect()
        print((workdir / "shopping.py").read_text())


if __name__ == "__main__":
    asyncio.run(main())
