import asyncio
import sys

from agents.explainer_agent import explainer_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from tools.file_writer import save_markdown_file
from tools.validation import validate_required_sections


async def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<topic>\"")
        return

    topic = " ".join(sys.argv[1:])

    session_service = InMemorySessionService()

    session = await session_service.create_session(
        app_name="ai_study_guide",
        user_id="user",
    )

    runner = Runner(
        agent=explainer_agent,
        app_name="ai_study_guide",
        session_service=session_service,
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=topic)],
    )

    async for event in runner.run_async(
        user_id="user",
        session_id=session.id,
        new_message=message,
    ):
        if event.is_final_response() and event.content:
            markdown = "\n".join(
                part.text
                for part in event.content.parts
                if part.text
            )

            print(markdown)

            validation = validate_required_sections(markdown)

            if validation["valid"]:
                print("\nValidation successful!")

                result = save_markdown_file(
                    "output/study_guide.md",
                    markdown,
                )

                print(result)
            else:
                print("\nValidation failed!")
                print("Missing sections:")

                for section in validation["missing_sections"]:
                    print(f"- {section}")


if __name__ == "__main__":
    asyncio.run(main())
