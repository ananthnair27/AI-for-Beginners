"""Agent2Agent, for real: a hotel's agent, and a traveler's agent that uses it.

The hotel's "brain" is a few lines of rules, so no model and no API key are
needed. The protocol around it is the real one, from the official SDK.

Run: python a2a_travel.py
"""
import asyncio
import json
import urllib.request

import uvicorn
from a2a.client import create_client
from a2a.helpers import get_artifact_text, get_message_text, new_task_from_user_message, new_text_message, new_text_part
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore, TaskUpdater
from a2a.types import (AgentCapabilities, AgentCard, AgentInterface, AgentSkill, Role,
                       SendMessageRequest, TaskState)
from starlette.applications import Starlette

URL = "http://127.0.0.1:8701"

CARD = AgentCard(
    name="Sea View Hotel",
    description="Finds and holds rooms at the Sea View Hotel.",
    version="1.0.0",
    supported_interfaces=[AgentInterface(url=f"{URL}/rpc", protocol_binding="JSONRPC",
                                         protocol_version="1.0")],
    capabilities=AgentCapabilities(streaming=True),
    default_input_modes=["text/plain"],
    default_output_modes=["text/plain"],
    skills=[AgentSkill(id="hold-room", name="Hold a room",
                       description="Holds a room for 24 hours. Needs the number of nights.",
                       tags=["hotel", "booking"], examples=["A room for 2 nights, please"])],
)


class HotelAgent(AgentExecutor):
    async def execute(self, context, event_queue):
        task = context.current_task
        if task is None:                                    # a new piece of work
            task = new_task_from_user_message(context.message)
            await event_queue.enqueue_event(task)
        updates = TaskUpdater(event_queue, task.id, task.context_id)
        await updates.start_work()

        nights = [word for word in get_message_text(context.message).split() if word.isdigit()]
        if not nights:                                      # ask, and wait
            await updates.requires_input(
                updates.new_agent_message([new_text_part("For how many nights?")]))
            return
        await updates.add_artifact([new_text_part(f"Room 12, held for {nights[0]} nights.")],
                                   name="booking")
        await updates.complete()

    async def cancel(self, context, event_queue):
        await TaskUpdater(event_queue, context.task_id, context.context_id).cancel()


def hotel_server():
    handler = DefaultRequestHandler(agent_executor=HotelAgent(), task_store=InMemoryTaskStore(),
                                    agent_card=CARD)
    app = Starlette(routes=[*create_agent_card_routes(CARD), *create_jsonrpc_routes(handler, "/rpc")])
    return uvicorn.Server(uvicorn.Config(app, port=8701, log_level="error"))


async def say(client, text, task_id=None, context_id=None):
    """Send one message, print what comes back, and return the task's numbers and state."""
    message = new_text_message(text, role=Role.ROLE_USER, task_id=task_id, context_id=context_id)
    print(f"\ntraveler: {text}")
    state = None
    async for event in client.send_message(SendMessageRequest(message=message)):
        if event.HasField("task"):
            task_id, context_id = event.task.id, event.task.context_id
            state = event.task.status.state
        elif event.HasField("status_update"):
            state = event.status_update.status.state
            print(f"  state: {TaskState.Name(state)}")
            if event.status_update.status.HasField("message"):
                print(f"  hotel: {get_message_text(event.status_update.status.message)}")
        elif event.HasField("artifact_update"):
            print(f"  result: {get_artifact_text(event.artifact_update.artifact)}")
    return task_id, context_id, state


async def main():
    server = hotel_server()
    running = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.05)

    url = f"{URL}/.well-known/agent-card.json"
    card = json.loads(await asyncio.to_thread(lambda: urllib.request.urlopen(url).read()))
    print(f"found: {card['name']}, which can: {[skill['name'] for skill in card['skills']]}")

    async with await create_client(URL) as client:
        task_id, context_id, state = await say(client, "A room, please")
        if state == TaskState.TASK_STATE_INPUT_REQUIRED:
            await say(client, "3 nights", task_id, context_id)     # same task, continued

    server.should_exit = True
    await running


if __name__ == "__main__":
    asyncio.run(main())
