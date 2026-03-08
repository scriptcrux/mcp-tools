from mcp.server.fastmcp import FastMCP

mcp=FastMCP("DemoMCP")

@mcp.tool()
def add(a:int,b:int)->int:
    """
    Adds two numbers
    Args:
        a (int): first number
        b (int): second number
    Returns:
        int: sum of the two numbers
    """
    return a+b

    