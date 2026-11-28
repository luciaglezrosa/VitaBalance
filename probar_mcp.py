import asyncio
from fastmcp import Client
from app.servidor_mcp import server
async def main():
    async with Client(server) as client:
        print([t.name for t in await client.list_tools()])
        result=await client.call_tool('buscar_guias',{'consulta':'alimentación equilibrada'})
        print(result.content)
if __name__=='__main__': asyncio.run(main())
