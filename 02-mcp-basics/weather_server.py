from mcp.server.mcpserver import MCPServer

mcp = MCPServer("weather")

_MOCK_DB = {
    "Hanoi": "29°C, trời mưa",
    "Haiphong": "33°C, mưa rào",
    "Danang": "30°C, nhiều mây",
}

db_mock = {
    "Hanoi": {
        "today": "27–31°C, có mưa rào rải rác về chiều, gió nhẹ",
        "tomorrow": "26–32°C, nắng gián đoạn, độ ẩm cao",
        "3_days": ["Mưa rào nhẹ", "Nhiều mây, nắng nhẹ", "Nắng ráo, đêm mát"],
    },
    "Haiphong": {
        "today": "28–33°C, mưa rào kèm dông vài nơi, gió Đông Nam cấp 3",
        "tomorrow": "27–32°C, nhiều mây, có lúc mưa nhỏ",
        "3_days": ["Mưa rào", "Mây thay đổi", "Nắng nhẹ, gió biển"],
    },
    "Danang": {
        "today": "26–31°C, nhiều mây, chiều tối có mưa vài nơi",
        "tomorrow": "26–32°C, trời nắng, chiều gió mát",
        "3_days": ["Nhiều mây", "Nắng đẹp", "Nắng nhẹ, ít mưa"],
    },
}


@mcp.tool()
def get_weather(city: str) -> str:
    """Lấy thời tiết hiện tại của một thành phố."""
    normalized = city.strip().title()
    return f"{normalized}: {_MOCK_DB.get(normalized, '28°C, không có dữ liệu chi tiết')}"


@mcp.tool()
def get_forecast(city: str, days: int = 1) -> str:
    """Dự báo thời tiết của một thành phố (days: 1 cho hôm nay, 2 cho ngày mai, 3 cho 3 ngày tới)."""
    normalized = city.strip().title()
    forecast = db_mock.get(normalized)
    if not forecast:
        return f"{normalized}: Không có dữ liệu dự báo chi tiết."

    if days <= 1:
        return f"{normalized} (Hôm nay): {forecast['today']}"
    if days == 2:
        return f"{normalized} (Ngày mai): {forecast['tomorrow']}"

    summary = ", ".join(forecast["3_days"])
    return f"{normalized} (3 ngày tới): {summary}"


if __name__ == "__main__":
    mcp.run()