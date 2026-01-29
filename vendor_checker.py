from rustplus import RustSocket

# You get these from the Rust+ app or a tool like 'rustplus-token-extractor'
socket = RustSocket("SERVER_IP", "PORT", PLAYER_ID, PLAYER_TOKEN)

async def check_vendor():
    await socket.connect()
    markers = await socket.get_markers()
    for marker in markers:
        # Check if the marker is the traveling vendor
        if marker.type == "VendingMachine" and "vendor" in marker.name.lower():
            print("The Traveling Vendor has spawned!")
    await socket.disconnect()