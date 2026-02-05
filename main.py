from binance.client import Client

API_KEY = "B5ZPyyKQ9S3Xa9RhTTFvRTahTRTCW1YdbTPl3stYJ5oavdAU1cnzUFGvuCuHDKAM"
SECRET_KEY = "Kg8gK3FcHHbnTLK80d0chEkA6hYJPPU8R9w0Mzbfz4UoD0T3OQYoRcR3Kn1TYM9g"

client = Client(API_KEY, SECRET_KEY, testnet=True)
client.API_URL = "https://testnet.binance.vision/api"

price = client.get_symbol_ticker(symbol="BTCUSDT")
print(price)