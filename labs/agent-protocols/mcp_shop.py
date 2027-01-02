"""Model Context Protocol, for real: a shop's server, and a client that uses it.

Shows three things: finding the tools, calling one with no session at all, and
a server that stops to ask a person before it moves money. No model is needed,
because the client calls the tools itself.

Run: python mcp_shop.py
"""
import asyncio
import json
import logging
import urllib.request
from typing import Annotated

import uvicorn
from mcp import Client
from mcp.server.mcpserver import AcceptedElicitation, Elicit, ElicitationResult, MCPServer, Resolve
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ElicitResult, ToolAnnotations
from pydantic import BaseModel

URL = "http://127.0.0.1:8702/mcp"
ORDERS = {"A17": {"item": "lamp", "amount": 40}, "B20": {"item": "sofa", "amount": 900}}
shop = MCPServer("shop")


class Approval(BaseModel):
    approve: bool


@shop.tool(annotations=ToolAnnotations(read_only_hint=True))
def find_order(order_id: str) -> dict:
    """Look up one order by its number, for example A17. Changes nothing."""
    if order_id not in ORDERS:
        raise ToolError(f"no order {order_id}. Numbers look like A17")
    return ORDERS[order_id]


def ask_if_large(order_id: str) -> Approval | Elicit[Approval]:
    amount = ORDERS[order_id]["amount"]
    if amount <= 100:
        return Approval(approve=True)                       # small: no question needed
    return Elicit(f"Refund ${amount} for order {order_id}?", Approval)


@shop.tool(annotations=ToolAnnotations(destructive_hint=True))
def refund(order_id: str,
           answer: Annotated[ElicitationResult[Approval], Resolve(ask_if_large)]) -> str:
    """Refund one order. Amounts over $100 are shown to a person first."""
    if isinstance(answer, AcceptedElicitation) and answer.data.approve:
        return f"Refunded ${ORDERS[order_id]['amount']}."
    return "Not refunded. The person said no."


async def person(context, params):
    """Stands in for the window that a real app would show."""
    print(f"  the server asks: {params.message}  the person says: no")
    return ElicitResult(action="accept", content={"approve": False})


def by_hand():
    """One plain HTTP request, without the SDK's client. There's no handshake before it."""
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": "find_order", "arguments": {"order_id": "A17"},
                       "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28",
                                 "io.modelcontextprotocol/clientInfo": {"name": "by-hand", "version": "1"},
                                 "io.modelcontextprotocol/clientCapabilities": {}}}}
    request = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28", "Mcp-Method": "tools/call", "Mcp-Name": "find_order"})
    return json.loads(urllib.request.urlopen(request).read())


async def main():
    logging.disable(logging.INFO)
    app = shop.streamable_http_app(json_response=True)
    server = uvicorn.Server(uvicorn.Config(app, port=8702, log_level="error"))
    running = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.05)

    async with Client(URL, elicitation_callback=person) as client:
        print(f"protocol {client.protocol_version}")
        for tool in (await client.list_tools()).tools:
            print(f"  tool: {tool.name}: {tool.description}")
        for name, order in [("find_order", "A17"), ("refund", "A17"), ("refund", "B20"), ("find_order", "Z99")]:
            print(f"{name}({order})")
            result = await client.call_tool(name, {"order_id": order})
            print(f"  {'error: ' if result.is_error else ''}{' '.join(result.content[0].text.split())}")

    print("the same by hand, as one single request")
    answer = await asyncio.to_thread(by_hand)
    print(f"  {answer['result']['resultType']}: {' '.join(answer['result']['content'][0]['text'].split())}")
    server.should_exit = True
    await running


if __name__ == "__main__":
    asyncio.run(main())
