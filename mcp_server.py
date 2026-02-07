from app.rag_tools import retrieve_context
from mcp.server.fastmcp import FastMCP
from typing import Tuple, List
from langchain_core.documents import Document

# Initialize the server
mcp = FastMCP("ravs-mcp", host="0.0.0.0", port=8000)

# @mcp.get("/health")
# async def health_check():
#     return {"status": "healthy"}

@mcp.tool()
def retrieve_documents(query: str) -> Tuple[str, List[Document]]:
    """
    Retrieve relevant documentation to help answer answers Insurance agents' queries about Real-Time clause and Benefit lookup
    Parameters
        ----------
        request : str
            The user query for which the context needs to retreived
        Returns
        -------
        response: content_and_artifact
            Both the serialized documents and the list of documents
    """
    result = retrieve_context(query)
    serialized = result[0]
    retrieved_docs = result[1]
    return serialized, retrieved_docs

if __name__ == "__main__":
    import os
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    mcp.run(transport=transport)
