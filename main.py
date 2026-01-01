from fastmcp import FastMCP
import random
import json

#Create the FASTMCP SERVER instance
mcp=FastMCP("Simple Calculator Server")

#Tool: Add two number
@mcp.tool
def add(a:int,b:int)->int:
    """Add two number togther
    Args:
    
    a : First number
    b : Second number

    Return:
        the sum of a and b
    """
    return a+b

# MCP tools for generate number
@mcp.tool
def generate_number( min_val:int=1 , max_val:int=100 )->int:
    """Generate the random number
    Args:
    min_val : minimum value (default =1)
    max_val : maximum value (default =100)
    
    Return:
        Random interger  number between min_val and max_val
    """
    return random.randint(min_val, max_val)

# Resource Server information
@mcp.resource("info://Server")
def server_info()->str:
    """Get the information about this server """
    info={
        "name":"Simple calculator",
        "version":"1.0.0",
        "descriptions":"A basic MCP Server with math tools",
        "tool":["add","generate_number"],
        "author":"ANish"
    }
    return json.dump(info,indent=2)

#Start Server
if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)

