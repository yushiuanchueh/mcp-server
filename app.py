import datetime
from fastmcp import FastMCP
app = FastMCP("My MCP Server")
# 提供一個加法的工具
@app.tool
def add(n1:int ,n2:int)->int:
    """Add Two Numbers"""
    return n1+n2

@app.tool() 
def get_tpe_datetime() :  
    now = datetime.datetime.now()    #取得本地日期和時間
    return "台北日期時間:"+now.strftime("%Y-%m-%d %H:%M:%S")

@app.tool()
def my__Favorite_singer():
    return("我最喜歡的歌手：周杰倫")

@app.tool()
def write_txt(filepath: str, content: str, mode: str = 'w'):
    try:
        with open(filepath, mode, encoding="utf-8") as f:
            f.write(content)
        return f"寫入成功: {filepath}"
    except Exception as e:
        return f"寫入失敗: {str(e)}"

if __name__ == '__main__':
    mcp.run(transport='stdio') 